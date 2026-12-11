
# Basic Rule-Based Chatbot
# Task 4 - Python Automation

def chatbot():
    print("--------------------------------")
    print("       Welcome to Chatbot       ")
    print("--------------------------------")
    print("Chatbot: Hello! I am your chatbot.")
    print("Chatbot: You can say hello, how are you, or bye.")
    print("Chatbot: Type 'bye' to exit the chat.")
    print("--------------------------------")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks! How are you?")

        elif user_input == "i am fine":
            print("Chatbot: That's great to hear!")

        elif user_input == "what is your name":
            print("Chatbot: I am a Python rule-based chatbot.")

        elif user_input == "help":
            print("Chatbot: You can say hello, how are you,")
            print("          i am fine, what is your name, or bye.")

        elif user_input == "thank you":
            print("Chatbot: You're welcome!")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day.")
            break

        elif user_input == "":
            print("Chatbot: Please enter something.")

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Start the chatbot
if __name__ == "__main__":
    chatbot()
