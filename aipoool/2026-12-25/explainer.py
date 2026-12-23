EXPLAINERS = [{
 "id": "k1225", "when": "2026-12-25T08:30:00", "tag": "AI BASICS",
 "title": "Prompt engineering:\n5 techniques",
 "scenes": [
  {"type": "title", "sub": "How to get better answers from AI",
   "say": "Why do two people get very different answers from the same A.I.? Usually, it is the prompt. Here are five techniques that really work."},
  {"type": "compare", "heading": "1. Be clear and specific",
   "left": {"title": "Vague", "points": ["\"Write an email\"", "No audience", "No goal"]},
   "right": {"title": "Clear", "points": ["Who it is for", "What you need", "Why it matters"]},
   "source": "Anthropic prompting guide",
   "say": "First, be clear and specific. Treat the A.I. like a brilliant new colleague with no context. Say who it is for, what you need, and why it matters."},
  {"type": "hub", "heading": "2. Give it a role", "center": "You are a...",
   "nodes": [["Editor", ""], ["Analyst", ""], ["Recruiter", ""], ["Tutor", ""]],
   "say": "Second, give it a role, such as an editor, an analyst, a recruiter or a tutor. Even one sentence focuses its tone and expertise."},
  {"type": "pipeline", "heading": "3. Show a few examples",
   "inputs": ["Your request", "3 to 5 examples"], "core": "AI model", "outputs": ["Your style", "Your format"],
   "source": "Anthropic prompting guide",
   "say": "Third, show examples. Add your request and three to five good samples, and the model picks up your style and your format."},
  {"type": "stack", "heading": "4. Add structure",
   "layers": [["Instructions", "what to do"], ["Context", "background"], ["Input", "the material"], ["Output format", "how to answer"]],
   "say": "Fourth, add structure. Separate the instructions, the background, the material to work on, and the format you want back, so nothing gets mixed up."},
  {"type": "cycle", "heading": "5. Work in steps", "center": "Better result",
   "nodes": [["Draft", "first version"], ["Review", "check criteria"], ["Refine", "improve it"]],
   "say": "Fifth, break big jobs into steps. Ask for a draft, have it review the draft against your criteria, then refine it, and repeat."},
  {"type": "list", "heading": "The five techniques",
   "items": ["Be clear and specific", "Give it a role", "Show a few examples", "Add structure", "Work in steps"],
   "say": "To recap: be clear, give it a role, show examples, add structure, and work in steps."},
  {"type": "takeaway", "text": "Better prompts, better answers.", "highlight": "better answers",
   "say": "Remember, A.I. is only as good as the instructions you give it."},
 ],
 "body": """Why do two people get very different answers from the same AI tool? Most of the time, the difference is the prompt.

Prompt engineering simply means writing instructions that an AI model can follow well. Five techniques make the biggest difference:

1. Be clear and specific
Treat the AI like a brilliant new colleague who has no context. Say who the output is for, what you need and why it matters.

2. Give it a role
One sentence such as "You are an experienced editor" focuses the tone and expertise of the answer.

3. Show a few examples
Anthropic's prompting guide suggests three to five well-chosen examples. The model picks up your style and format faster than from any description.

4. Add structure
Separate the instructions, the background, the material to work on and the format you want back. Clear sections or tags stop the parts from getting mixed up.

5. Work in steps
For bigger jobs, ask for a draft, have the AI review it against your criteria, then refine it. Checking each step is easier than fixing one giant answer.

These habits work across most AI assistants, and they cost nothing.

The simple version: better prompts, better answers.""",
 "tags": "#AIExplained #PromptEngineering #GenerativeAI #AITools #Productivity",
}]
