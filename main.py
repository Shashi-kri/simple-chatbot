# Simple Rule-Based Chatbot

def display_welcome():
    """Print a welcome banner when the chatbot starts."""
    print("\n" + "-" * 40)
    print("       Simple Chatbot")
    print("-" * 40)
    print("\nBot:")
    print("  Hello! I'm your chatbot.")
    print("  Type 'bye' anytime to exit.\n")


def get_bot_response(user_input):
    if user_input in ("hello", "hi", "hey", "hii"):
        return "Hi! Nice to meet you."

    elif user_input in ("how are you", "how are you?", "how are you doing?", "how are you doing"):
        return "I'm doing well, thanks for asking!"

    elif user_input in ("what is your name", "what is your name?", "who are you?", "who are you"):
        return "I'm a simple Python chatbot."

    elif user_input in ("thank you", "thanks"):
        return "You're welcome! Happy to help."

    elif user_input == "good morning":
        return "Good morning! Hope you have a wonderful day."

    elif user_input == "good afternoon":
        return "Good afternoon! How's your day going?"

    elif user_input == "good evening":
        return "Good evening! Hope you had a great day."

    elif user_input == "bye":
        return "Goodbye! Have a great day!"

    else:
        return "I'm sorry, I don't understand that. Please try another question."

display_welcome()

while True:
    print("-" * 40)

    # Get input from the user and clean it up
    user_input = input("You:\n  ").strip().lower()

    # Skip empty input without crashing
    if not user_input:
        continue

    response = get_bot_response(user_input)

    print("\nBot:")
    print(f"  {response}\n")

    # End the conversation when the user says bye
    if user_input == "bye":
        break


