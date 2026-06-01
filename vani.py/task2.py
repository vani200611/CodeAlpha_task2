from tkinter import *
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# FAQ Questions
questions = [
    "What is your name",
    "How are you",
    "What courses do you offer",
    "Where are you located",
    "What is Artificial Intelligence",
    "Who created you",
    "What is Python",
    "Can you help me"
]

# FAQ Answers
answers = [
    "My name is CodeAlpha Chatbot.",
    "I am fine. What about you?",
    "We offer Python, AI and Web Development courses.",
    "We are available online.",
    "Artificial Intelligence is the simulation of human intelligence in machines.",
    "I was created using Python programming.",
    "Python is a popular programming language.",
    "Yes, I will try my best to help you."
]

# Convert text into vectors
vectorizer = CountVectorizer()

question_vectors = vectorizer.fit_transform(questions)

# chatbot function
def chatbot_reply():

    user_input = input_box.get()

    # convert user question into vector
    user_vector = vectorizer.transform([user_input])

    # calculate similarity
    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    # best matching question
    index = np.argmax(similarity)

    # get answer
    response = answers[index]

    # show response
    output_box.config(state=NORMAL)

    output_box.insert(
        END,
        "You : " + user_input + "\n"
    )

    output_box.insert(
        END,
        "Bot : " + response + "\n\n"
    )

    output_box.config(state=DISABLED)

    # clear input
    input_box.delete(0, END)

# clear chat function
def clear_chat():

    output_box.config(state=NORMAL)

    output_box.delete("1.0", END)

    output_box.config(state=DISABLED)

# exit function
def close_app():
    root.destroy()

# GUI Window
root = Tk()

root.title("FAQ Chatbot")

root.geometry("700x550")

root.config(bg="white")

# heading
Label(
    root,
    text="AI FAQ Chatbot",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="darkblue"
).pack(pady=15)

# info
Label(
    root,
    text="Ask any question related to AI or Programming",
    font=("Arial", 11),
    bg="white"
).pack()

# chat output
output_box = Text(
    root,
    height=18,
    width=75,
    font=("Arial", 11),
    state=DISABLED
)

output_box.pack(pady=15)

# input label
Label(
    root,
    text="Enter Your Question",
    font=("Arial", 12, "bold"),
    bg="white"
).pack()

# input box
input_box = Entry(
    root,
    width=50,
    font=("Arial", 12)
)

input_box.pack(pady=10)

# send button
Button(
    root,
    text="Send",
    command=chatbot_reply,
    bg="lightblue",
    width=15,
    font=("Arial", 11, "bold")
).pack(pady=5)

# clear button
Button(
    root,
    text="Clear Chat",
    command=clear_chat,
    bg="lightyellow",
    width=15
).pack(pady=5)

# exit button
Button(
    root,
    text="Exit",
    command=close_app,
    bg="lightcoral",
    width=15
).pack(pady=5)

root.mainloop()