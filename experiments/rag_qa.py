import argparse
from agents.memory.memory import VectorMemory
from agents.tools.retriever import LocalRetriever
from agents.agent import Agent
from agents.planning.planner import SimplePlanner
from agents.tools.calculator import calculator

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--question", required=True)
    args = p.parse_args()

    retriever = LocalRetriever("data/docs")
    def retriever_tool(payload: str):
        return retriever.search(payload or "agent tools", k=3)

    tools = {"retriever": retriever_tool, "calculator": calculator}
    memory = VectorMemory()
    planner = SimplePlanner()
    agent = Agent("RAG-Agent", tools, memory, planner)

    agent.run(f"Retrieve: {args.question}", max_steps=2)

if __name__ == "__main__":
    main()
