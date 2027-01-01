"""Offline check of the RAG pipeline: real document, splitter and Chroma; fake embeddings and LLM."""
import re
import tempfile
import zlib

from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage

import rag


class WordEmbeddings(Embeddings):
    embedded = 0

    def embed_query(self, text):
        v = [0.0] * 512
        for w in set(re.findall(r"\w{4,}", text.lower())):
            v[zlib.crc32(w.encode()) % 512] = 1.0
        n = sum(v) ** 0.5 or 1.0
        return [x / n for x in v]

    def embed_documents(self, texts):
        self.embedded += len(texts)
        return [self.embed_query(t) for t in texts]


class EchoLLM:
    def invoke(self, prompt):
        return AIMessage(prompt)


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    emb = WordEmbeddings()
    db = rag.open_db(rag.DOC, emb, tmp)
    count = emb.embedded
    assert count == len(rag.load_chunks(rag.DOC)) > 5

    prompt = rag.ask("Who approves the spec in the Design stage?", db, EchoLLM())
    assert "approves the spec." in prompt  # the right chunk reached the LLM
    assert "Who approves the spec in the Design stage?" in prompt
    assert len(prompt) < len(rag.DOC.read_text(encoding="utf-8"))  # only top chunks, not the whole document

    rag.open_db(rag.DOC, emb, tmp)
    assert emb.embedded == count  # reopening reuses the stored vectors
print("ok")
