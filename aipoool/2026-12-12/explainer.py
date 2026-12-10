EXPLAINERS = [{
 "id": "k1212", "when": "2026-12-12T08:30:00", "tag": "AI EXPLAINED",
 "title": "Prompting, RAG or\nfine-tuning?",
 "scenes": [
  {"type": "title", "sub": "Three ways to get better AI answers",
   "say": "Prompting, RAG, or fine-tuning? These are the three main ways to get better answers from A.I., and picking the right one saves time and money."},
  {"type": "stack", "heading": "Three levers you can pull",
   "layers": [["Prompting", "change the instructions"], ["RAG", "add your information"], ["Fine-tuning", "retrain the model"]],
   "say": "Think of them as three levers. Prompting changes the instructions. RAG adds your own information. Fine-tuning retrains the model itself."},
  {"type": "list", "heading": "Start with prompting",
   "items": ["Be clear about the task", "Give a few examples", "Set the format and tone", "Quick, cheap, easy to test"],
   "say": "Start with prompting. Be clear about the task, give a few examples, and set the format and tone. It is quick, cheap, and easy to test."},
  {"type": "flow", "heading": "Use RAG for facts",
   "nodes": [["Question", "you ask"], ["Search", "your documents"], ["Add context", "best parts in prompt"], ["Answer", "with sources"]],
   "say": "Use RAG when answers depend on facts. When you ask a question, the system searches your documents, adds the best parts to the prompt, and the model answers with sources."},
  {"type": "timeline", "heading": "Fine-tuning for one narrow job",
   "items": [["Step 1", "Collect good examples"], ["Step 2", "Train the model"], ["Step 3", "Test it carefully"], ["Step 4", "Put it to work"]],
   "say": "Fine-tuning is for one narrow job. You collect many good examples, train the model on them, test it carefully, and then put it to work."},
  {"type": "bars", "heading": "Effort to set up", "items": [["Prompting", 1], ["RAG", 3], ["Fine-tuning", 5]], "unit": "",
   "note": "illustrative example",
   "say": "The effort grows at each step. Prompting needs almost nothing, RAG needs your data connected, and fine-tuning needs the most data, time, and computing."},
  {"type": "stats", "heading": "Which one to use",
   "items": [["Prompt", "for tone and format"], ["RAG", "for facts and fresh data"], ["Fine-tune", "for a narrow, repeated skill"]],
   "say": "So the rule is simple. Prompt for tone and format, use RAG for facts and fresh data, and fine-tune for a narrow, repeated skill."},
  {"type": "takeaway", "text": "Prompt first, add RAG for facts, fine-tune last.", "highlight": "fine-tune last",
   "say": "Prompt first, add RAG for facts, and fine-tune last."},
 ],
 "body": """Prompting, RAG or fine-tuning? These are the three main ways to get better answers from AI, and picking the right one saves time and money.

Think of them as three levers:
- Prompting changes the instructions
- RAG (retrieval-augmented generation) adds your own information
- Fine-tuning retrains the model itself on your examples

1. Start with prompting
Be clear about the task, give a few examples, and set the format and tone. It needs no extra data or computing, so it is the quickest and cheapest option to test.

2. Use RAG when answers depend on facts
The system searches your documents, adds the most relevant passages to the prompt, and the model answers with sources. It is the right choice when information must be accurate and current, such as policies, product details or customer service.

3. Fine-tune for one narrow job
You collect many good examples, train the model on them and test it carefully. It takes the most data, time and computing, so save it for a specialised task that repeats often.

The three are not rivals. Many real systems combine them: a fine-tuned model, fed by RAG, guided by a well-written prompt.

The simple version: prompt first, add RAG for facts, and fine-tune last.""",
 "tags": "#AIExplained #PromptEngineering #RAG #FineTuning #GenerativeAI",
}]
