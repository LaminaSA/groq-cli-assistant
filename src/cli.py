from groq import Groq


# 1. Create the client with your API key
client = Groq(api_key="YOUR_API_KEY_HERE"")


def main() -> None:
    """Simple interactive CLI loop for talking to a Groq LLM."""
    print("Groq CLI Assistant")
    print("Type 'q', 'quit' or 'exit' to end the session.\n")

    while True:
        # 2. Ask the user for a question
        user_input = input("Ask the AI something: ")

        # Exit condition
        if user_input.lower().strip() in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        # Avoid sending empty messages
        if not user_input.strip():
            print("Please type a question before pressing Enter.\n")
            continue

        # 3. Call the Groq chat completion API
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",  # or another supported model
                messages=[
                    {"role": "user", "content": user_input}
                ],
            )

            # 4. Print the AI's reply
            print("\nAI reply:\n")
            print(response.choices[0].message.content)
            print()  # blank line for readability

        except Exception as e:
            # Basic error handling – log the error but don't crash the program
            print("Sorry, something went wrong talking to the AI.")
            print(f"Details: {e}\n")


if __name__ == "__main__":
    main()
