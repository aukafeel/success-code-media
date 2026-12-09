EXPLAINERS = [{
 "id": "k1211", "when": "2026-12-11T08:30:00", "tag": "AI BASICS",
 "title": "How is an AI\nmodel trained?",
 "scenes": [
  {"type": "title", "sub": "Pre-training, fine-tuning and human feedback",
   "say": "How does a large language model like ChatGPT or Claude actually learn? It happens in three main stages."},
  {"type": "funnel", "heading": "Three stages of training",
   "items": ["Pre-training: huge amounts of text", "Fine-tuning: curated examples", "Feedback: people rank answers"],
   "say": "Each stage uses less data but more human care. First pre-training on huge amounts of text, then fine-tuning on curated examples, then feedback from people."},
  {"type": "pipeline", "heading": "Stage 1: pre-training",
   "inputs": ["Books", "Websites", "Code"], "core": "Predict the next word", "outputs": ["Base model"],
   "say": "In pre-training, the model reads books, websites and code, and learns to predict the next word. The result is called a base model."},
  {"type": "compare", "heading": "Stage 2: fine-tuning",
   "left": {"title": "Base model", "points": ["Knows a lot", "Just continues text", "Misses instructions"]},
   "right": {"title": "Assistant", "points": ["Follows instructions", "Answers clearly", "Useful at work"]},
   "say": "A base model knows a lot, but it just continues text. Fine-tuning on examples of instructions and good answers turns it into a helpful assistant."},
  {"type": "cycle", "heading": "Stage 3: learning from feedback", "center": "RLHF",
   "nodes": [["Answers", "model writes two"], ["Ranking", "people pick best"], ["Reward model", "learns preferences"], ["Update", "model improves"]],
   "say": "Then comes R.L.H.F., reinforcement learning from human feedback. The model writes answers, people rank them, a reward model learns their preferences, and the model improves."},
  {"type": "stats", "heading": "Feedback can beat size",
   "items": [["1.3B", "model with human feedback"], ["175B", "GPT-3 without it"], ["100x", "fewer parameters, yet preferred"]],
   "source": "OpenAI InstructGPT paper, 2022",
   "say": "In OpenAI's twenty twenty-two study, people preferred answers from a one point three billion parameter model trained with feedback over the one hundred and seventy five billion parameter G.P.T. three."},
  {"type": "hub", "heading": "Why it matters at work", "center": "Training",
   "nodes": [["Knowledge cutoff", ""], ["Helpful tone", ""], ["Safety limits", ""], ["Your own fine-tune", ""]],
   "say": "Training explains why a model has a knowledge cutoff, a helpful tone and safety limits, and why you can fine-tune one on your own examples."},
  {"type": "takeaway", "text": "Pre-training gives knowledge. Feedback gives manners.", "highlight": "Feedback gives manners",
   "say": "In short, pre-training gives knowledge, and feedback gives manners."},
 ],
 "body": """How does an AI model like ChatGPT or Claude actually learn? It happens in three main stages, and each one uses less data but more human care.

1. Pre-training
The model reads huge amounts of text, such as books, websites and code, and learns to predict the next word. The result is a base model: it knows a lot, but it simply continues text and does not reliably follow instructions.

2. Fine-tuning
The base model is trained on a smaller, carefully curated set of examples of instructions and good answers. This turns it into a helpful assistant.

3. Learning from human feedback (RLHF)
- The model writes two or more answers to a prompt
- People pick the better one
- A reward model learns those preferences
- The model is updated to score higher with reinforcement learning

It works. In OpenAI's 2022 InstructGPT study, people preferred answers from a 1.3 billion parameter model trained this way over the 175 billion parameter GPT-3, despite it having 100 times fewer parameters.

Why it matters at work:
- Training explains why models have a knowledge cutoff
- It shapes their helpful tone and their safety limits
- You can fine-tune a model on your own examples for a specific job

The simple version: pre-training gives knowledge, and feedback gives manners.""",
 "tags": "#AIExplained #LLM #RLHF #MachineLearning #GenerativeAI",
}]
