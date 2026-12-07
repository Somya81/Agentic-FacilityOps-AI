
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = BASE_DIR / "Cost-Optimization-Agent" / "src"

MODULES = [
    "cost_analysis.py",
    "savings_estimator.py",
    "optimization_engine.py"
]


def run_cost_agent():

    print("\n===================================")
    print("   COST OPTIMIZATION AI AGENT")
    print("===================================")

    for module in MODULES:

        module_path = SRC_DIR / module

        print(f"\nRunning: {module}")

        result = subprocess.run(
            [sys.executable, str(module_path)],
            cwd=BASE_DIR
        )

        if result.returncode != 0:
            print(f"\nError while executing {module}")
            return

    print("\n===================================")
    print("COST OPTIMIZATION COMPLETED")
    print("All reports generated successfully.")
    print("===================================")


if __name__ == "__main__":
    run_cost_agent()
