# Simple ChatBot

A small desktop chatbot with a dark, chat-style window. It answers a handful of everyday phrases using simple rule-based matching — no AI model, no network access, no third-party dependencies.

## Features

- **Greets you** — say "hi" or "hello" and it says hello back.
- **Small talk** — ask "how are you" and it answers.
- **Says goodbye** — "bye" gets a farewell.
- **Fallback reply** — anything else gets *"Sorry, I don't understand that yet."*
- **Case- and punctuation-insensitive** — `Hello`, `HI!` and `how are you?` all work.
- **Whole-word matching** — "this" does not trigger "hi", "which" does not trigger "hi".
- **Chat UI** — messenger-style balloons in a scrolling transcript: on a grey background, the bot's replies (labelled **Bot**) have a rounded **blue** outline and sit on the **left**, yours (labelled **You**) have a rounded **green** outline and sit on the **right**. Long messages wrap inside the balloon. Send with the **Send** button or the **Enter** key. Empty input is ignored.

### Example

```
You: hello
Bot: Hello! Nice to chat with you!
You: how are you?
Bot: I'm doing great! How about you?
You: what's the weather?
Bot: Sorry, I don't understand that yet.
You: bye
Bot: Goodbye! Have a great day!
```

## Tech used

| Piece | Purpose |
|-------|---------|
| **Python 3** | Language; everything is in the standard library |
| **[tkinter](https://docs.python.org/3/library/tkinter.html)** (`tk`, `scrolledtext`) | Desktop GUI: window, scrollable chat box, input field and Send button |
| **[re](https://docs.python.org/3/library/re.html)** | Tokenises input into words so matching is case- and punctuation-insensitive |

### How it works

`reply(text)` in [chatbot.py](chatbot.py) is the whole "brain":

1. Lower-case the input and extract words with `re.findall(r"\w+", ...)`.
2. Re-join them with single spaces and pad both ends with a space.
3. Check whether ` <phrase> ` appears in that string. Padding is what makes matching whole-word, so multi-word phrases like "how are you" work too.
4. Return the first matching canned response, or the fallback.

`send_message()` is the GUI glue: it calls `add_bubble()` for the user's message and the bot's reply, then scrolls to the bottom. `add_bubble()` embeds an author-name `Label` and a rounded-outline `Canvas` (`rounded_bubble()`, a smoothed polygon sized to the wrapped text) in the read-only `ScrolledText` widget, and a per-line tag aligns it left (bot) or right (user).

Rules are checked in order (greeting → how are you → bye), so if a message contains several, the first one wins.

## Getting started

Requires Python 3 with tkinter (bundled with the standard Windows and macOS installers; on some Linux distros install `python3-tk`).

```bash
python chatbot.py
```

## Tests

```bash
python test_chatbot.py
```

Prints `ok` if all assertions pass. The tests cover the greeting, small-talk and goodbye replies, case/punctuation handling, and the whole-word matching (no substring false positives).

## Extending it

Add another `if has("phrase", "other phrase"): return "..."` line to `reply()` in [chatbot.py](chatbot.py) and a matching assertion in [test_chatbot.py](test_chatbot.py).

## Project structure

```
Simple_ChatBot/
├── chatbot.py        # reply logic + tkinter UI
├── test_chatbot.py   # assertion-based tests for reply()
└── README.md
```
