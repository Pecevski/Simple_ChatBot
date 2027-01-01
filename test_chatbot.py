import sys
import types

# stand-in for the RAG module, so this runs without packages, network or an API key
sys.modules["rag"] = types.SimpleNamespace(answer=lambda q: f"RAG: {q}")
from chatbot import reply

assert reply("Hello") == "Hello! Nice to chat with you!"
assert reply("HI!") == "Hello! Nice to chat with you!"
assert reply("How are you?") == "I'm doing great! How about you?"
assert reply("ok bye") == "Goodbye! Have a great day!"
# anything that isn't pure small talk goes to RAG, even if it opens with a greeting
for q in ("this is which", "Hi, how much vacation do I get?", "???"):
    assert reply(q) == f"RAG: {q}"
print("ok")
