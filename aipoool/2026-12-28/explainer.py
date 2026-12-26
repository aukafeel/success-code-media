EXPLAINERS = [{
 "id": "k1228", "when": "2026-12-28T08:30:00", "tag": "AI EXPLAINED",
 "title": "Open-weight vs\nclosed AI models",
 "scenes": [
  {"type": "title", "sub": "Which should your business use?",
   "say": "Open-weight or closed A.I. models: which should your business use? Here is the difference, and how to choose."},
  {"type": "compare", "heading": "Two kinds of AI model",
   "left": {"title": "Closed", "points": ["Runs on provider's servers", "Pay per use via API", "Weights kept private"]},
   "right": {"title": "Open-weight", "points": ["Download and run it yourself", "Fine-tune on your data", "Weights published"]},
   "say": "A closed model, like ChatGPT, Claude or Gemini, runs only on the provider's servers. An open-weight model is published, so you can download it and run it yourself."},
  {"type": "timeline", "heading": "Open weights go mainstream",
   "items": [["Jul 2023", "Meta Llama 2"], ["Sep 2023", "Mistral 7B"], ["Jan 2025", "DeepSeek-R1"], ["Aug 2025", "OpenAI gpt-oss"]],
   "say": "Open weights took off in twenty twenty-three with Meta's Llama two and Mistral seven B, then DeepSeek R one and OpenAI's own open models arrived in twenty twenty-five."},
  {"type": "list", "heading": "Why businesses choose open",
   "items": ["Data stays on your servers", "Fine-tune it for your tasks", "Lower cost at high volume", "No lock-in to one vendor"],
   "say": "Why choose open? Your data can stay on your own servers, you can fine-tune the model, costs can fall at high volume, and you avoid lock-in to one vendor."},
  {"type": "stack", "heading": "What you take on yourself",
   "layers": [["Hardware", "GPUs or cloud servers"], ["Hosting", "updates and uptime"], ["Guardrails", "safety and security"], ["Testing", "quality checks"]],
   "say": "But running it yourself means you own the whole stack: the hardware, hosting and updates, the safety guardrails, and the testing."},
  {"type": "funnel", "heading": "How to choose",
   "items": ["Business goal", "How sensitive is the data?", "Expected volume and cost", "Test on your real tasks"],
   "say": "To choose, start with the business goal, then check how sensitive the data is, estimate your volume, and test the models on your own real tasks."},
  {"type": "hub", "heading": "Most companies use both", "center": "Your AI apps",
   "nodes": [["Closed model", "hardest reasoning"], ["Open model", "private data"], ["Small open", "high volume"], ["Back-up", "never stuck"]],
   "say": "Most companies end up with a mix: closed models for the hardest reasoning, open models for private data and high volume, and a back-up option so they're never stuck."},
  {"type": "takeaway", "text": "Pick the model that fits the job, not the hype.", "highlight": "fits the job",
   "say": "Pick the model that fits the job, not the hype."},
 ],
 "body": """Open-weight or closed AI models: which should your business use?

A closed model, such as ChatGPT, Claude or Gemini, runs only on the provider's servers. You use it through an app or an API and pay per use, but the model itself stays private.

An open-weight model publishes its trained weights. You can download it, run it on your own servers or a cloud of your choice, and fine-tune it on your own data. Well-known examples include Meta's Llama, Mistral, DeepSeek and OpenAI's gpt-oss.

Open-weight is not always the same as open source: many open models do not share their training data or code, and licences vary.

Why businesses choose open:
- Sensitive data can stay on infrastructure you control
- You can tailor the model to your own tasks
- Costs can fall at high volume
- Less lock-in to a single vendor

What you take on yourself: the hardware, hosting and updates, safety guardrails and ongoing testing. The safety controls of a vendor's managed service do not come with a downloaded model.

How to choose:
1. Start with the business goal, not the model
2. Check how sensitive the data is
3. Estimate volume and total cost
4. Test candidates on your own real tasks, not just public benchmarks

Most companies end up using both: closed models for the hardest reasoning, open models for private data and high-volume work.

Pick the model that fits the job, not the hype.""",
 "tags": "#AIExplained #OpenSourceAI #LLM #GenerativeAI #AIStrategy",
}]
