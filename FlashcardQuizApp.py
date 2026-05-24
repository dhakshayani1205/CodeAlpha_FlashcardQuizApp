import tkinter as tk

flashcards = [
    {
        "question": "What is Python?",
        "answer": "Python is a programming language."
    },
    {
        "question": "What is HTML?",
        "answer": "HTML is used to create web pages."
    },
    {
        "question": "What is CSS?",
        "answer": "CSS styles web pages."
    },
    {
        "question": "What is Java?",
        "answer": "Java is an object-oriented programming language."
    }
]

current = 0

def show_question():
    card_label.config(text=flashcards[current]["question"])

def show_answer():
    card_label.config(text=flashcards[current]["answer"])

def next_card():
    global current
    current = (current + 1) % len(flashcards)
    show_question()

root = tk.Tk()
root.title("Flashcard Quiz App")
root.geometry("500x300")

card_label = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    wraplength=400
)
card_label.pack(pady=40)

show_btn = tk.Button(
    root,
    text="Show Answer",
    command=show_answer,
    font=("Arial", 12)
)
show_btn.pack(pady=10)

next_btn = tk.Button(
    root,
    text="Next",
    command=next_card,
    font=("Arial", 12)
)
next_btn.pack(pady=10)

show_question()

root.mainloop()
