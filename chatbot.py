def chatbot():
    print("🤖 ChatBot: Hi there! I'm your friendly bot. Type 'exit' to end the chat.\n")

    while True:
        user_input = input("👤 You: ").lower().strip()

        if user_input == 'exit':
            print("🤖 ChatBot: Goodbye! Have a great day! 👋")
            break
        elif user_input in ['hi', 'hello', 'hey']:
            print("🤖 ChatBot: Hello! 😊 How can I help you today?")
        elif user_input in ['how are you', 'how are you doing']:
            print("🤖 ChatBot: I'm just code, but I feel awesome when you talk to me! 💻💙")
        elif user_input in ['bye', 'goodbye']:
            print("🤖 ChatBot: Bye! Take care. 🖐️")
        elif user_input in ['what can you do', 'help']:
            print("🤖 ChatBot: I can respond to greetings and simple questions. Try saying 'hello', 'how are you', or 'bye' 😊")
        elif 'your name' in user_input:
            print("🤖 ChatBot: I'm ChatBot. Simple and sweet! 😄")
        else:
            print("🤖 ChatBot: Hmm... I don't understand that yet. Try something simple! 🤔")

# Run the chatbot
if __name__ == "__main__":
    chatbot()
