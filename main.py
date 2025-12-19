from agent.safety import safety_check
from agent.agent import run_agent


def main():
    print("=== Clinical Workflow Automation Agent ===")

   
    text = input("Enter clinical request: ")

   
    safe, msg = safety_check(text)
    if not safe:
        print({"status": "rejected", "reason": msg})
        return

   
    dry_run = True   
    
    result = run_agent(text, dry_run=dry_run)

    print("\n=== Agent Output ===")
    print(result)


if __name__ == "__main__":
    main()
