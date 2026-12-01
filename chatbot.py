# Professional Chatbot by Adeeba Fatima
# BS Artificial Intelligence - University of Layyah

import datetime
import random

def show_welcome():
    print("=" * 50)
    print("🤖  ADEEBA AI Chatbot")
    print("=" * 50)
    print("Hello! Mera naam AI Chatbot  hai.")
    print("Mja AI Student Adeeba Fatima ne banaya hai.")
    print("Type 'help' for options | Type 'bye' to exit")
    print("=" * 50)

def get_joke():
    jokes = [
        "Teacher: Python kyun seekh rahi ho? Student: Kyunki saanp se darr nahi lagta ab! 😂",
        "Computer ko bukhar kyun hua? Kyunki usko virus ho gaya tha! 😅",
        "AI ne kaha: Main insaan nahi hun, lekin tumhari dost zarur hun! 🤖❤️"
    ]
    return random.choice(jokes)

def get_motivation():
    quotes = [
        "Tum kar sakti ho Adeeba! Har bara programmer pehle beginner hi tha. 💪",
        "Aaj thora sa, kal boht zyada. Rukna mat! ✨",
        "University of Layyah ki best AI student tum hi banogi! 🎓"
    ]
    return random.choice(quotes)

def chatbot():
    show_welcome()
    name = input("\nBot: Pehle apna naam batao? 👉 ")
    print(f"Bot: Wah {name}! Boht pyara naam hai. Chalo baat karte hain!")

    while True:
        user = input(f"\n{name}: ").lower().strip()

        if user in ["hi", "hello", "assalam o alaikum", "salam"]:
            print(f"Bot: Walaikum Assalam {name}! Kaisi ho? 😊")
        
        elif "help" in user or "menu" in user:
            print("Bot: Main ye sab kar sakti hun:")
            print("  1. time - Time bataungi")
            print("  2. date - Aaj ki date bataungi")
            print("  3. joke - Joke sunaungi")
            print("  4. motivate - Motivation dungi")
            print("  5. university - Adeeba ki university bataungi")
            print("  6. bye - Baat khatam karungi")

        elif "time" in user:
            now = datetime.datetime.now().strftime("%I:%M %p")
            print(f"Bot: Abhi time hai {now} ⏰")

        elif "date" in user:
            today = datetime.datetime.now().strftime("%d %B %Y")
            print(f"Bot: Aaj ki date hai {today} 📅")

        elif "joke" in user:
            print(f"Bot: {get_joke()}")

        elif "motivat" in user or "sad" in user or "tired" in user:
            print(f"Bot: {get_motivation()}")

        elif "university" in user:
            print("Bot: Adeeba University of Layyah me BS Artificial Intelligence parh rahi hai. 🎓")

        elif "python" in user:
            print("Bot: Python AI ki sab se best language hai! Aur Adeeba isko seekh rahi hai. 🐍")

        elif "tum kon" in user or "who are you" in user:
            print("Bot: Main Adeeba Fatima ka banaya hua Professional AI Assistant hun!")

        elif "bye" in user or "allah hafiz" in user:
            print(f"Bot: Allah Hafiz {name}! Phir milenge. Tum best ho! 👋❤️")
            break

        elif user == "":
            print("Bot: Kuch likho to sahi, main sun rahi hun! 😊")
        
        else:
            print("Bot: Hmm, ye mujhe samajh nahi aaya. 'help' likh kar dekho, main sab bata dungi.")

if __name__ == "__main__":
    chatbot()