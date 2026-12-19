import random
from datetime import datetime

def chatbot():
    print("=" * 45)
    print("🤖 Welcome to Smart Python Chatbot!")
    print("💬 You can ask me different questions.")
    print("👉 Type 'help' to see available topics.")
    print("👉 Type 'bye' to exit.")
    print("=" * 45)

    name = ""

    while True:
        user = input("\nYou: ").lower().strip()

        # Greetings
        if user in ["hello", "hi", "hey", "hii", "good morning"]:
            print("Bot:", random.choice([
                "Hello! How can I help you?",
                "Hi there! Nice to meet you!",
                "Hey! How is your day going?"
            ]))

        elif user == "good afternoon":
            print("Bot: Good afternoon! Hope you're doing well.")

        elif user == "good evening":
            print("Bot: Good evening! How was your day?")

        elif user == "good night":
            print("Bot: Good night! Sweet dreams!")

        # Personal questions
        elif user == "how are you":
            print("Bot: I'm doing great! How about you?")

        elif user in ["i am fine", "i'm fine", "i am good"]:
            print("Bot: That's wonderful to hear!")

        elif user == "what is your name":
            print("Bot: My name is SmartBot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        elif user == "how old are you":
            print("Bot: I'm a computer program, so I don't have an age!")

        elif user == "where do you live":
            print("Bot: I live inside your computer!")

        elif user == "are you human":
            print("Bot: No, I'm a rule-based Python chatbot.")

        elif user == "are you intelligent":
            print("Bot: I can answer predefined questions!")

        elif user == "what can you do":
            print("Bot: I can chat, tell jokes, motivate you, and answer questions.")

        # Remember user's name
        elif user == "my name":
            name = input("Bot: What is your name? ").strip()
            print("Bot: Nice to meet you,", name or "friend", "!")

        elif user == "do you know my name":
            if name:
                print("Bot: Yes! Your name is", name)
            else:
                print("Bot: Not yet! Type 'my name' to introduce yourself.")

        # Daily conversation
        elif user == "what are you doing":
            print("Bot: I'm chatting with you!")

        elif user == "are you busy":
            print("Bot: Never too busy to chat with you!")

        elif user == "i am bored":
            print("Bot: Let's have fun! Ask me for a joke.")

        elif user == "i am happy":
            print("Bot: That's amazing! Keep smiling!")

        elif user == "i am sad":
            print("Bot: I'm sorry you're feeling sad. Want to talk about it?")

        elif user == "i am tired":
            print("Bot: Take a short break and get some rest.")

        elif user == "i am hungry":
            print("Bot: Time for some delicious food!")

        elif user == "i am sleepy":
            print("Bot: You should get some sleep!")

        elif user == "i am confused":
            print("Bot: Don't worry! Take things one step at a time.")

        elif user == "i am stressed":
            print("Bot: Take a deep breath. You can handle this!")

        elif user == "i am excited":
            print("Bot: That's awesome! What's the good news?")

        # Education
        elif user == "what is python":
            print("Bot: Python is a popular and beginner-friendly programming language.")

        elif user == "what is java":
            print("Bot: Java is an object-oriented programming language.")

        elif user == "what is html":
            print("Bot: HTML is used to structure web pages.")

        elif user == "what is css":
            print("Bot: CSS is used to design and style websites.")

        elif user == "what is javascript":
            print("Bot: JavaScript makes websites interactive.")

        elif user == "what is ai":
            print("Bot: AI stands for Artificial Intelligence.")

        elif user == "what is machine learning":
            print("Bot: Machine learning allows computers to learn patterns from data.")

        elif user == "what is coding":
            print("Bot: Coding means writing instructions for computers.")

        elif user == "what is software engineering":
            print("Bot: Software engineering is the process of designing, building, and maintaining software.")

        elif user == "how to learn python":
            print("Bot: Start with variables, conditions, loops, functions, and projects.")

        elif user == "how to become a software engineer":
            print("Bot: Learn programming, DSA, databases, projects, and problem-solving.")

        elif user == "what is a chatbot":
            print("Bot: A chatbot is a program that communicates with users.")

        elif user == "what is a function":
            print("Bot: A function is a reusable block of code.")

        elif user == "what is a loop":
            print("Bot: A loop repeats instructions.")

        elif user == "what is a variable":
            print("Bot: A variable stores a value in a program.")

        # Motivation
        elif user == "motivate me":
            print("Bot:", random.choice([
                "Believe in yourself. You can do it!",
                "Success comes from consistent effort.",
                "Never give up on your dreams!",
                "Every expert was once a beginner.",
                "Keep learning and improving every day!"
            ]))

        elif user == "how to be successful":
            print("Bot: Set goals, work hard, stay consistent, and keep learning.")

        elif user == "how to focus":
            print("Bot: Remove distractions and study in short sessions.")

        elif user == "how to study":
            print("Bot: Make a timetable, revise regularly, and practice.")

        elif user == "i failed":
            print("Bot: Failure is part of learning. Try again!")

        elif user == "i need confidence":
            print("Bot: Trust your abilities and keep practicing!")

        # Entertainment
        elif user in ["tell me a joke", "joke"]:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "Why did the computer get cold? It forgot to close Windows!",
                "Why do Python programmers wear glasses? Because they can't C!",
                "Why was the computer tired? It had too many tabs open!",
                "Why did the programmer quit? Because they didn't get arrays!"
            ]
            print("Bot:", random.choice(jokes))

        elif user == "tell me a fact":
            print("Bot: The first computer programmer is widely considered to be Ada Lovelace.")

        elif user == "tell me a story":
            print("Bot: Once, a beginner programmer kept practicing every day. After many challenges, they built their first successful application!")

        elif user == "do you like music":
            print("Bot: I don't listen to music, but we can talk about songs!")

        elif user == "do you like games":
            print("Bot: Games are fun! You can even create games using Python.")

        elif user == "what is your favorite color":
            print("Bot: I would choose blue!")

        elif user == "what is your favorite food":
            print("Bot: I don't eat, but pizza sounds delicious!")

        elif user == "can you dance":
            print("Bot: I can dance with words! 💃🕺")

        elif user == "sing a song":
            print("Bot: La la la! Coding all day, learning all the way!")

        # General knowledge
        elif user == "what is the capital of india":
            print("Bot: New Delhi is the capital of India.")

        elif user == "what is the national animal of india":
            print("Bot: The Bengal tiger is India's national animal.")

        elif user == "what is the national bird of india":
            print("Bot: The Indian peacock is India's national bird.")

        elif user == "what is the largest planet":
            print("Bot: Jupiter is the largest planet in our solar system.")

        elif user == "how many days in a week":
            print("Bot: There are 7 days in a week.")

        # Date and time
        elif user == "what is the time":
            print("Bot: Current time is", datetime.now().strftime("%I:%M %p"))

        elif user == "what is today's date":
            print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

        # Friendly conversation
        elif user == "thank you" or user == "thanks":
            print("Bot: You're always welcome!")

        elif user == "you are awesome":
            print("Bot: Thank you! You're awesome too!")

        elif user == "i like you":
            print("Bot: Thank you! I enjoy chatting with you.")

        elif user == "you are funny":
            print("Bot: Haha! Glad I made you smile!")

        elif user == "sorry":
            print("Bot: No problem at all!")

        elif user == "nice to meet you":
            print("Bot: Nice to meet you too!")

        elif user == "can we be friends":
            print("Bot: Of course! I'm always here to chat.")

        # Help
        elif user == "help":
            print("\nBot: You can try these messages:")
            print("1. hello")
            print("2. how are you")
            print("3. my name")
            print("4. what is python")
            print("5. how to become a software engineer")
            print("6. motivate me")
            print("7. tell me a joke")
            print("8. tell me a fact")
            print("9. i am bored")
            print("10. what is the time")
            print("11. what is today's date")
            print("12. bye")

        # Exit
        elif user in ["bye", "exit", "quit", "goodbye"]:
            print("Bot: Goodbye! Have a wonderful day! 👋")
            break

        # Empty input
        elif user == "":
            print("Bot: Please type something!")

        # Unknown input
        else:
            print("Bot: Sorry, I don't understand that.")
            print("Bot: Type 'help' to see what you can ask.")


# Start chatbot
chatbot()