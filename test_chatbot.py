from chatbot import reply

assert reply("Hello") == "Hello! Nice to chat with you!"
assert reply("HI!") == "Hello! Nice to chat with you!"
assert reply("How are you?") == "I'm doing great! How about you?"
assert reply("ok bye") == "Goodbye! Have a great day!"
assert reply("this is which") == "Sorry, I don't understand that yet."  # no substring false positives
print("ok")
