import os
import httpx2
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load environment variables from the .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = "gemini-3.1-flash-lite"

BASE_SYSTEM_INSTRUCTION = (
    "You are a helpful study assistant for a college student. "
    "Give simple, clear and accurate answers."
)

# Check that the API key is present before starting
if not API_KEY or API_KEY == "your_api_key_here":
    print("Error: GEMINI_API_KEY is missing or not set in your .env file.")
    print("Please add your valid Gemini API key to .env and try again.")
    raise SystemExit(1)

# Initialize the official Google GenAI client
client = genai.Client(api_key=API_KEY)

# Optional stretch goal: let the user choose a study subject at startup
SUBJECTS = {
    "1": "Python",
    "2": "DBMS",
    "3": "Artificial Intelligence",
}


def choose_system_instruction() -> str:
    """Allow the user to pick a study subject at startup (optional stretch goal)."""
    print("Select a study subject (or press Enter for General):")
    print("1. Python")
    print("2. DBMS")
    print("3. Artificial Intelligence")
    print("4. General (All subjects)")

    choice = input("Enter choice (1-4): ").strip()
    subject = SUBJECTS.get(choice)

    if subject:
        print(f"Subject set to: {subject}\n")
        return (
            f"{BASE_SYSTEM_INSTRUCTION} "
            f"Focus your answers on the subject: {subject}. "
            f"Keep explanations relevant to {subject}."
        )

    print("Subject set to: General\n")
    return BASE_SYSTEM_INSTRUCTION


SYSTEM_INSTRUCTION = BASE_SYSTEM_INSTRUCTION


def ask_llm(prompt: str) -> str:
    """Send a user prompt to Gemini and return the generated text safely."""
    try:
        interaction = client.interactions.create(
            model=MODEL_ID,
            input=prompt,
            system_instruction=SYSTEM_INSTRUCTION,
            timeout=30.0,
        )
        return interaction.output_text or "Sorry, I did not receive a text response."

    except errors.APIError as err:
        error_text = f"{err.status or ''} {err.message or ''}".upper()
        if err.code in (401, 403) or "API_KEY_INVALID" in error_text or "API KEY" in error_text:
            return (
                "API Error: Your Gemini API key appears invalid or unauthorized. "
                "Please check GEMINI_API_KEY in your .env file."
            )
        if err.code == 429 or "RESOURCE_EXHAUSTED" in error_text or "QUOTA" in error_text:
            return (
                "Quota Error: Free-tier rate limit or quota reached. "
                "Please wait a moment and try again."
            )
        return f"API Error ({err.code}): {err.message or 'Unable to get a response from Gemini.'}"

    except (ConnectionError, TimeoutError, OSError, httpx2.HTTPError):
        return (
            "Network Error: Could not connect to the Gemini API (or the request timed out). "
            "Please check your internet connection and try again."
        )

    except Exception as err:
        error_text = str(err).upper()
        if "API_KEY_INVALID" in error_text or "API KEY NOT VALID" in error_text or "401" in error_text or "403" in error_text:
            return (
                "API Error: Your Gemini API key appears invalid or unauthorized. "
                "Please check GEMINI_API_KEY in your .env file."
            )
        if "429" in error_text or "RESOURCE_EXHAUSTED" in error_text or "QUOTA" in error_text:
            return (
                "Quota Error: Free-tier rate limit or quota reached. "
                "Please wait a moment and try again."
            )
        if (
            "TIMED OUT" in error_text
            or "TIMEOUT" in error_text
            or "CONNECT" in error_text
            or "GETADDRINFO" in error_text
            or "11001" in error_text
            or "DNS" in error_text
        ):
            return (
                "Network Error: Could not connect to the Gemini API (or the request timed out). "
                "Please check your internet connection and try again."
            )
        return f"Unexpected Error: {err}"


def main() -> None:
    """Run the terminal chatbot loop."""
    global SYSTEM_INSTRUCTION

    print("=== SkillMe Week 1: Gemini Study Assistant ===")
    SYSTEM_INSTRUCTION = choose_system_instruction()
    print("Type your question below, or type 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot closed. Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("Chatbot closed. Goodbye!")
            break

        reply = ask_llm(user_input)
        print(f"\nGemini: {reply}\n")


if __name__ == "__main__":
    main()
