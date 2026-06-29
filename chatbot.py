def chatbot():
    print("=====================================")
    print("      Welcome to Basic Chatbot")
    print("Type 'bye' to exit the chatbot.")
    print("=====================================")

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello":
            print("Bot: Hi! How can I help you today?")

        elif user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How are you?")

        elif user == "i am fine":
            print("Bot: That's great to hear!")

        elif user == "what is your name":
            print("Bot: I'm CodeAlpha Chatbot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "help":
            print("Bot: You can ask me simple questions like:")
            print("- hello")
            print("- how are you")
            print("- what is your name")
            print("- who created you")
            print("- bye")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")

if __name__ == "__main__":
    chatbot()