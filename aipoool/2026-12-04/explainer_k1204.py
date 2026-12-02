EXPLAINERS = [{
 "id": "k1204", "when": "2026-12-04T08:30:00", "tag": "AI EXPLAINED",
 "title": "What is RAG, and\nwhy it matters",
 "scenes": [
  {"type": "title", "sub": "How AI answers from your own company documents",
   "say": "What is RAG, and why is almost every business A.I. project built on it? Let's break it down in one minute."},
  {"type": "compare", "heading": "A normal chatbot vs RAG",
   "left": {"title": "Normal chatbot", "points": ["Knows only its training data", "Can be out of date", "Cannot see your files"]},
   "right": {"title": "With RAG", "points": ["Reads your documents first", "Stays up to date", "Shows its sources"]},
   "say": "A normal chatbot only knows what it learned in training. It can be out of date, and it cannot see your company's files."},
  {"type": "flow", "heading": "Retrieval-augmented generation",
   "nodes": [["Question", "you ask"], ["Search", "find the right documents"], ["Add context", "put the best parts in the prompt"], ["Answer", "written by the model"]],
   "say": "RAG, short for retrieval augmented generation, fixes that. When you ask a question, it first searches your documents, picks the most relevant parts, and adds them to the prompt. Then the model writes the answer."},
  {"type": "stack", "heading": "What happens under the hood",
   "layers": [["Your documents", "PDFs, wikis, policies"], ["Chunks", "split into small pieces"], ["Embeddings", "meaning turned into numbers"], ["Vector search", "finds similar meaning"]],
   "say": "Under the hood, your documents are split into small chunks and turned into numbers called embeddings. That lets a vector search find text with a similar meaning, not just matching words."},
  {"type": "pipeline", "heading": "What goes in, what comes out",
   "inputs": ["Your question", "Best few passages"], "core": "Language model", "outputs": ["Answer", "Source links"],
   "say": "So the model receives your question plus the best few passages, and gives back an answer with links to its sources."},
  {"type": "hub", "heading": "Where companies use it", "center": "RAG",
   "nodes": [["HR policies", ""], ["IT help desk", ""], ["Product manuals", ""], ["Contracts", ""], ["Sales playbooks", ""]],
   "say": "Companies use it for H.R. policies, I.T. help desks, product manuals, contracts, and sales playbooks."},
  {"type": "list", "heading": "Three rules for good results",
   "items": ["Clean up your documents first", "Keep them up to date", "Always show sources so people can check"],
   "say": "For good results, clean up your documents first, keep them up to date, and always show sources so people can check the answer."},
  {"type": "takeaway", "text": "RAG lets AI read before it answers.", "highlight": "read before it answers",
   "say": "In short, RAG lets A.I. read before it answers."},
 ],
 "body": """What is RAG, and why is almost every business AI project built on it?

A normal chatbot only knows what it learned during training. It can be out of date, and it cannot see your company's own files.

RAG, short for retrieval-augmented generation, fixes that in four steps:
1. You ask a question
2. The system searches your documents for the most relevant passages
3. Those passages are added to the prompt as context
4. The language model writes the answer, with links to its sources

Under the hood, documents are split into small chunks and turned into embeddings, numbers that capture meaning. A vector search then finds text with a similar meaning, not just matching keywords.

Where companies use it: HR policies, IT help desks, product manuals, contracts and sales playbooks.

Three rules for good results:
- Clean up your documents before you connect them
- Keep them up to date, because the answers are only as current as the files
- Always show sources, so people can check the answer

The simple version: RAG lets AI read before it answers.""",
 "tags": "#AIExplained #RAG #GenerativeAI #LLM #KnowledgeManagement",
}]
