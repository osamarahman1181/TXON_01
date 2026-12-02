import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API credentials from the .env file
load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")
BASE_URL = os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1")
MODEL_NAME = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

if not API_KEY:
    raise ValueError("Missing LLM_API_KEY. Check your .env file.")

# Initialize the AI API client
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def summarize_text(article_text: str) -> str:
    """Sends text to the LLM API and returns a 3-bullet summary."""
    system_prompt = (
        "You are a precise text summarization assistant. "
        "Summarize the provided text into a brief 2-sentence overview followed by "
        "exactly 3 concise, high-impact bullet-point takeaways. "
        "Rely strictly on the provided text without adding outside facts."
    )

    user_prompt = f"Summarize the following text:\n\n{article_text}"

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,
        max_tokens=300,
    )

    return response.choices[0].message.content.strip()


def get_user_text() -> str:
    """Collects input from either direct console typing or a local .txt file."""
    print("\n=== TXON Task 01: AI Text Summarizer ===")
    print("1. Type or paste text directly in the console")
    print("2. Load text from a local .txt file")
    choice = input("\nSelect an option (1 or 2): ").strip()

    if choice == "1":
        print("\nEnter or paste your text below (press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        return "\n".join(lines).strip()

    elif choice == "2":
        file_path = input("\nEnter .txt filename (press Enter for 'article.txt'): ").strip()
        if not file_path:
            file_path = "article.txt"

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read().strip()

    else:
        raise ValueError("Invalid choice. Please enter 1 or 2.")


def save_summary(summary: str, output_path: str = "summary_output.txt") -> None:
    """Writes the formatted summary to an output text file."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("=== GENERATED SUMMARY ===\n\n")
        file.write(summary + "\n")


def main():
    try:
        text = get_user_text()
        if not text:
            print("No text was provided. Exiting.")
            return

        print("\nGenerating summary...")
        summary = summarize_text(text)

        print("\n" + "=" * 45)
        print("SUMMARY & KEY TAKEAWAYS")
        print("=" * 45)
        print(summary)
        print("=" * 45)

        save_summary(summary)
        print("\nSummary saved to 'summary_output.txt'.")

    except Exception as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()