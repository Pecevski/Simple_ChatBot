import re
import threading
import tkinter as tk
import traceback
from tkinter import scrolledtext


SMALL_TALK = set("hi hello hey there how are you ok okay bye goodbye bot".split())


def reply(text):
    words = re.findall(r"\w+", text.lower())
    # pure small talk gets a canned reply; "hi, how much vacation do I get?" is a real question
    if set(words) <= SMALL_TALK:
        padded = " " + " ".join(words) + " "
        has = lambda *phrases: any(f" {p} " in padded for p in phrases)
        if has("hi", "hello", "hey"):
            return "Hello! Nice to chat with you!"
        if has("how are you"):
            return "I'm doing great! How about you?"
        if has("bye", "goodbye"):
            return "Goodbye! Have a great day!"
    from rag import answer  # slow import, so only when a question needs it
    return answer(text)


BG = "#d9d9d9"
COLOR = {"bot": "#1e88e5", "user": "#43a047"}  # blue = bot (left), green = user (right)
NAME = {"bot": "Bot", "user": "You"}


def rounded_bubble(text, color, pad=10, r=14):
    # a Canvas sized to its wrapped text, with a smoothed polygon as the rounded outline
    c = tk.Canvas(chat, bg=BG, highlightthickness=0)
    t = c.create_text(pad + 2, pad, text=text, anchor="nw", width=260, fill="#212121", font=("Segoe UI", 10))
    w, h = c.bbox(t)[2] + pad, c.bbox(t)[3] + pad
    x0, y0, x1, y1 = 2, 2, w, h  # 2px inset so the outline isn't clipped
    # doubled corner points + smooth=True = rounded corners with straight edges
    box = c.create_polygon(x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r, x1, y1 - r, x1, y1, x1 - r, y1,
                           x0 + r, y1, x0, y1, x0, y1 - r, x0, y0 + r, x0, y0,
                           smooth=True, fill=BG, outline=color, width=2)
    c.tag_lower(box)  # outline behind the text
    c.config(width=w + 2, height=h + 2)
    return c


def add_bubble(text, who):
    # author name + rounded bubble embedded in the Text widget; the line's tag aligns it left/right
    name = tk.Label(chat, text=NAME[who], bg=BG, fg=COLOR[who], font=("Segoe UI", 9, "bold"), padx=6)
    bubble = rounded_bubble(text, COLOR[who])
    for w in (name, bubble):
        w.bind("<MouseWheel>", lambda e: chat.yview_scroll(-e.delta // 120, "units"))
        chat.window_create(tk.END, window=w)
    chat.insert(tk.END, "\n")
    chat.tag_add(who, "end-4c", "end-1c")  # name + bubble + newline


def show(text, who):
    chat.config(state=tk.NORMAL)
    add_bubble(text, who)
    chat.config(state=tk.DISABLED)
    chat.see(tk.END)


def send_message(event=None):
    text = entry.get().strip()
    if not text or send["state"] == tk.DISABLED:  # still answering the previous question
        return
    show(text, "user")
    entry.delete(0, tk.END)
    send.config(state=tk.DISABLED, text="Thinking…")
    result = []

    def work():
        try:
            result.append(reply(text))
        except ModuleNotFoundError as e:
            result.append(f"The package {e.name} is missing. Start me with: .\\venv\\Scripts\\python chatbot.py")
        except Exception as e:
            traceback.print_exc()
            result.append(f"Sorry, something went wrong: {str(e)[:200] or type(e).__name__}")

    def poll():  # tkinter widgets are only touched from the main thread
        if not result:
            root.after(100, poll)
            return
        show(result[0], "bot")
        send.config(state=tk.NORMAL, text="Send")

    threading.Thread(target=work, daemon=True).start()
    poll()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Simple Chatbot")
    root.geometry("500x400")
    root.configure(bg=BG)

    # pack the input bar first: the chat box's default height would otherwise eat the window
    bar = tk.Frame(root, bg=BG)
    bar.pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=(0, 8))

    chat = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD,
                                     bg=BG, fg="#212121", relief=tk.FLAT)
    chat.tag_config("bot", justify=tk.LEFT, lmargin1=8, spacing1=8)
    chat.tag_config("user", justify=tk.RIGHT, rmargin=8, spacing1=8)
    chat.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    entry = tk.Entry(bar)
    entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
    entry.bind("<Return>", send_message)
    entry.focus()
    send = tk.Button(bar, text="Send", command=send_message, bg="#616161", fg="white",
                     relief=tk.FLAT, padx=16)
    send.pack(side=tk.RIGHT, padx=(8, 0))

    root.mainloop()
