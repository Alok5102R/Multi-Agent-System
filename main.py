"""
CLI entrypoint — run the Agent interactively.

Usage:
    python main.py

"""

from datetime import datetime
import sys

from agents.project_feature_planner_agent import generate_feature_plan, BANNER


def main():
    print(BANNER)
    print("Enter your project details below. Be as detailed as you like.")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("💬  Your project description: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! Go build something great. 🚀")
            sys.exit(0)

        if not user_input:
            print("  (Please enter project description)\n")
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
            result = generate_feature_plan(user_input, mode="d") # mode="d" kept intentionally, since it's for tech projects
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            
            output_file1 = f"temp/technical_overview_{timestamp}.md"
            output_file2 = f"temp/architecture_plan_{timestamp}.md"
            output_file3 = f"temp/macro_feature_plan_{timestamp}.md"
            output_file4 = f"temp/micro_feature_plan_{timestamp}.md"
            
            with open(output_file1, "w", encoding="utf-8") as f:
                f.write(result["agent_output"]["technical_overview"])
            with open(output_file2, "w", encoding="utf-8") as f:
                f.write(result["agent_output"]["project_architecture"])
            with open(output_file3, "w", encoding="utf-8") as f:
                f.write(result["agent_output"]["macro_feature_plan"])
            with open(output_file4, "w", encoding="utf-8") as f:
                f.write(result["agent_output"]["micro_feature_plan"])
            print(f"\n✅  Report saved to {output_file1, output_file2}")
            
        except EnvironmentError as e:
            print(f"\n❌  Environment Error: {e}\n")
            sys.exit(1)
        except Exception as e:
            print(f"\n❌  Error: {e}\n")

        print("\n" + "─" * 60 + "\n")

if __name__ == "__main__":
    main()