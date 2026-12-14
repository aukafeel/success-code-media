EXPLAINERS = [{
 "id": "k1216", "when": "2026-12-16T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI agents use\ntools & computers",
 "scenes": [
  {"type": "title", "sub": "From answering questions to getting work done",
   "say": "How does an A.I. agent actually get things done? It uses tools, and sometimes a whole computer."},
  {"type": "compare", "heading": "Chatbot vs agent",
   "left": {"title": "Chatbot", "points": ["Writes text", "Uses what it learned", "You do the next step"]},
   "right": {"title": "Agent", "points": ["Takes actions", "Calls tools", "Checks results, keeps going"]},
   "say": "A chatbot writes text from what it learned. An agent takes actions: it calls tools, checks the results, and keeps going until the job is done."},
  {"type": "list", "heading": "Tools an agent can be given",
   "items": ["Search the web", "Query a database", "Run code", "Send an email", "Update a CRM record"],
   "say": "Tools are skills a developer gives the agent, like searching the web, querying a database, running code, sending an email, or updating a C.R.M. record."},
  {"type": "cycle", "heading": "The agent loop", "center": "Goal",
   "nodes": [["Decide", "which tool to use"], ["Call", "your software runs it"], ["Read", "the result"], ["Repeat", "until done"]],
   "say": "It works in a loop. The agent decides which tool to use, your software runs it, the agent reads the result, and it repeats until the goal is met."},
  {"type": "timeline", "heading": "Example: book a meeting",
   "items": [["Step 1", "Check calendars"], ["Step 2", "Find a free slot"], ["Step 3", "Draft the invite"], ["Step 4", "Ask you to approve"], ["Step 5", "Send it"]],
   "note": "illustrative example",
   "say": "Ask it to book a meeting, and it checks calendars, finds a free slot, drafts the invite, asks for your approval, then sends it."},
  {"type": "stats", "heading": "Computer use",
   "items": [["See", "takes screenshots"], ["Click", "moves the mouse"], ["Type", "uses the keyboard"]],
   "source": "Source: Anthropic computer use docs",
   "say": "Computer use goes further. The agent looks at screenshots, moves the mouse, and types, so it can work in apps that were never built for A.I."},
  {"type": "stack", "heading": "Keeping agents safe",
   "layers": [["Sandbox", "a separate virtual machine"], ["Least access", "no passwords or sensitive data"], ["Allowlist", "trusted websites only"], ["Human approval", "for anything important"]],
   "source": "Source: Anthropic computer use docs",
   "say": "Because agents act, safety matters. Run them in a sandbox, limit their access, allow only trusted websites, and keep a human approval for anything important."},
  {"type": "takeaway", "text": "Chatbots talk. Agents act, and tools are their hands.", "highlight": "tools are their hands",
   "say": "In short: chatbots talk, agents act, and tools are their hands."},
 ],
 "body": """How does an AI agent actually get things done? It uses tools, and sometimes a whole computer.

A chatbot writes text from what it learned. An agent takes actions: it calls tools, checks the results and keeps going until the job is done.

Tools are skills a developer gives the agent, for example:
- Search the web
- Query a database
- Run code
- Send an email
- Update a CRM record

The agent loop:
1. The agent decides which tool to use
2. Your software runs it (the model never touches your systems directly)
3. The agent reads the result
4. It repeats until the goal is met

Example: asked to book a meeting, an agent checks calendars, finds a free slot, drafts the invite, asks you to approve, then sends it.

Computer use goes one step further. The agent looks at screenshots, moves the mouse and types on the keyboard, so it can work in apps that were never built for AI.

Because agents act, safety matters. Anthropic's own guidance for computer use includes:
- Run the agent in a separate virtual machine or container
- Keep passwords and sensitive data out of reach
- Limit internet access to trusted websites
- Ask a human to confirm anything with real-world consequences

The simple version: chatbots talk, agents act, and tools are their hands.""",
 "tags": "#AIExplained #AIAgents #ComputerUse #ToolCalling #AgenticAI",
}]
