import datetime

# Rule-based Chatbot using if-elif-else
def simple_chatbot():
    print("Hello! I am Nova 🤖")
    print("I can chat, tell you the date & time, and even do simple math!")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower().strip()

        # Greetings
        if "hello" in user_input or "hi" in user_input:
            print("Nova: Hi there! How can I assist you?")

        # Asking about chatbot
        elif "your name" in user_input:
            print("Nova: I'm a simple chatbot created to help you. You can call me Nova!")

        # How are you
        elif "how are you" in user_input:
            print("Nova: I'm just a program, but I'm doing fine! How about you?")

        # Date
        elif "date" in user_input:
            today = datetime.date.today()
            print(f"Nova: Today's date is {today.strftime('%B %d, %Y')}.")

        # Time
        elif "time" in user_input:
            now = datetime.datetime.now()
            print(f"Nova: The current time is {now.strftime('%I:%M %p')}.")

        # Simple math
        elif "calculate" in user_input:
            try:
                expression = user_input.replace("calculate", "").strip()
                result = eval(expression)
                print(f"Nova: The result is {result}")
            except:
                print("Nova: Sorry, I couldn't calculate that. Please try again with a simple math expression.")

        # Exit
        elif "bye" in user_input:
            print("Nova: Goodbye! Have a great day! 👋")
            break

        # Default response
        else:
            print("Nova: I'm sorry, I don't understand that. Can you try asking something else?")

# Run the chatbot
simple_chatbot()
