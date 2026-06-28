# main.py
import sys
from agents.idea_generator import generate_ideas
from agents.content_writer import write_content
from agents.telegram_publisher import publish_to_telegram
from config import validate_config


def print_divider():
    print("\n" + "=" * 60 + "\n")


def parse_selected_idea(ideas_text: str, choice: int) -> str:
    lines = ideas_text.strip().split("\n")
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(f"{choice}.") or stripped.startswith(f"{choice} "):
            return stripped
    return f"Idea number {choice} from the list."


def get_user_topic() -> str:
    topic = input("Enter Topic: ").strip()
    if not topic:
        print("Error: Topic cannot be empty.")
        sys.exit(1)
    return topic


def get_user_idea_choice() -> int:
    while True:
        try:
            raw = input("\nEnter the idea number (1-10): ").strip()
            choice = int(raw)
            if 1 <= choice <= 10:
                return choice
            print("Please enter a number between 1 and 10.")
        except ValueError:
            print("Invalid input. Enter a number.")


def get_publish_confirmation() -> bool:
    while True:
        answer = input("\nPublish to Telegram? (y/n): ").strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Enter 'y' or 'n'.")


def main():
    print_divider()
    print("   Multi-Agent Content Generation System")
    print_divider()

    # Validate config
    try:
        validate_config()
    except ValueError as e:
        print(f"Config Error: {e}")
        sys.exit(1)

    # Step 1: Get topic
    topic = get_user_topic()
    print(f"\nTopic: {topic}")

    # Step 2: Generate ideas
    print_divider()
    print("[Agent 1] Idea Generator - Researching...")
    print("-" * 40)

    try:
        ideas = generate_ideas(topic)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

    print("\n✓ 10 ideas generated")
    print_divider()
    print("Generated Ideas:\n")
    print(ideas)

    # Step 3: User selects idea
    choice = get_user_idea_choice()
    selected_idea = parse_selected_idea(ideas, choice)
    print(f"\n✓ Idea selected: {selected_idea}")

    # Step 4: Write content
    print_divider()
    print("[Agent 2] Content Writer - Writing article...")
    print("-" * 40)

    try:
        content = write_content(topic, selected_idea)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

    print("\n✓ Content generated")
    print_divider()
    print("Generated Content:\n")
    print(content)

    # Step 5: Publish
    if not get_publish_confirmation():
        print("\nPublishing cancelled.")
        sys.exit(0)

    print_divider()
    print("[Agent 3] Telegram Publisher - Publishing...")
    print("-" * 40)

    try:
        result = publish_to_telegram(topic, content)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

    print(f"\nResult: {result}")

    # Summary
    print_divider()
    print("All steps completed!\n")
    print("✓ 10 ideas generated")
    print("✓ Idea selected")
    print("✓ Content generated")
    print("✓ Published to Telegram")
    print_divider()


if __name__ == "__main__":
    main()