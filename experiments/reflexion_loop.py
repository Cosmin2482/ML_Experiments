import argparse
from agents.agent import Agent
from agents.memory.memory import VectorMemory
from agents.planning.planner import SimplePlanner
from agents.tools.calculator import calculator

def score(answer: str) -> float:
    s = len(answer) * 0.01
    if "because" in answer.lower(): s += 0.5
    if "retriev" in answer.lower(): s += 0.5
    return s

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--question", required=True)
    args = p.parse_args()

    tools = {"calculator": calculator}
    memory = VectorMemory()
    planner = SimplePlanner()
    agent = Agent("Reflector", tools, memory, planner)

    best = ("", -1.0)
    for i in range(3):
        ans = agent.reason(args.question + f" (iteration {i+1})")
        r = score(ans)
        memory.write({"text": f"iteration {i+1} answer: {ans}", "ts": i, "type": "reflection"})
        if r > best[1]:
            best = (ans, r)

    print("Best answer:", best[0])
    print("Score:", best[1])

if __name__ == "__main__":
    main()
