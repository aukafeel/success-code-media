EXPLAINERS = [{
 "id": "k1210", "when": "2026-12-10T08:30:00", "tag": "AI BASICS",
 "title": "What is a token\nand context window",
 "scenes": [
  {"type": "title", "sub": "How AI reads, and how much it can hold",
   "say": "Every A.I. model reads in tokens, and it can only hold so many at once. Here is what that means."},
  {"type": "flow", "heading": "From words to tokens",
   "nodes": [["Your text", "a question"], ["Tokens", "small pieces"], ["Numbers", "one per token"], ["Next token", "predicted"]],
   "say": "First, the model splits your text into small pieces called tokens, turns each one into a number, and predicts the next token, one at a time."},
  {"type": "stats", "heading": "A rule of thumb (English)",
   "items": [["~4", "characters per token"], ["100", "tokens is about 75 words"]],
   "source": "OpenAI Help Center",
   "say": "As a rule of thumb in English, one token is about four characters, so one hundred tokens is roughly seventy five words."},
  {"type": "stack", "heading": "What fills the context window",
   "layers": [["Instructions", "system prompt"], ["Chat history", "every earlier turn"], ["Files and tools", "documents, results"], ["The answer", "output counts too"]],
   "say": "The context window is the model's working memory. It holds the instructions, the chat so far, any files or tool results, and even the answer it writes."},
  {"type": "cycle", "heading": "Every turn adds up", "center": "Window fills",
   "nodes": [["You ask", ""], ["AI answers", ""], ["History grows", ""]],
   "say": "Every question and answer adds more tokens. When the window is full, older parts must be summarised or left out."},
  {"type": "bars", "heading": "Context window sizes (Claude)",
   "items": [["Other models", 0.2], ["Newest models", 1]], "unit": "M tokens",
   "source": "Anthropic docs",
   "say": "Sizes keep growing. Many Claude models hold two hundred thousand tokens, and the newest hold one million, roughly seven hundred and fifty thousand words."},
  {"type": "list", "heading": "Use it well",
   "items": ["Start a new chat for new tasks", "Share only the relevant files", "Summarise long threads", "Remember: you pay per token"],
   "say": "But more is not always better, because accuracy can drop as the window fills. Start new chats for new tasks, share only relevant files, summarise long threads, and remember you pay per token."},
  {"type": "takeaway", "text": "Tokens are how AI reads. The window is what it can keep in mind.", "highlight": "keep in mind",
   "say": "In short, tokens are how A.I. reads, and the context window is how much it can keep in mind."},
 ],
 "body": """Every AI model reads and writes in tokens, and it can only hold so many at once. Two simple ideas explain a lot about how AI tools behave and what they cost.

What is a token?
Before a model reads your text, it splits it into small pieces called tokens: whole words, parts of words or punctuation. Each token becomes a number, and the model writes its answer one token at a time.

A rule of thumb from OpenAI for English text:
- 1 token is about 4 characters
- 100 tokens is about 75 words

What is a context window?
It is the model's working memory: everything it can consider at once. That includes the instructions, the conversation so far, any documents or tool results, and the answer it is writing.

Every turn adds more tokens. When the window is full, older parts have to be summarised or left out. According to Anthropic's documentation, many Claude models have a 200,000-token window and the newest have 1 million tokens.

Bigger is not automatically better. Anthropic notes that accuracy and recall can degrade as the token count grows.

How to use AI tools well:
1. Start a new chat for a new task
2. Share only the documents that matter
3. Summarise long threads
4. Remember that API usage is priced per token

The simple version: tokens are how AI reads, and the context window is how much it can keep in mind.""",
 "tags": "#AIExplained #Tokens #ContextWindow #LLM #GenerativeAI",
}]
