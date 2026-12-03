EXPLAINERS = [{
 "id": "k1205", "when": "2026-12-05T08:30:00", "tag": "AI BASICS",
 "title": "Types of AI models\nexplained simply",
 "scenes": [
  {"type": "title", "sub": "Which kind of model fits which job",
   "say": "There is not just one kind of A.I. model. Here are the main types, and how to pick the right one."},
  {"type": "hub", "heading": "The main model families", "center": "AI models",
   "nodes": [["Language", "text and code"], ["Image", "pictures"], ["Video", "moving scenes"], ["Speech", "listen and talk"], ["Robot (VLA)", "see and act"]],
   "say": "Language models handle text and code. Image and video models create visuals. Speech models listen and talk. And robot models turn what they see into action."},
  {"type": "cycle", "heading": "Products chain them together", "center": "Voice assistant",
   "nodes": [["You speak", ""], ["Speech to text", "speech model"], ["Reply", "language model"], ["Text to speech", "voice model"]],
   "say": "Products often chain them. In a voice assistant, your speech becomes text, a language model writes the reply, and a voice model speaks it back."},
  {"type": "pipeline", "heading": "Vision-language-action models",
   "inputs": ["Camera view", "Instruction"], "core": "VLA model", "outputs": ["Robot movements"],
   "say": "Robots use vision language action models. They take a camera view and an instruction, and output movements."},
  {"type": "compare", "heading": "Open vs closed models",
   "left": {"title": "Open weights", "points": ["Download the model", "Run on your own servers", "Fine-tune on your data"]},
   "right": {"title": "Closed", "points": ["Use via app or API", "Provider runs it", "Less setup for you"]},
   "say": "Open weight models can be downloaded, run on your own servers and fine-tuned. Closed models are used through an app or A.P.I., and the provider runs them."},
  {"type": "stats", "heading": "Small vs frontier",
   "items": [["Small", "fast, cheap, on device"], ["Mid-size", "most everyday work"], ["Frontier", "hardest reasoning"]],
   "say": "Small models are fast and cheap, even on a phone. Mid-size models cover most everyday work. Frontier models handle the hardest reasoning."},
  {"type": "funnel", "heading": "How to choose",
   "items": ["Start with the task", "Check your data type", "Open or closed?", "Smallest that works", "Test it"],
   "say": "To choose, start with the task and your type of data, decide open or closed, pick the smallest model that works, and test it."},
  {"type": "takeaway", "text": "Fit the model to the job, not the hype.", "highlight": "job",
   "say": "Pick the model that fits the job, not the hype."},
 ],
 "body": """There is no single "AI model". There are several families, and picking the right one saves money and gets better results.

The main types:
- Language models: text, documents and code
- Image and video models: create and edit visuals
- Speech models: turn speech into text, and text into a natural voice
- Robot models (vision-language-action, or VLA): take a camera view and an instruction, and output movements

Real products often chain them. A voice assistant uses a speech model to transcribe you, a language model to write the reply, and a voice model to speak it back.

Open vs closed:
- Open-weight models can be downloaded, run on your own servers and fine-tuned on your data
- Closed models are used through an app or API, and the provider runs them for you

Small vs frontier:
- Small models are fast and cheap, and some run on a laptop or phone
- Mid-size models cover most everyday business work
- Frontier models are the largest, for the hardest reasoning tasks

How to choose:
1. Start with the task
2. Check what kind of data it involves
3. Decide open or closed, based on cost, control and where your data must stay
4. Pick the smallest model that does the job well
5. Test it on your own examples

The simple rule: pick the model that fits the job, not the hype.""",
 "tags": "#AIExplained #AIModels #GenerativeAI #OpenSource #LLM",
}]
