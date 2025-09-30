import argparse
from agents.agent import Agent
from agents.memory.memory import VectorMemory
from agents.planning.planner import SimplePlanner
from agents.tools.calculator import calculator
from agents.tools.retriever import LocalRetriever

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--task", required=True)
    args = p.parse_args()

    retriever = LocalRetriever("data/docs")
    def retriever_tool(payload: str):
        return retriever.search(payload or "agent", k=3)

    tools = {"retriever": retriever_tool, "calculator": calculator}

    planner = SimplePlanner()
    memory = VectorMemory()

    manager = Agent("Manager", tools, memory, planner)
    worker = Agent("Worker", tools, memory, planner)

    plan = manager.reason("plan: " + args.task)
    print("=== PLAN ===")
    print(plan)
    print("============")

    worker.run(args.task, max_steps=3)

if __name__ == "__main__":
    main()
