EXPLAINERS = [{
 "id": "k1209", "when": "2026-12-09T08:30:00", "tag": "AI BASICS",
 "title": "Why AI makes\nthings up",
 "scenes": [
  {"type": "title", "sub": "Hallucinations, and how to check answers",
   "say": "Why does A.I. sometimes say things that are simply not true, with total confidence? These mistakes are called hallucinations."},
  {"type": "pipeline", "heading": "Predicting, not looking up",
   "inputs": ["Your question"], "core": "Language model", "outputs": ["Most likely next words"],
   "say": "A language model does not look facts up. It takes your question and predicts the most likely next words, one after another."},
  {"type": "compare", "heading": "What is easy, what is hard",
   "left": {"title": "Easy to learn", "points": ["Spelling", "Grammar", "Common patterns"]},
   "right": {"title": "Hard to learn", "points": ["Rare facts", "Exact dates", "Paper titles"]},
   "say": "Spelling, grammar and common patterns are easy to learn from billions of examples. Rare facts, like an exact date or a paper title, are much harder to predict."},
  {"type": "hub", "heading": "Where it shows up", "center": "Hallucinations",
   "nodes": [["Fake citations", ""], ["Wrong dates", ""], ["Made-up numbers", ""], ["Invented quotes", ""]],
   "say": "That is why hallucinations often look like fake citations, wrong dates, made-up numbers and invented quotes."},
  {"type": "stats", "heading": "Why guessing gets rewarded",
   "items": [["1 in 365", "chance a birthday guess is right"], ["0", "points for \"I don't know\""]],
   "source": "OpenAI: Why language models hallucinate",
   "say": "Many tests reward guessing. A model that guesses a birthday has a one in three hundred and sixty five chance of being right, but saying I don't know scores zero."},
  {"type": "funnel", "heading": "How to check an answer",
   "items": ["AI answer", "Ask for sources", "Open the sources", "Verify names and numbers", "A person signs off"],
   "say": "So check every important answer. Ask for its sources, open them, verify the key names and numbers, and let a person sign off."},
  {"type": "list", "heading": "Four ways to reduce it",
   "items": ["Ground it in your documents", "Let it say \"I don't know\"", "Connect it to search", "Keep a human in the loop"],
   "say": "To reduce mistakes, ground the A.I. in your own documents, let it say I don't know, connect it to search, and keep a human in the loop."},
  {"type": "takeaway", "text": "Treat AI like a confident intern: check its work.", "highlight": "check its work",
   "say": "In short, treat A.I. like a confident new intern, and always check its work."},
 ],
 "body": """Why does AI sometimes state things that are simply not true, with total confidence? These mistakes are called hallucinations.

A language model does not look facts up. It predicts the most likely next words, one after another.

Spelling, grammar and common patterns are easy to learn from huge amounts of text. Rare facts, such as an exact date, a paper title or a specific figure, are much harder to predict, so the model can produce something that sounds right but is wrong.

Where hallucinations usually show up:
- Fake citations and links
- Wrong dates
- Made-up numbers
- Invented quotes

OpenAI's research on hallucinations points to a second cause: many evaluations reward guessing. If a model guesses someone's birthday, it has a 1 in 365 chance of being right. Saying "I don't know" scores zero.

How to check an important answer:
1. Ask for sources
2. Open them and read them
3. Verify the key names and numbers
4. Let a person sign off

Four ways to reduce hallucinations at work:
- Ground the AI in your own documents (RAG)
- Allow it to say "I don't know"
- Connect it to search or trusted tools
- Keep a human in the loop for anything that matters

The simple version: treat AI like a confident intern, and always check its work.""",
 "tags": "#AIExplained #AIHallucinations #GenerativeAI #LLM #ResponsibleAI",
}]
