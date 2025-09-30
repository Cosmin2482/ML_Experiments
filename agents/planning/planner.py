class SimplePlanner:
    """
    Toy planner: extracts verbs and creates a 2-4 step plan.
    Replace with LLM-powered task decomposition.
    """
    def plan(self, prompt: str) -> str:
        steps = [
            "Clarify task, inputs, and desired outputs",
            "Retrieve relevant documents",
            "Compute or reason over needed facts",
            "Synthesize a concise answer with citations"
        ]
        return "Plan:\n- " + "\n- ".join(steps)
