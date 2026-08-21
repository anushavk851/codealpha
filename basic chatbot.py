# Basic Chatbot 
 
print("         BASIC CHATBOT") 
print("Hello! I am a simple chatbot.") 
print("You can say: hello, how are you, bye") 
print("") 
 
while True: 
 
    user_input = input("You: ").lower() 
 
    if user_input == "hello": 
        print("Bot: Hi! Nice to meet you.") 
 
    elif user_input == "how are you": 
        print("Bot: I'm fine, thanks!") 
 
    elif user_input == "what is your name": 
        print("Bot: My name is CodeBot.") 
 
    elif user_input == "help": 
        print("Bot: You can say hello, ask how I am, or say bye.") 
 
    elif user_input == "bye": 
        print("Bot: Goodbye! Have a nice day!") 
        break 
 
    else: 
        print("Bot: Sorry, I don't understand that.") 
 
    print()
