EXPLAINERS = [{
 "id": "k1217", "when": "2026-12-17T08:30:00", "tag": "AI EXPLAINED",
 "title": "Multi-agent AI:\nteams of agents",
 "scenes": [
  {"type": "title", "sub": "Orchestrators and sub-agents, explained",
   "say": "When one A.I. agent is not enough, you build a team. Here is how multi-agent systems work."},
  {"type": "hub", "heading": "One lead, many helpers", "center": "Orchestrator",
   "nodes": [["Research", "sub-agent"], ["Data", "sub-agent"], ["Writing", "sub-agent"], ["Review", "sub-agent"]],
   "say": "In a multi-agent system, a lead agent called the orchestrator manages a team of specialist sub-agents, for example one for research, one for data, one for writing, and one for review."},
  {"type": "flow", "heading": "How a task moves",
   "nodes": [["Plan", "split the goal"], ["Delegate", "hand out tasks"], ["Work", "all at once"], ["Combine", "merge results"], ["Check", "anything missing?"]],
   "say": "The orchestrator splits the goal into smaller tasks and hands them out. The sub-agents work at the same time, then the orchestrator merges their results and checks if anything is missing."},
  {"type": "stats", "heading": "A real example: Claude Research",
   "items": [["90%", "better than one agent"], ["3-5", "sub-agents in parallel"], ["-90%", "research time"]],
   "source": "Anthropic engineering blog, internal tests",
   "say": "Anthropic uses this design for Claude's research feature. In its internal tests, the team beat a single agent by about ninety percent, and running three to five sub-agents in parallel cut research time by up to ninety percent."},
  {"type": "bars", "heading": "The catch: token use",
   "items": [["Chat", 1], ["Single agent", 4], ["Multi-agent", 15]], "unit": "x",
   "note": "Approximate, compared with a chat (Anthropic)",
   "say": "The catch is cost. Anthropic found that agents use about four times more tokens than a chat, and multi-agent systems about fifteen times more."},
  {"type": "funnel", "heading": "When is a team worth it?",
   "items": ["Valuable task", "Splits into separate parts", "Too much for one agent", "Use a team"],
   "say": "So use a team when the task is valuable, splits into separate parts, and is too big for one agent. Tightly linked work, like most coding, often suits one agent better."},
  {"type": "takeaway", "text": "One agent works alone. A team divides and conquers.", "highlight": "divides and conquers",
   "say": "In short, one agent works alone, while a team divides and conquers."},
 ],
 "body": """What happens when one AI agent is not enough? You build a team.

In a multi-agent system, a lead agent, called the orchestrator, manages a group of specialist sub-agents. One might research, another analyse data, another write and another review.

How a task moves:
1. Plan: the orchestrator splits the goal into smaller tasks
2. Delegate: it hands each task to a sub-agent
3. Work: the sub-agents run at the same time, each with its own focused context
4. Combine: the orchestrator merges the results
5. Check: it looks for gaps and sends out more work if needed

A real example is Claude's research feature. Anthropic reports that its multi-agent setup beat a single agent by about 90% on an internal research test, and that running 3 to 5 sub-agents in parallel cut research time by up to 90% for complex questions.

The catch is cost. Anthropic found agents use about 4 times more tokens than a normal chat, and multi-agent systems about 15 times more.

When a team of agents is worth it:
- The task is valuable enough to justify the cost
- It splits into independent parts
- There is more information than one agent can hold

Tightly linked work, such as most coding tasks, often suits a single agent better.

The simple version: one agent works alone, a team divides and conquers.""",
 "tags": "#AIExplained #MultiAgentSystems #AIAgents #AgenticAI #GenerativeAI",
}]
