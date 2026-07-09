import tkinter as tk
from tkinter import scrolledtext, messagebox
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# FAQs
faq = {
    "Hello": "Hello! Welcome to CodeAlpha FAQ Chatbot.",
    "Hi": "Hi! How can I help you today?",
    "Good Morning": "Good morning! Hope you have a wonderful day.",
    "Good Evening": "Good evening! How can I help you?",
    "Who are you?": "I am an AI-based FAQ Chatbot developed by Supriya for the CodeAlpha AI Internship.",
    "What is your name?": "My name is CodeAlpha FAQ Chatbot.",
    "How are you?": "I am doing great. Thank you!",
    "What can you do?": "I can answer frequently asked questions related to AI and programming.",
    "What is Python?": "Python is a popular programming language.",
    "Who developed Python?": "Python was developed by Guido van Rossum.",
    "What is Artificial Intelligence?": "Artificial Intelligence enables machines to perform intelligent tasks.",
    "What is AI?": "AI stands for Artificial Intelligence.",
    "What is Machine Learning?": "Machine Learning is a branch of Artificial Intelligence.",
    "What is Deep Learning?": "Deep Learning is a subset of Machine Learning.",
    "What is NLP?": "Natural Language Processing helps computers understand human language.",
    "What is Data Science?": "Data Science is the study of extracting knowledge from data.",
    "What is ChatGPT?": "ChatGPT is an AI chatbot developed by OpenAI.",
    "What is GitHub?": "GitHub is a platform to host and manage code repositories.",
    "What is VS Code?": "VS Code is a popular source code editor by Microsoft.",
    "What is Tkinter?": "Tkinter is Python's built-in GUI library.",
    "What is CodeAlpha?": "CodeAlpha provides internship opportunities and real-world projects.",
    "What is your internship?": "This chatbot was developed for the CodeAlpha AI Internship.",
    "Thank you": "You're welcome!",
    "Thanks": "Happy to help!",
    "Bye": "Goodbye! Have a nice day."
}

# ⭐ Bonus Improvement: Convert template questions to lowercase for robust matching
questions = [q.lower() for q in faq.keys()]
answers = list(faq.values())

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_answer():
    # ⭐ Bonus Improvement: Handle input formatting and lowercase conversion
    user_question = user_input.get().strip()
    user_question_lower = user_question.lower()

    if user_question == "":
        return

    # ⭐ Bonus Improvement: Compute similarity using the lowercase user string
    user_vector = vectorizer.transform([user_question_lower])
    similarity = cosine_similarity(user_vector, question_vectors)
    index = similarity.argmax()

    if similarity[0][index] > 0.2:
        answer = answers[index]
    else:
        # ✅ Change 3: Detailed unknown answer fallbacks
        answer = (
            "Sorry, I couldn't find an answer to that question.\n"
            "Please try asking about Python, AI, Machine Learning, "
            "GitHub, Data Science, CodeAlpha, or another FAQ topic."
        )

    # Enable editing to update text logs, then disable it again
    chat_box.config(state="normal")
    chat_box.insert(tk.END, "You: " + user_question + "\n", "user")
    chat_box.insert(tk.END, "Bot: " + answer + "\n\n", "bot")
    chat_box.config(state="disabled")
    
    chat_box.yview(tk.END) # Auto-scroll down
    user_input.delete(0, tk.END)

def clear_chat():
    chat_box.config(state="normal")
    chat_box.delete("1.0", tk.END)
    
    # ✅ Change 2: Re-populate stylized green welcome text inside clear_chat()
    chat_box.insert(
        tk.END,
        "🤖 Welcome to CodeAlpha AI FAQ Chatbot!\n\n",
        "bot"
    )
    chat_box.insert(
        tk.END,
        "Type your question below and press Enter or click 'Send Message'.\n\n",
        "bot"
    )
    chat_box.config(state="disabled")

def copy_text():
    chat = chat_box.get("1.0", tk.END)
    root.clipboard_clear()
    root.clipboard_append(chat)
    root.update()
    messagebox.showinfo("Success", "✓ Chat copied successfully!")

root = tk.Tk()
root.title("CodeAlpha FAQ Chatbot")
root.geometry("800x600")
root.configure(bg="#e8f4fc")

# Header section
title = tk.Label(
    root,
    text="🤖 CodeAlpha AI FAQ Chatbot",
    font=("Arial", 20, "bold"),
    bg="#e8f4fc",
    fg="navy"
)
title.pack(pady=10)

chat_box = scrolledtext.ScrolledText(root, width=85, height=18, font=("Arial", 11))
chat_box.pack(pady=10)

chat_box.tag_config("user", foreground="blue")
chat_box.tag_config("bot", foreground="green")

# ✅ Change 1: Add updated starting text with green "bot" tag applied
chat_box.insert(
    tk.END,
    "🤖 Welcome to CodeAlpha AI FAQ Chatbot!\n\n",
    "bot"
)
chat_box.insert(
    tk.END,
    "Type your question below and press Enter or click 'Send Message'.\n\n",
    "bot"
)
chat_box.config(state="disabled") # Prevent direct manual user text modifications

# Entry widget setup
user_input = tk.Entry(root, width=70, font=("Arial", 12))
user_input.pack(pady=5)
user_input.focus()

# Layout management frame for side-by-side action buttons
button_frame = tk.Frame(root, bg="#e8f4fc")
button_frame.pack(pady=5)

send_button = tk.Button(
    button_frame,
    text="Send Message",
    font=("Arial", 10, "bold"),
    bg="green",
    fg="white",
    command=get_answer,
    width=14
)
send_button.grid(row=0, column=0, padx=5)

copy_button = tk.Button(
    button_frame,
    text="Copy Chat",
    font=("Arial", 10, "bold"),
    bg="dodgerblue",
    fg="white",
    command=copy_text,
    width=14
)
copy_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear Chat",
    font=("Arial", 10, "bold"),
    bg="red",
    fg="white",
    command=clear_chat,
    width=14
)
clear_button.grid(row=0, column=2, padx=5)

# Footnote tracking label
footer = tk.Label(
    root,
    text="Developed by Supriya\nCodeAlpha Artificial Intelligence Internship\nTask 2 - FAQ Chatbot",
    bg="#e8f4fc",
    fg="gray",
    justify="center"
)
footer.pack(side="bottom", pady=10)

# Bind actions
user_input.bind("<Return>", lambda event: get_answer())

root.mainloop()