import pyjokes
print("🤖 ChatBot Online!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("Bot: Hello! How can I help you?\n")

    elif "how are you" in user:
        print("Bot: I am doing great!")

    elif "name" in user:
        print("Bot: I am a Rule-Based Chatbot.\n")

    elif user == "good morning":
        print("Bot: Good morning!\n")

    elif user == "good night":
        print("Bot: Sweet dreams!\n")
    
    elif user == "thank you":
        print("Bot: You're welcome!\n")
    
    elif user == "help":
        print("Bot: You can say hello, hi, how are you, joke, bye.\n")
    
    elif user == "bye":
        print("Bot: Goodbye!\n")
        break

    elif "favourite color" in user:
        print("Bot: My favourite color is blue.\n")

    elif "joke" in user:
        print(f"Bot: {pyjokes.get_joke()} \n")    
    else:
        print("Bot: Sorry, I don't understand that.\n")