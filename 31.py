print("🤖 Simple Chatbot")
print("Type 'bye' to exit.")
while True:
    try:
        user = input("You: ").lower().strip()
        if user == "bye":
            print("Bot: Goodbye! Have a nice day 😊")
            break
        elif user in ["hi", "hello", "hey"]:
            print("Bot: Hello! How can I help you?")
        elif user == "how are you":
            print("Bot: I am fine, thank you!")
        elif user == "what is your name":
            print("Bot: My name is SimpleBot.")
        elif user == "what can you do":
            print("Bot: I can answer some basic questions and respond to greetings.")
        elif user == "what is python":
            print("Bot: Python is a popular programming language.")
        elif user == "who created python":
            print("Bot: Python was created by Guido van Rossum.")
        else:
            print("Bot: Sorry, I don't understand that question.")
    except Exception as e:
        print("Bot: Something went wrong. Please try again.")