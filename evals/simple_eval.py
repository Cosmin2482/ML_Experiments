import subprocess, sys

def run_cmd(cmd):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True)

def main():
    print("Running smoke evals...")
    run_cmd([sys.executable, "experiments/rag_qa.py", "--question", "What is an agent and a tool?"])
    run_cmd([sys.executable, "experiments/reflexion_loop.py", "--question", "Why retrieval helps small models?"])
    print("Done. Review above traces for qualitative evaluation.")

if __name__ == "__main__":
    main()
