from typing import Dict, Callable, Any, Optional
from rich.console import Console
from rich.panel import Panel
from rich.tree import Tree
from dataclasses import dataclass, field
import time

console = Console()

@dataclass
class Message:
    role: str
    content: str

@dataclass
class Trace:
    tree: Tree = field(default_factory=lambda: Tree("[bold]Agent Trace[/]"))

class Agent:
    """
    Minimal agent loop with tool usage.
    You can plug any text generator (LLM or heuristic) into `reason()`.
    """
    def __init__(self, name: str, tools: Dict[str, Callable[..., Any]], memory=None, planner=None):
        self.name = name
        self.tools = tools
        self.memory = memory
        self.planner = planner

    def reason(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Placeholder "reasoning" — rule-based & keyword-y for demo purposes.
        Swap with your LLM call. Keep signature the same.
        """
        low = prompt.lower()
        if "plan:" in low and self.planner:
            return self.planner.plan(prompt)
        if "calculate" in low or any(ch.isdigit() for ch in prompt):
            return "TOOL:calculator {" + prompt + "}"
        if "search" in low or "retrieve" in low:
            return "TOOL:retriever {query: docs about agents and tools}"
        mem = ""
        if self.memory:
            mems = self.memory.recall(prompt, k=3)
            mem = "\n".join([m["text"] for m in mems])
        return f"Based on memory:\n{mem}\nAnswer: {prompt}"

    def step(self, user_msg: str, trace: Trace):
        node = trace.tree.add(f"[cyan]{self.name}[/]: received: {user_msg}")
        if self.memory:
            self.memory.write({"text": user_msg, "ts": time.time(), "type": "user"})
        thought = self.reason(user_msg)
        node.add(Panel(thought, title="Thought", border_style="magenta"))
        if thought.startswith("TOOL:"):
            name, payload = thought.split(" ", 1)
            name = name.replace("TOOL:", "").strip()
            payload = payload.strip("{} ")
            tool = self.tools.get(name)
            if not tool:
                node.add(f"[red]Unknown tool {name}[/]")
                return
            result = tool(payload)
            node.add(Panel(str(result), title=f"Tool[{name}] Result", border_style="green"))
            if self.memory:
                self.memory.write({"text": str(result), "ts": time.time(), "type": "tool"})
            reply = f"Tool {name} says: {result}"
        else:
            reply = thought
        node.add(Panel(reply, title="Reply", border_style="yellow"))
        return reply

    def run(self, task: str, max_steps: int = 3):
        trace = Trace()
        reply = None
        for _ in range(max_steps):
            reply = self.step(task if reply is None else f"Follow-up: {task}", trace)
        console.print(trace.tree)
        return reply
