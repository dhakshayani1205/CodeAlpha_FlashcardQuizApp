import tkinter as tk
import random

quotes = [
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Never stop learning.", "Unknown"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Stay hungry, stay foolish.", "Steve Jobs")
]

def generate_quote():
    quote, author = random.choice(quotes)
    quote_label.config(text=quote)
    author_label.config(text="- " + author)

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("500x300")

quote_label = tk.Label(
    root,
    text="Click button for quote",
    wraplength=400,
    font=("Arial", 14)
)
quote_label.pack(pady=30)

author_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "italic")
)
author_label.pack()

btn = tk.Button(
    root,
    text="New Quote",
    command=generate_quote,
    font=("Arial", 12)
)
btn.pack(pady=20)

root.mainloop()