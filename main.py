"""
CLI entrypoint — run the Project Idea Analyst Agent interactively.

Usage:
    python main.py

"""

import sys

from agents.idea_analyzer_agent import analyse_idea, BANNER


def main():
    print(BANNER)
    print("Describe your project idea below. Be as detailed or vague as you like.")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("💬  Your idea: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! Go build something great. 🚀")
            sys.exit(0)

        if not user_input:
            print("  (Please enter an idea)\n")
            continue
        
        mode = input("Agent mode (d -> dev, g -> general): ").strip()
        if mode.lower() == "d":
            mode = "dev"
        elif mode.lower() == "g":
            mode = "general"
        elif mode.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! Go build something great. 🚀")
            sys.exit(0)

        if not mode:
            print("  (Please choose a mode)\n")
            continue

        try:
            result = analyse_idea(user_input, mode)
            output_file = "temp/idea_analysis_report.md"
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(result["feedback_report"])
            print(f"\n✅  Report saved to {output_file}")
            
        except EnvironmentError as e:
            print(f"\n❌  Environment Error: {e}\n")
            sys.exit(1)
        except Exception as e:
            print(f"\n❌  Error: {e}\n")

        print("\n" + "─" * 60 + "\n")

if __name__ == "__main__":
    main()