"""
CLI entrypoint — run the Code Writer Agent.

Usage:
    python main.py

Expects three files in temp/:
    temp/readme.md
    temp/architecture.md
    temp/detailed_feature_plan.md

Outputs two files to temp/:
    temp/output_code.md
    temp/output_tests.md
"""

import sys
import os
from agents.code_writer_agent import write_code, BANNER


README_PATH        = "temp/test_temp/readme.md"
ARCHITECTURE_PATH  = "temp/test_temp/architecture_plan.md"
FEATURE_PLAN_PATH  = "temp/test_temp/detailed_feature_plan.md"
OUTPUT_CODE_PATH   = "temp/test_temp/output_code.md"
OUTPUT_TESTS_PATH  = "temp/test_temp/output_tests.md"


def load_file(path: str) -> str:
    if not os.path.exists(path):
        print(f"\n❌  File not found: {path}")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    print(BANNER)
    print("Loading input documents...\n")

    readme         = load_file(README_PATH)
    architecture   = load_file(ARCHITECTURE_PATH)
    feature_plan   = load_file(FEATURE_PLAN_PATH)

    print(f"  ✅  README loaded          ({len(readme)} chars)")
    print(f"  ✅  Architecture loaded    ({len(architecture)} chars)")
    print(f"  ✅  Feature plan loaded    ({len(feature_plan)} chars)")
    print()

    try:
        result = write_code(
            readme=readme,
            architecture=architecture,
            micro_task_breakdown=feature_plan,
        )

        final_code  = result["agent_output"]["current_code"]
        final_tests = result["agent_output"]["unit_tests"]

        # Summary
        print("\n" + "─" * 60)
        print(f"  Review rounds completed : {result['agent_process']['review_round']}")
        print(f"  Test rounds completed   : {result['agent_process']['test_round']}")
        print(f"  Final review status     : {result['agent_process']['review_status']}")
        print(f"  Final test status       : {result['agent_process']['test_status']}")
        print("─" * 60)

        os.makedirs("temp", exist_ok=True)

        with open(OUTPUT_CODE_PATH, "w", encoding="utf-8") as f:
            f.write(final_code or "")

        with open(OUTPUT_TESTS_PATH, "w", encoding="utf-8") as f:
            f.write(final_tests or "")

        print(f"\n✅  Code saved to  : {OUTPUT_CODE_PATH}")
        print(f"✅  Tests saved to : {OUTPUT_TESTS_PATH}\n")

    except EnvironmentError as e:
        print(f"\n❌  Environment Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌  Error: {e}\n")
        raise


if __name__ == "__main__":
    main()