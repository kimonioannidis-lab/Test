import asyncio
import sys
from researcher.agent import ConsultantResearcher
from researcher.models import ResearchTask

async def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<research_objective>\"")
        return

    objective = sys.argv[1]
    task = ResearchTask(objective=objective)
    
    agent = ConsultantResearcher()
    report = await agent.run_task(task)
    
    print("\n--- SYNTHESIS REPORT ---")
    print(f"Objective: {report.objective}")
    print("\nKey Findings:")
    for finding in report.key_findings:
        print(f"- {finding}")
    
    print("\nValidated Hypotheses:")
    for h in report.validated_hypotheses:
        print(f"- {h.statement}")

    print("\nRecommendations:")
    for rec in report.recommendations:
        print(f"- {rec}")

    print("\nNext Steps:")
    for step in report.next_steps:
        print(f"- {step}")

if __name__ == "__main__":
    asyncio.run(main())
