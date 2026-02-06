import random

def ai_reply(user_input):
    user_input = user_input.lower()

    greetings = ["hi", "hello", "hey"]
    feelings = ["how are you", "how r you"]
    bye_words = ["bye", "goodbye", "exit"]

    if user_input in greetings:
        return random.choice([
            "Hello! 😊",
            "Hey there!",
            "Hi! How can I help you?"
        ])

    elif user_input in feelings:
        return random.choice([
            "I'm doing great! Thanks for asking 💫",
            "I'm fine! What about you?",
            "All good here 😄"
        ])

    elif "your name" in user_input:
        return "I'm MiniAI 🤖"

    elif "help" in user_input:
        return "I can chat with you! Try saying hi, asking my name, or saying bye."

    elif user_input in bye_words:
        return "Goodbye! Have a nice day 🌸"

    else:
        return random.choice([
            "Interesting 🤔",
            "Tell me more!",
            "I’m still learning 😅",
            "That’s cool!"
        ])


print("MiniAI Messenger 🤖")
print("Type 'bye' to exit\n")

while True:
    user_message = input("You: ")
    reply = ai_reply(user_message)
    print("MiniAI:", reply)

    if user_message.lower() == "bye":
        break
