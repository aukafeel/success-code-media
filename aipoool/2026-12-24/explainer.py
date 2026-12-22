EXPLAINERS = [{
 "id": "k1224", "when": "2026-12-24T08:30:00", "tag": "AI BASICS",
 "title": "AI safety basics:\nguardrails & tests",
 "scenes": [
  {"type": "title", "sub": "Guardrails, evaluations and human approval",
   "say": "How do companies keep A.I. safe, useful and under control? It comes down to three things: guardrails, evaluations, and human approval."},
  {"type": "flow", "heading": "Guardrails around every request",
   "nodes": [["Input check", "block risky prompts"], ["Model", "writes the answer"], ["Tool limits", "approved actions only"], ["Output check", "catch leaks and errors"], ["Log", "record everything"]],
   "say": "Guardrails wrap around the model. Prompts are checked going in, the model answers using only approved tools, the answer is checked going out, and everything is logged."},
  {"type": "stack", "heading": "Four layers of protection",
   "layers": [["Infrastructure", "access and encryption"], ["Data", "clean, no private details"], ["Model", "tested and monitored"], ["Application", "filters and rules"]],
   "source": "IBM, What are AI guardrails",
   "say": "Good guardrails work in layers: secure infrastructure with access controls, clean data without private details, a tested model, and filters inside the application itself."},
  {"type": "list", "heading": "What evaluations test",
   "items": ["Accuracy on real tasks", "Made-up facts", "Harmful or biased answers", "Tricks and jailbreaks", "Leaks of private data"],
   "say": "Evaluations are tests before and after launch. Teams check accuracy on real tasks, made up facts, harmful or biased answers, tricks called jailbreaks, and leaks of private data."},
  {"type": "compare", "heading": "Who decides?",
   "left": {"title": "AI can act alone", "points": ["Drafting text", "Searching files", "Summarising notes"]},
   "right": {"title": "Ask a human first", "points": ["Payments", "Deleting data", "Messages to customers"]},
   "say": "Then decide what A.I. may do alone. Drafting, searching and summarising are low risk. Payments, deleting data and messages to customers should wait for a human."},
  {"type": "pipeline", "heading": "Human approval in action",
   "inputs": ["Agent's plan", "Risky step"], "core": "Human review", "outputs": ["Approve", "Edit or stop"],
   "say": "In practice, the agent prepares its plan, pauses at the risky step, and a person reviews it, then approves, edits, or stops it."},
  {"type": "stats", "heading": "NIST AI risk framework",
   "items": [["Govern", "set rules and owners"], ["Map", "know the risks"], ["Measure", "test and monitor"], ["Manage", "act on findings"]],
   "source": "NIST AI Risk Management Framework 1.0 (2023)",
   "say": "The U.S. NIST framework sums it up in four steps: govern, map, measure, and manage."},
  {"type": "takeaway", "text": "Safe AI is designed, not hoped for.", "highlight": "designed",
   "say": "Safe A.I. is not luck. It is designed in, tested, and supervised."},
 ],
 "body": """How do companies keep AI safe, useful and under control? It comes down to three things: guardrails, evaluations and human approval.

1. Guardrails
Guardrails wrap around the model rather than living inside it. Prompts are checked on the way in, the model can only use approved tools, answers are checked on the way out, and everything is logged.

They work best in layers:
- Infrastructure: access controls and encryption
- Data: cleaned, with private details removed
- Model: tested and monitored
- Application: filters and business rules

2. Evaluations
Evaluations are tests that run before launch and keep running after it. Teams check accuracy on real tasks, made-up facts, harmful or biased answers, jailbreak tricks and leaks of private data.

3. Human approval
Decide what AI may do on its own. Drafting, searching and summarising are low risk. Payments, deleting data and messages to customers should pause for a person to approve, edit or stop.

For a full programme, the US NIST AI Risk Management Framework uses four functions: Govern (rules and owners), Map (know the risks), Measure (test and monitor) and Manage (act on what you find).

The simple version: safe AI is designed, not hoped for.""",
 "tags": "#AIExplained #AISafety #ResponsibleAI #AIGovernance #AIAgents",
}]
