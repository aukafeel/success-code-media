EXPLAINERS = [{
 "id": "k1215", "when": "2026-12-15T08:30:00", "tag": "AI EXPLAINED",
 "title": "Embeddings and\nvector databases",
 "scenes": [
  {"type": "title", "sub": "How AI searches by meaning",
   "say": "Every time A.I. finds the right document, suggests a product, or answers from your files, it relies on embeddings. Here's how they work."},
  {"type": "pipeline", "heading": "Meaning turned into numbers",
   "inputs": ["Words", "Images", "Documents"], "core": "Embedding model", "outputs": ["A list of numbers", "called a vector"],
   "say": "An embedding model reads a word, an image, or a whole document, and turns its meaning into a long list of numbers, called a vector."},
  {"type": "bars", "heading": "How close is it to \"dog\"?",
   "items": [["Puppy", 92], ["Cat", 71], ["Car", 18]], "unit": "% similar", "note": "illustrative example",
   "say": "Things with a similar meaning get similar numbers. So puppy sits very close to dog, cat is a little further away, and car is far off."},
  {"type": "flow", "heading": "How semantic search works",
   "nodes": [["Question", "you ask"], ["Embed", "turn it into a vector"], ["Compare", "find the closest vectors"], ["Results", "matched by meaning"]],
   "say": "That powers semantic search. Your question becomes a vector, the system finds the closest stored vectors, and returns results that match the meaning, not just the exact words."},
  {"type": "funnel", "heading": "What a vector database does",
   "items": ["Millions of stored vectors", "Nearest neighbours", "Top matches", "Best few results"],
   "say": "A vector database is built to do this fast. It stores millions of vectors, finds the nearest neighbours, and narrows them down to the few best matches."},
  {"type": "hub", "heading": "Where businesses use it", "center": "Embeddings",
   "nodes": [["Smart search", ""], ["Recommendations", ""], ["Document chatbots", ""], ["Duplicate finding", ""], ["Ticket routing", ""]],
   "say": "Businesses use this for smarter search, product recommendations, chatbots that answer from company documents, finding duplicates, and routing support tickets."},
  {"type": "takeaway", "text": "Embeddings let computers search by meaning.", "highlight": "by meaning",
   "say": "In short, embeddings let computers search by meaning, not just by words."},
 ],
 "body": """Every time AI finds the right document, recommends a product or answers from your company files, it is probably using embeddings.

What is an embedding?
An embedding model reads a word, an image or a whole document and turns its meaning into a long list of numbers, called a vector.

Why that helps:
Things with a similar meaning get similar numbers. "Puppy" ends up close to "dog", "cat" a little further away, and "car" far off. Computers can then measure how close two pieces of content are in meaning.

How semantic search works:
1. You ask a question
2. The question is turned into a vector
3. The system finds the stored vectors closest to it
4. You get results that match the meaning, not just the exact words

What a vector database does:
It is built to store huge numbers of vectors and find the nearest ones quickly, narrowing millions of items down to the few best matches.

Where businesses use it:
- Smarter search across documents and products
- Recommendations
- Chatbots that answer from company documents (RAG)
- Finding duplicate records or tickets
- Routing support tickets to the right team

The simple version: embeddings let computers search by meaning, not just by words.""",
 "tags": "#AIExplained #Embeddings #VectorDatabase #SemanticSearch #GenerativeAI",
}]
