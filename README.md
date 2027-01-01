# Simple ChatBot (RAG)

A small desktop chatbot that answers questions about a document. It finds the relevant passages in the document and has Google Gemini write the answer from them (Retrieval-Augmented Generation). Based on freeCodeCamp's [RAG Explained Simply with a Real Project](https://www.freecodecamp.org/news/rag-explained-simply-with-a-real-project/).

The included document is the AI-Native SDLC Playbook. `AI_SDLC.pdf` is the original; its pages are images with no selectable text, so the chatbot reads `AI_SDLC.md`, a transcription of it.

Try asking:

- What are the six stages?
- What should I track in the Build stage?
- What do I need before adding evals?

## Getting started

Requires Python 3 with tkinter (bundled with the standard Windows and macOS installers; on some Linux distros install `python3-tk`).

1. Install the packages (PowerShell):

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   On macOS/Linux, activate with `source venv/bin/activate`.

2. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/api-keys). Copy `.env.example` to `.env` and put the key in it.

3. Run it:

   ```bash
   python chatbot.py
   ```

The first question takes longer, because the document is being indexed. The index is saved in `chroma_db/` and reused after that.

**Privacy:** the document's text and your questions are sent to Google's Gemini API. Check Google's terms before using a confidential document.

## How it works

| Step | What happens | Where |
|------|--------------|-------|
| Load | The document's text is read (`pypdf` for PDFs) | `load_chunks()` |
| Chunk | Text is split into 500-character pieces with 50 overlap | `load_chunks()` |
| Embed and store | Gemini turns each chunk into a vector, saved in a local Chroma database | `open_db()` |
| Retrieve | The 4 chunks closest in meaning to the question are found | `ask()` |
| Generate | Gemini answers using only those chunks, or says it doesn't know | `ask()` |

All of these are in [rag.py](rag.py). [chatbot.py](chatbot.py) holds the tkinter window and `reply()`, which answers pure small talk ("hi", "how are you", "bye") itself and sends everything else to RAG. Answers are fetched on a background thread so the window stays responsive.

## Using another document

Put the file in this folder and change `DOC` at the top of [rag.py](rag.py). PDF, `.md` and `.txt` files work. If the text changes, it is re-indexed the next time you start the chatbot. PDFs made of images or scans won't work unless you transcribe them first.

## Tests

```bash
python test_chatbot.py
python test_rag.py
```

Each prints `ok`. Neither needs an API key: they use stand-ins for Gemini, so they check the pipeline but not the quality of real answers.
