# 🧪 Agentic AI — Experimental Machine Learning Workbench

A hands-on playground for **agentic AI** research: lightweight agents with tools, planning, memory, and evaluation loops — no heavy frameworks required.
Everything is implemented in plain Python with a small set of dependencies, so you can read the code and tweak the ideas.

## What’s inside
- **Minimal Agent Runtime** (`agents/`)
  - `Agent`: tool-using loop with ReAct-style reasoning (tree-of-thought friendly prompts)
  - `Planner`: task decomposition + simple multi-step plans
  - `Memory`: episodic + vector memory (TF‑IDF) with recency & salience scoring
  - `Tools`: calculator, file search, retrieval QA over local docs
- **Experiments** (`experiments/`)
  - `rag_qa.py`: tiny RAG pipeline over `/data/docs`
  - `multi_agent_collab.py`: planner → worker pattern with tool calls
  - `reflexion_loop.py`: self-reflection loop to improve answers over iterations
- **Evals** (`evals/`)
  - `simple_eval.py`: harness for accuracy & reasoning-token metrics
- **Data** (`data/docs/`) small corpus for retrieval experiments

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python experiments/rag_qa.py --question "What is an agent and a tool?"
python experiments/multi_agent_collab.py --task "Summarize docs and compute 3*7+4"
python experiments/reflexion_loop.py --question "Why retrieval helps small models?"
python evals/simple_eval.py
```

## Requirements
- Python 3.10+
- See `requirements.txt` (numpy, scikit-learn, rich, networkx)

## Design notes
- **Planning-first**: tasks become plans; plans become tool calls
- **Memory**: vector recall (TF‑IDF) × recency weighting
- **Agent loop**: textual chain-of-thought _hints_ kept internal; traces printed in rich tree
- **Safety**: tools are local-only; no shell/web calls by default

## Roadmap ideas
- Add JSON-mode tool I/O schema validation (pydantic)
- Swap TF‑IDF with mini-embeddings
- Multi-agent debate & adjudicator
- Add RL-style reward modeling for reflexion scoring

© 2025 Cosmin Gavrilă
