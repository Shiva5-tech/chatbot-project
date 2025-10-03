# Simple Rule-Based Chatbot using if-else

print("Hello! I am ChatBot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()   # take input and convert to lowercase
    
    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")
    
    elif "your name" in user_input:
        print("Bot: I am a simple rule-based chatbot created in Python.")
    
    elif "how are you" in user_input:
        print("Bot: I'm doing great, thank you for asking! How are you?")
    
    elif "time" in user_input:
        from datetime import datetime
        now = datetime.now()
        print("Bot: Current time is", now.strftime("%H:%M:%S"))
    
    elif "date" in user_input:
        from datetime import datetime
        today = datetime.today()
        print("Bot: Today's date is", today.strftime("%Y-%m-%d"))
    
    elif "bye" in user_input or "exit" in user_input:
        print("Bot: Goodbye! Have a nice day 😊")
        break
    
    else:
        print("Bot: Sorry, I don’t understand that. Can you rephrase?")
