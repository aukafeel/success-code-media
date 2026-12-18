EXPLAINERS = [{
 "id": "k1220", "when": "2026-12-20T08:30:00", "tag": "AI BASICS",
 "title": "What GPUs and AI\nchips really do",
 "scenes": [
  {"type": "title", "sub": "Why the AI race is also a chip race",
   "say": "Why is everyone in A.I. fighting over chips? Here is what G.P.U.s actually do."},
  {"type": "compare", "heading": "CPU vs GPU",
   "left": {"title": "CPU", "points": ["A few powerful cores", "One step after another", "Runs the whole computer"]},
   "right": {"title": "GPU", "points": ["Thousands of small cores", "All working at once", "Built for heavy maths"]},
   "say": "A C.P.U. has a few powerful cores that work one step after another. A G.P.U. has thousands of smaller cores, all working at the same time."},
  {"type": "pipeline", "heading": "AI is mostly maths",
   "inputs": ["Words as numbers", "Model weights"], "core": "Millions of multiplications", "outputs": ["Next word"],
   "say": "That matters because A.I. is mostly maths. Words become numbers, they are multiplied by the model's weights millions of times, and out comes the next word."},
  {"type": "stack", "heading": "Inside an AI server",
   "layers": [["Chips", "GPUs or TPUs"], ["Fast memory", "right beside the chip"], ["Networking", "links thousands of chips"], ["Software", "runs it all"]],
   "say": "An A.I. server stacks the chips, fast memory right beside them, networking that links thousands of chips, and software on top."},
  {"type": "timeline", "heading": "From games to AI",
   "items": [["2006", "CUDA opens GPUs to maths"], ["2012", "GPU-trained AlexNet wins"], ["2016", "Google reveals its TPU"], ["Today", "NPUs in phones and laptops"]],
   "say": "In 2006, CUDA opened gaming chips to general maths. In 2012, a G.P.U.-trained model won a major image contest. Google revealed its own A.I. chip in 2016, and today, phones carry N.P.U.s."},
  {"type": "stats", "heading": "How fast chips got faster",
   "items": [["7,000x", "GPU performance since 2003"], ["1,000x", "NVIDIA AI inference gain in 10 years"]],
   "source": "Stanford AI Index 2023, NVIDIA",
   "say": "Stanford's A.I. Index found G.P.U. performance rose about seven thousand times since 2003, and NVIDIA says its A.I. inference speed rose a thousand times in ten years."},
  {"type": "list", "heading": "Why it matters for business",
   "items": ["Chips set the cost of every answer", "Chips set the speed too", "Rent them in the cloud", "NPUs keep small AI on your laptop"],
   "say": "For business, chips set the cost and speed of every A.I. answer. You can rent them in the cloud, and N.P.U.s keep smaller A.I. on your own laptop."},
  {"type": "takeaway", "text": "AI runs on maths, and chips do the maths.", "highlight": "chips do the maths",
   "say": "A.I. runs on maths, and chips do the maths."},
 ],
 "body": """Why is everyone in AI fighting over chips? Because AI is, at its core, a huge amount of maths.

CPU vs GPU:
- A CPU has a few powerful cores that work through tasks one step after another. It runs the whole computer.
- A GPU has thousands of smaller cores that all work at the same time. It was built for video game graphics, but that same parallel design is perfect for AI.

Why AI needs that: when you ask a model a question, your words are turned into numbers and multiplied by the model's weights millions of times to predict the next word. Many small calculations at once is exactly what a GPU is good at.

Inside an AI server, the chips sit next to very fast memory, networking links thousands of chips together, and software runs the whole system.

A short history:
1. 2006: NVIDIA's CUDA opens GPUs up to general maths
2. 2012: AlexNet, trained on GPUs, wins the ImageNet image-recognition contest
3. 2016: Google reveals its own AI chip, the TPU
4. Today: NPUs, small AI chips, run AI on phones and laptops

According to Stanford's 2023 AI Index, GPU performance rose roughly 7,000 times since 2003.

What it means for business: chips decide the cost and speed of every AI answer. You can rent them in the cloud instead of buying them, and NPUs let smaller AI run privately on your own devices.

AI runs on maths, and chips do the maths.""",
 "tags": "#AIExplained #GPU #AIChips #Semiconductors #AIInfrastructure",
}]
