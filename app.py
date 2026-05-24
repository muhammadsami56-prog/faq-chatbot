def chatbot():
    print("\n🤖 FAQ Chatbot Started (type 'exit' to stop)\n")

    faq = {
        "what is ai": "AI means Artificial Intelligence.",
        "what is python": "Python is a programming language.",
        "who are you": "I am a FAQ chatbot.",
        "what is computer": "A computer is an electronic device."
    }

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "exit":
            print("Bot: Bye 👋")
            break

        print("DEBUG:", user_input)

        if user_input in faq:
            print("Bot:", faq[user_input])
        else:
            print("Bot: Sorry, I don't know this question.")

chatbot()