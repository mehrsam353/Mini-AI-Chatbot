import random


responses = {
    "hello": [
        "Hello! 👋",
        "Hi! How are you?",
        "Hey! Nice to meet you!"
    ],

    "how are you": [
        "I'm doing great!",
        "I'm good! 😎",
        "I'm ready to chat!"
    ],

    "python": [
        "Python is awesome! 🐍",
        "I love Python!",
        "Python is great for programming."
    ],

    "minecraft": [
        "Minecraft is awesome! ⛏️",
        "Do you like Survival or Creative?",
        "Creeper? Aww man! 💥"
    ],

    "bye": [
        "Goodbye! 👋",
        "See you later!",
        "Bye! Have a great day!"
    ]
}


def chatbot(message):
    message = message.lower().strip()

    for keyword, reply_list in responses.items():
        if keyword in message:
            return random.choice(reply_list)

    return "I don't understand that yet. 🤔"


print("🤖 Mini AI Chatbot")
print("Type 'help' for commands.")
print("Type 'exit' to quit.")

while True:
    try:
        user = input("\nYou: ").strip()

        if user.lower() == "exit":
            print("Bot: Goodbye! 👋")
            break

        if user.lower() == "help":
            print("""
Commands:
help  -> Show commands
exit  -> Exit chatbot
""")
            continue

        if not user:
            print("Bot: Please type something.")
            continue

        print("Bot:", chatbot(user))

    except KeyboardInterrupt:
        print("\nBot: Goodbye! 👋")
        break
    except Exception as error:
        print(f"❌ Error: {error}")
