EXPLAINERS = [{
 "id": "k1227", "when": "2026-12-27T08:30:00", "tag": "ROBOTICS 101",
 "title": "What is a\ndigital twin?",
 "scenes": [
  {"type": "title", "sub": "Why robots practise in a virtual copy first",
   "say": "What is a digital twin, and why do robot makers test everything in one first?"},
  {"type": "compare", "heading": "Simulation vs digital twin",
   "left": {"title": "Simulation", "points": ["Runs set scenarios", "No live link", "Good for design"]},
   "right": {"title": "Digital twin", "points": ["Mirrors a real thing", "Fed by live data", "Sends changes back"]},
   "say": "A simulation runs scenarios set up in advance. A digital twin is a virtual copy of a real machine, factory or process, kept in sync with live data."},
  {"type": "cycle", "heading": "How a twin stays in sync", "center": "Digital twin",
   "nodes": [["Sense", "sensors collect data"], ["Sync", "copy updates"], ["Analyse", "spot problems"], ["Act", "send back changes"]],
   "say": "Sensors collect data, the twin updates to match, software spots problems and tests what-if ideas, and the best changes go back to the real world."},
  {"type": "stack", "heading": "Twins come in sizes",
   "layers": [["Component", "a motor or valve"], ["Asset", "several parts together"], ["System", "a whole machine"], ["Process", "a factory or supply chain"]],
   "say": "Twins come in sizes: one component like a motor, an asset of several parts, a whole system, or an entire factory process."},
  {"type": "pipeline", "heading": "How robots learn in a twin",
   "inputs": ["Virtual robot", "Virtual factory"], "core": "Practice in simulation", "outputs": ["Trained skills", "Real robot"],
   "say": "For robots, the twin is a safe practice ground. A virtual robot trains in a virtual factory, again and again, then the skills move onto the real machine."},
  {"type": "hub", "heading": "Where companies use them", "center": "Digital twins",
   "nodes": [["Factories", ""], ["Warehouses", ""], ["Robot fleets", ""], ["Wind turbines", ""], ["Supply chains", ""]],
   "say": "Companies use digital twins to plan factory layouts, test warehouse robot fleets, monitor wind turbines, and rehearse changes to their supply chains."},
  {"type": "list", "heading": "Why it matters for business",
   "items": ["Test changes before spending money", "Catch failures early", "Train robots safely", "Create extra training data"],
   "say": "The business case is simple: test changes before you spend money, catch failures early, train robots without risking people or equipment, and create extra training data for A.I."},
  {"type": "takeaway", "text": "Practise in the copy, then change the real thing.", "highlight": "Practise in the copy",
   "say": "In short, a digital twin lets you practise in the copy, before you change the real thing."},
 ],
 "body": """What is a digital twin, and why do robot makers test everything in one first?

A simulation runs scenarios you set up in advance. A digital twin goes a step further: it is a virtual copy of a real machine, factory or process, kept in sync with live data from the real thing.

How a twin works:
1. Sense: sensors on the real asset collect data
2. Sync: the virtual copy updates to match
3. Analyse: software spots problems and tests what-if ideas
4. Act: the best changes are sent back to the real world

Twins come in different sizes, from a single component such as a motor, to a full machine, to an entire factory or supply chain.

For robotics, the twin is a safe practice ground. A virtual robot can train in a virtual factory again and again, and the skills it learns are then transferred to the real machine.

Where companies use them: factory layout planning, warehouse robot fleets, wind turbines and supply chains.

Why it matters for business:
- Test changes before you spend money on them
- Catch failures early
- Train robots without risking people or equipment
- Create extra training data for AI

The idea is older than it sounds. NASA used physical replicas of spacecraft in the 1960s, and the term "digital twin" appeared in a NASA technology roadmap in 2010.

The simple version: practise in the copy, then change the real thing.""",
 "tags": "#Robotics101 #DigitalTwin #Simulation #PhysicalAI #Manufacturing",
}]
