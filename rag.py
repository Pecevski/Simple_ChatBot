"""RAG pipeline: document -> chunks -> embeddings -> Chroma -> top chunks -> Gemini."""
import hashlib
import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

HERE = Path(__file__).parent
DOC = HERE / "AI_SDLC.md"  # your document: a PDF with selectable text, or a .md/.txt file
DB_DIR = HERE / "chroma_db"
EMBED_MODEL = "gemini-embedding-001"
CHAT_MODEL = "gemini-3.5-flash-lite"
BACKUP_MODEL = "gemini-3.8-flash"  # used when CHAT_MODEL fails, e.g. 503 "high demand"

PROMPT = """Use ONLY the following pieces of retrieved context to answer the question.
If the context doesn't contain the answer, just say that you don't know.
Use three sentences maximum and keep the answer concise. Reply in plain text, no markdown.

Context: {context}

Question: {question}

Answer:"""


def load_chunks(doc):
    if doc.suffix.lower() == ".pdf":
        text = "\n".join(page.extract_text() for page in PdfReader(doc).pages)
    else:
        text = doc.read_text(encoding="utf-8")
    chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_text(text)
    if not chunks:
        raise ValueError(f"No readable text in {doc.name} (is it a scanned PDF?)")
    return chunks


def open_db(doc, embeddings, db_dir):
    chunks = load_chunks(doc)
    # Named after its content, so an edited document or new model gets a fresh index and nothing is embedded twice.
    # ponytail: old collections stay on disk, delete chroma_db/ if it ever grows
    name = hashlib.sha256("\0".join([EMBED_MODEL, *chunks]).encode()).hexdigest()[:32]
    db = Chroma(name, embeddings, persist_directory=str(db_dir))
    if len(db.get(include=[])["ids"]) != len(chunks):
        db.add_texts(chunks, ids=[str(i) for i in range(len(chunks))])
    return db


def ask(question, db, llm):
    docs = db.similarity_search(question, k=4)
    context = "\n\n".join(d.page_content for d in docs)
    return str(llm.invoke(PROMPT.format(context=context, question=question)).text).strip()


@lru_cache(maxsize=1)
def pipeline():
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBED_MODEL)
    llm, backup = (ChatGoogleGenerativeAI(model=m, timeout=20, max_retries=2) for m in (CHAT_MODEL, BACKUP_MODEL))
    return open_db(DOC, embeddings, DB_DIR), llm.with_fallbacks([backup])


def answer(question):
    load_dotenv(HERE / ".env")
    if not os.getenv("GOOGLE_API_KEY"):
        return "I need a Gemini API key. Copy .env.example to .env, put your key in it, and restart me."
    return ask(question, *pipeline())
