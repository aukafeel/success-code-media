EXPLAINERS = [{
 "id": "k1206", "when": "2026-12-06T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI connects\nto your apps",
 "scenes": [
  {"type": "title", "sub": "Connectors and MCP, explained simply",
   "say": "How does A.I. actually connect to your calendar, your email, or your C.R.M.? The answer is connectors, and an open standard called M.C.P."},
  {"type": "compare", "heading": "Before vs with MCP",
   "left": {"title": "One-off integrations", "points": ["Custom code for every app", "Breaks when tools change", "Hard to reuse"]},
   "right": {"title": "With MCP", "points": ["One standard plug", "Build once, use anywhere", "Works across AI apps"]},
   "say": "Before, every A.I. app needed custom code for every tool it used. M.C.P., the Model Context Protocol, is one open standard, like a U.S.B. C port for A.I."},
  {"type": "stack", "heading": "The three parts of MCP",
   "layers": [["Your apps", "calendar, CRM, files"], ["MCP server", "one per app"], ["MCP client", "keeps the connection"], ["AI app (host)", "the assistant you use"]],
   "say": "At the bottom are your apps. Each one gets an M.C.P. server. A client keeps the connection open, and the host is the A.I. app you actually talk to."},
  {"type": "stats", "heading": "What a server can offer",
   "items": [["Tools", "actions it can take"], ["Resources", "data it can read"], ["Prompts", "ready-made templates"]],
   "say": "A server can offer three things: tools, which are actions, resources, which are data to read, and prompts, which are ready-made templates."},
  {"type": "flow", "heading": "What happens when you ask",
   "nodes": [["You ask", "in plain English"], ["AI picks a tool", ""], ["Server acts", "inside your app"], ["AI answers", "with real data"]],
   "say": "So when you ask a question, the A.I. picks the right tool, the server does the work inside your app, and the A.I. answers with real data."},
  {"type": "timeline", "heading": "How MCP spread",
   "items": [["Nov 2024", "Anthropic open-sources MCP"], ["2025", "OpenAI and Google adopt it"], ["Dec 2025", "Moves to Linux Foundation"], ["Today", "Claude, ChatGPT, VS Code"]],
   "say": "Anthropic open sourced M.C.P. in late 2024. OpenAI and Google adopted it in 2025, and that December it moved to the Linux Foundation."},
  {"type": "list", "heading": "Connect safely",
   "items": ["Use trusted servers only", "Give the least access needed", "A person approves risky actions"],
   "say": "To stay safe, use only trusted servers, give each one the least access it needs, and keep a person approving risky actions."},
  {"type": "takeaway", "text": "MCP lets AI plug into your work.", "highlight": "plug into your work",
   "say": "In short, M.C.P. lets A.I. plug into the tools you already use."},
 ],
 "body": """How does AI actually connect to your calendar, your email or your CRM? Through connectors, and an open standard called MCP.

Before MCP, every AI app needed custom code for every tool it used. Those one-off integrations were slow to build and broke when tools changed.

MCP, the Model Context Protocol, is one open standard for connecting AI apps to outside systems. Its own documentation compares it to a USB-C port for AI.

It has three parts:
- MCP servers: one for each app or data source, such as a calendar, CRM or file store
- MCP clients: keep the connection to each server open
- The host: the AI app you actually talk to

A server can offer tools (actions it can take), resources (data it can read) and prompts (ready-made templates). When you ask a question, the AI picks the right tool, the server does the work inside your app, and the AI answers with real data.

Anthropic open-sourced MCP in November 2024. OpenAI and Google adopted it in 2025, and in December 2025 it moved to the Linux Foundation's Agentic AI Foundation. Today it is supported by Claude, ChatGPT, VS Code, Cursor and many more.

Three rules to connect safely:
1. Use trusted servers only
2. Give each one the least access it needs
3. Keep a person approving risky actions

The simple version: MCP lets AI plug into your work.""",
 "tags": "#AIExplained #MCP #AIAgents #AITools #Integration",
}]
