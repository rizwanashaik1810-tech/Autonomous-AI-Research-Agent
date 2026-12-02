from agent import run_agent
from report_generator import generate_report


def main():
    print("Welcome to Autonomous AI Research Agent!")

    goal = input("\nEnter your research goal: ").strip()

    if not goal:
        print("Please enter a valid research goal.")
        return

    report = run_agent(goal)

    # Generate final research reports
    report_files = generate_report(report)

    print("\n========== REPORT GENERATED ==========")
    print("Markdown:", report_files["markdown_report"])
    print("JSON:", report_files["json_report"])
    
    print("\n========== RESEARCH RESULTS ==========")

    for number, item in enumerate(report["results"], start=1):
        print(f"\nResult {number}")
        print("Step:", item["step"])
        print("Output:", item["result"])


if __name__ == "__main__":
    main()