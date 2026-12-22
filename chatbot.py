"""DetectiveBot: a text chatbot that solves mysteries with you."""
import random

# Each suspect owns one drink, one item and one entry time.
SUSPECTS = {
    "riya": {"drink": "coffee", "item": "red pen", "time": "6:10 PM",
             "alibi": "I was in the library all evening."},
    "kabir": {"drink": "masala chai", "item": "blue scarf", "time": "6:25 PM",
              "alibi": "I left early to catch my bus."},
    "meera": {"drink": "mango juice", "item": "pair of earphones", "time": "6:40 PM",
              "alibi": "I was at basketball practice."},
}
PLACES = ["desk", "chair", "door"]


def clean(text):
    """Lower-case the text, drop punctuation and extra spaces."""
    kept = "".join(ch for ch in text.lower() if ch.isalnum() or ch == " ")
    return " ".join(kept.split())


def search(place, culprit):
    """Return the clue found at a place."""
    facts = SUSPECTS[culprit]
    if place == "desk":
        return f"On the desk there is a half-finished cup of {facts['drink']}."
    elif place == "chair":
        return f"Under the chair you find a {facts['item']}."
    else:
        return f"The door log shows someone entered at {facts['time']}."


def profile(name):
    """Return what a suspect says when questioned."""
    facts = SUSPECTS[name]
    return (f"{name.title()} says: \"{facts['alibi']} I like {facts['drink']}, "
            f"I carry a {facts['item']}, and my ID was last used at {facts['time']}.\"")


def help_text():
    return ("Try: search desk / search chair / search door, "
            "ask riya / ask kabir / ask meera,\n     notes, accuse <name>, "
            "new case, help, exit.")


def get_response(message, name, case):
    """Choose a reply. 'case' holds the culprit, clues and solved status."""
    if message == "":
        return "You didn't type anything, detective. Type 'help' for ideas."
    elif message in ("hi", "hello", "hey", "good morning", "good evening"):
        return f"Hello, Detective {name}! Ready to investigate?"
    elif message in ("how are you", "how are you doing"):
        return "Alert and suspicious, as a good assistant should be."
    elif message in ("what is your name", "who are you"):
        return "I am DetectiveBot, your Python chatbot partner."
    elif message in ("what can you do", "help"):
        return help_text()
    elif message in ("thanks", "thank you"):
        return "You're welcome, partner!"
    elif message == "suspects":
        return "Riya, Kabir and Meera."
    elif message.startswith("search ") and message[7:] in PLACES:
        clue = search(message[7:], case["culprit"])
        if clue not in case["clues"]:
            case["clues"].append(clue)
        return clue
    elif message.startswith("ask ") and message[4:] in SUSPECTS:
        return profile(message[4:])
    elif message == "notes":
        if not case["clues"]:
            return "Your notebook is empty. Try 'search desk'."
        return "Your clues:\n     - " + "\n     - ".join(case["clues"])
    elif message.startswith("accuse ") and message[7:] in SUSPECTS:
        if case["solved"]:
            return "This case is closed. Type 'new case' to play again."
        elif len(case["clues"]) < 2:
            return "A good detective needs at least 2 clues before accusing."
        elif message[7:] == case["culprit"]:
            case["solved"] = True
            return (f"Case solved! {message[7:].title()} took the project file. "
                    f"Clues used: {len(case['clues'])}.")
        else:
            return "The evidence doesn't match. Check your notes again."
    elif message == "new case":
        case.update(new_case())
        return "A new case is open. The culprit may be someone else this time!"
    else:
        return "That's not in my case files. Type 'help' to see what I understand."


def new_case():
    """Create a fresh mystery with a random culprit."""
    return {"culprit": random.choice(list(SUSPECTS)), "clues": [], "solved": False}


def main():
    print("Welcome to DetectiveBot - an AI-style Chatbot!")
    name = input("Please enter your name: ").strip() or "Stranger"
    print(f"Chatbot: Hello {name}! A project file vanished from the lab.")
    print("Chatbot: Suspects are Riya, Kabir and Meera.")
    print("Chatbot: " + help_text())
    case = new_case()

    while True:
        try:
            message = clean(input("You: "))
        except (EOFError, KeyboardInterrupt):
            message = "exit"
            print()
        if message in ("exit", "quit", "bye", "goodbye"):
            print(f"Chatbot: Goodbye, Detective {name}! Have a nice day.")
            break
        print("Chatbot: " + get_response(message, name, case))


if __name__ == "__main__":
    main()
