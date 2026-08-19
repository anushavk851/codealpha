import random
from datetime import datetime

print("=" * 45)
print("           🤖 CODEBOT CHATBOT")
print("=" * 45)
print("Bot: Hello! I'm CodeBot.")
print("Bot: How can I help you today?")
print("Bot: Type 'help' to see what I can do.")
print("Bot: Type 'bye' to end the chat.")
print("-" * 45)

name = ""

while True:

    user_input = input("You: ").lower().strip()

    # Greeting
    if user_input in ["hi", "hello", "hey", "hii"]:

        greetings = [
            "Hello! 😊",
            "Hi there! How are you?",
            "Hey! Nice to see you!"
        ]

        print("Bot:", random.choice(greetings))

    # Name
    elif "my name is" in user_input:

        name = user_input.replace("my name is", "").strip()

        if name:
            print("Bot:", "Nice to meet you, " + name.title() + "! 😊")
        else:
            print("Bot: Please tell me your name.")

    # Asking bot's name
    elif "your name" in user_input:

        print("Bot: I'm CodeBot 🤖")

        if name:
            print("Bot: And I remember that your name is",
                  name.title() + "!")

    # How are you
    elif "how are you" in user_input:

        responses = [
            "I'm doing great! Thanks for asking. 😊",
            "I'm fine! Ready to chat with you.",
            "I'm doing good! What about you?"
        ]

        print("Bot:", random.choice(responses))

    # User says they are good
    elif user_input in ["good", "fine", "great", "i am good",
                        "i am fine", "i'm good"]:

        print("Bot: That's great to hear! 😊")

    # Time
    elif "time" in user_input:

        time = datetime.now().strftime("%I:%M %p")
        print("Bot: The current time is", time)

    # Date
    elif "date" in user_input:

        date = datetime.now().strftime("%d %B %Y")
        print("Bot: Today is", date)

    # Help
    elif user_input == "help":

        print("Bot: Here are some things you can ask me:")
        print("     • Say hello")
        print("     • Tell me your name")
        print("     • Ask my name")
        print("     • Ask how I am")
        print("     • Ask for the time")
        print("     • Ask for the date")
        print("     • Say bye")

    # Exit
    elif user_input in ["bye", "exit", "quit"]:

        print("Bot: It was nice chatting with you! 😊")
        print("Bot: Goodbye!")
        print("=" * 45)
        break

    # Unknown message
    else:

        print("Bot: Hmm... I don't understand that yet. 🤔")
        print("Bot: Type 'help' to see what I can understand.")

    print()
