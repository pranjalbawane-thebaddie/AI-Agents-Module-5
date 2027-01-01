from agent.core import Agent

def main():
    agent = Agent()
    print("Mini AI Agent — type 'quit' to exit.")
    print("Try: calculate 8 * (5 + 2) | date | remember finish README")
    while True:
        try:
            user_text = input("\\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\\nGoodbye!")
            break
        if user_text.lower() in {"quit", "exit"}:
            print("Agent: Goodbye!")
            break
        print("Agent:", agent.run(user_text))

if __name__ == "__main__":
    main()
