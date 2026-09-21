import re
import tkinter as tk
from tkinter import scrolledtext


def reply(text):
    # match whole words/phrases, so "this" doesn't trigger "hi"
    padded = " " + " ".join(re.findall(r"\w+", text.lower())) + " "
    has = lambda *phrases: any(f" {p} " in padded for p in phrases)
    if has("hi", "hello"):
        return "Hello! Nice to chat with you!"
    if has("how are you"):
        return "I'm doing great! How about you?"
    if has("bye"):
        return "Goodbye! Have a great day!"
    return "Sorry, I don't understand that yet."


def send_message(event=None):
    text = entry.get().strip()
    if not text:
        return
    chat.config(state=tk.NORMAL)
    chat.insert(tk.END, f"You: {text}\n", "user")
    chat.insert(tk.END, f"Bot: {reply(text)}\n", "bot")
    chat.config(state=tk.DISABLED)
    chat.see(tk.END)
    entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Simple Chatbot")
    root.geometry("500x400")
    root.configure(bg="#0b0f2a")

    # pack the input bar first: the chat box's default height would otherwise eat the window
    bar = tk.Frame(root, bg="#0b0f2a")
    bar.pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=(0, 8))

    chat = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD,
                                     bg="#0b0f2a", fg="white", relief=tk.FLAT)
    chat.tag_config("user", foreground="#4fc3f7")
    chat.tag_config("bot", foreground="#69f0ae")
    chat.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    entry = tk.Entry(bar)
    entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
    entry.bind("<Return>", send_message)
    entry.focus()
    tk.Button(bar, text="Send", command=send_message, bg="#e91e8c", fg="white",
              relief=tk.FLAT, padx=16).pack(side=tk.RIGHT, padx=(8, 0))

    root.mainloop()
