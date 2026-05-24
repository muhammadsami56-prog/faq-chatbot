import threading
import webbrowser
from flask import Flask, request, render_template_string

app = Flask(__name__)

# 📚 FAQ database
faq = {
    "what is ai": "AI means Artificial Intelligence, where machines simulate human intelligence.",
    "what is python": "Python is a programming language used in AI, web development, and data science.",
    "who are you": "I am your ChatGPT-style FAQ assistant 🤖",
    "what is computer": "A computer processes data and runs programs.",
    "what is internet": "The Internet is a global network connecting devices worldwide.",
    "what is html": "HTML is used to structure web pages.",
    "what is css": "CSS is used to style web pages.",
    "what is flask": "Flask is a Python web framework for building websites.",
    "how are you": "I'm just code, but I'm doing great 😄"
}

# 🎨 ChatGPT-style UI
html = """
<!DOCTYPE html>
<html>
<head>
    <title>ChatGPT Style Bot</title>
    <style>
        body {
            margin: 0;
            font-family: Arial;
            background: #0d1117;
            color: white;
        }

        .container {
            max-width: 700px;
            margin: auto;
            display: flex;
            flex-direction: column;
            height: 100vh;
        }

        .header {
            padding: 15px;
            text-align: center;
            font-size: 18px;
            font-weight: bold;
            background: #161b22;
            border-bottom: 1px solid #30363d;
        }

        .chat {
            flex: 1;
            padding: 15px;
            overflow-y: auto;
        }

        .msg {
            padding: 12px;
            margin: 10px 0;
            border-radius: 10px;
            max-width: 80%;
            line-height: 1.4;
        }

        .user {
            background: #238636;
            margin-left: auto;
            text-align: right;
        }

        .bot {
            background: #30363d;
            margin-right: auto;
        }

        .input-box {
            display: flex;
            padding: 10px;
            background: #161b22;
            border-top: 1px solid #30363d;
        }

        input {
            flex: 1;
            padding: 12px;
            border: none;
            outline: none;
            border-radius: 8px;
            background: #0d1117;
            color: white;
            border: 1px solid #30363d;
        }

        button {
            margin-left: 10px;
            padding: 12px 18px;
            border: none;
            border-radius: 8px;
            background: #238636;
            color: white;
            cursor: pointer;
        }

        button:hover {
            background: #2ea043;
        }
    </style>
</head>

<body>

<div class="container">

    <div class="header">🤖 ChatGPT Style FAQ Assistant</div>

    <div class="chat">
        {% for msg in chat %}
            <div class="msg {{ msg['type'] }}">{{ msg['text'] }}</div>
        {% endfor %}
    </div>

    <form method="POST" class="input-box">
        <input name="question" placeholder="Message chatbot..." required>
        <button type="submit">Send</button>
    </form>

</div>

</body>
</html>
"""

# 💾 chat memory
chat_history = []


@app.route("/", methods=["GET", "POST"])
def home():
    global chat_history

    if request.method == "POST":
        user_input = request.form["question"].lower().strip()

        chat_history.append({"type": "user", "text": user_input})

        reply = faq.get(user_input, "Sorry, I don't know this question yet 🤔")
        chat_history.append({"type": "bot", "text": reply})

    return render_template_string(html, chat=chat_history)


def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    threading.Timer(1.2, open_browser).start()
    app.run(debug=True)