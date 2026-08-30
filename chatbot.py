# ==========================================
#       Basic Rule-Based Chatbot
# =========================================
#Concepts used: if-elif, functions, loops, input/output
def get_response(user_input):
    """
    Takes the user's message, normalizes it, and returns
    a predefined reply based on simple keyword matching.
    """
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi!"
    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"
    elif "your name" in text:
        return "I'm a simple rule-based chatbot."
    elif "help" in text:
        return "You can say hello, ask how I am, or say bye to exit."
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that. Try 'help' to see what I can do."


def chat():
    """
    Runs the main chatbot loop: keeps asking for input
    until the user says something that ends the chat.
    """
    print("Chatbot: Hello! Type 'bye' to end the chat.")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print(f"Chatbot: {response}")

        if user_input.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    chat()