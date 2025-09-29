# chatbot.py
# A simple rule-based chatbot using if-else conditions
# Topic: Health & Fitness Assistant

def chatbot():
    print("🤖 Chatbot: Hi! I’m your Health & Fitness Assistant.")
    print("Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hi", "hello", "hey"]:
            print("🤖 Chatbot: Hello! How are you feeling today?")

        elif "diet" in user_input:
            print("🤖 Chatbot: A balanced diet includes fruits, vegetables, proteins, and whole grains.")

        elif "exercise" in user_input:
            print("🤖 Chatbot: Regular exercise like walking, jogging, or yoga keeps you fit and healthy!")

        elif "water" in user_input:
            print("🤖 Chatbot: Drinking 7-8 glasses of water daily is recommended.")

        elif "sleep" in user_input:
            print("🤖 Chatbot: Adults need 7–8 hours of good sleep for proper rest and recovery.")

        elif "stress" in user_input:
            print("🤖 Chatbot: Try meditation, deep breathing, or light exercise to reduce stress.")

        elif user_input in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! Stay healthy! 💪")
            break

        else:
            print("🤖 Chatbot: Sorry, I don’t understand. Can you rephrase?")

if __name__ == "__main__":
    chatbot()
