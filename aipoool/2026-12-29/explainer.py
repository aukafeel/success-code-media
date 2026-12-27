EXPLAINERS = [{
 "id": "k1229", "when": "2026-12-29T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI coding\nassistants work",
 "scenes": [
  {"type": "title", "sub": "From autocomplete to coding agents",
   "say": "A.I. coding assistants have gone from suggesting one line of code to doing whole tasks. Here is how they actually work."},
  {"type": "pipeline", "heading": "What goes in, what comes out",
   "inputs": ["Your request", "Your codebase"], "core": "Coding agent", "outputs": ["Code changes", "Test results"],
   "say": "You describe what you want in plain English. The assistant reads your request and your codebase, then gives back code changes and the results of its own tests."},
  {"type": "cycle", "heading": "The agentic loop", "center": "Until done",
   "nodes": [["Gather", "read and search"], ["Take action", "edit and run"], ["Verify", "test the result"]],
   "say": "Modern coding agents work in a loop. They gather context, take an action, then verify the result, and repeat until the task is done."},
  {"type": "hub", "heading": "Tools let the model act", "center": "Coding agent",
   "nodes": [["Files", "read and edit"], ["Search", "find code"], ["Terminal", "run commands"], ["Web", "look up docs"], ["Code checks", "spot errors"]],
   "say": "Tools make this possible: reading and editing files, searching the code, running terminal commands, looking things up online, and checking for errors."},
  {"type": "flow", "heading": "Example: fix the failing tests",
   "nodes": [["Run tests", ""], ["Read errors", ""], ["Find files", ""], ["Edit code", ""], ["Test again", ""]],
   "say": "Ask it to fix failing tests, and it runs the tests, reads the errors, finds the right files, edits the code, and runs the tests again."},
  {"type": "compare", "heading": "Autocomplete vs coding agent",
   "left": {"title": "Autocomplete", "points": ["Sees the current file", "Suggests the next lines", "You do every step"]},
   "right": {"title": "Coding agent", "points": ["Sees the whole project", "Edits many files", "Runs and checks its work"]},
   "say": "Unlike simple autocomplete, which only sees the file you are in, an agent sees the whole project and can change many files at once."},
  {"type": "list", "heading": "Four habits for safe use",
   "items": ["Use checkpoints to undo changes", "Set permissions for risky actions", "Keep a project rules file", "Always review the code"],
   "say": "To stay safe, use checkpoints to undo changes, set permissions for what it can do without asking, keep a rules file for your project, and always review the code."},
  {"type": "takeaway", "text": "The model thinks. The tools let it act.", "highlight": "the tools let it act",
   "say": "In short, the model thinks, and the tools let it act."},
 ],
 "body": """AI coding assistants have moved from suggesting the next line of code to completing whole tasks. Here is how they work.

You describe what you want in plain English. The assistant reads your request and your codebase, then returns code changes along with the results of its own tests.

Modern coding agents work in a loop:
1. Gather context: read and search the relevant files
2. Take action: edit code and run commands
3. Verify: run tests and check the result
Then repeat until the task is done.

Tools are what make this possible. Without them, a model can only reply with text. With them, it can read and edit files, search a codebase, run terminal commands, look up documentation on the web and check for errors after each edit.

A simple example: ask it to fix failing tests. It runs the tests, reads the errors, finds the right files, edits the code and runs the tests again to confirm the fix.

That is the big difference from autocomplete. An inline suggestion tool sees the file you are working in. A coding agent can see the whole project and make coordinated changes across many files.

Four habits for safe use:
- Use checkpoints or version control so changes can be undone
- Set permissions for what the agent may do without asking
- Keep a project rules file with your conventions
- Always review the code before it ships

The simple version: the model does the thinking, and the tools let it act.""",
 "tags": "#AIExplained #AICoding #AIAgents #SoftwareDevelopment #DeveloperTools",
}]
