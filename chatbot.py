def chatbot():
    print("===== Simple Chatbot =====")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hello! How can I help you?")
        elif user == "how are you":
            print("Bot: I'm doing great. Thanks for asking!")
        elif user == "what is your name":
            print("Bot: I am a simple Python chatbot.")
        elif user == "help":
            print("Bot: You can say hello, ask my name, ask how I am, or type 'bye' to exit.")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()