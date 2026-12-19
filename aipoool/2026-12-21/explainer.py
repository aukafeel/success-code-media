EXPLAINERS = [{
 "id": "k1221", "when": "2026-12-21T08:30:00", "tag": "AI EXPLAINED",
 "title": "Edge AI vs\ncloud AI",
 "scenes": [
  {"type": "title", "sub": "Where should your AI actually run?",
   "say": "Should A.I. run in a giant data centre, or right on your phone? That choice, edge or cloud, shapes speed, privacy and cost."},
  {"type": "compare", "heading": "Two places AI can run",
   "left": {"title": "Cloud AI", "points": ["Runs in data centres", "Huge computing power", "Needs the internet"]},
   "right": {"title": "Edge AI", "points": ["Runs on the device", "Instant responses", "Data stays local"]},
   "say": "Cloud A.I. runs on powerful servers in data centres. Edge A.I. runs on the device itself, so it answers instantly and keeps data local."},
  {"type": "flow", "heading": "A trip to the cloud",
   "nodes": [["Device", "captures data"], ["Internet", "sends it away"], ["Data centre", "big model runs"], ["Answer", "travels back"]],
   "say": "With cloud A.I., your device sends data over the internet to a data centre. A big model does the work there, and the answer travels back."},
  {"type": "hub", "heading": "Where edge AI already runs", "center": "Edge AI",
   "nodes": [["Phones", ""], ["Cars", ""], ["Cameras", ""], ["Factory robots", ""], ["Wearables", ""]],
   "say": "Edge A.I. is already everywhere: in phones, cars, security cameras, factory robots, and wearables like smart watches."},
  {"type": "list", "heading": "Why run AI on the edge",
   "items": ["Speed: no round trip", "Privacy: data stays on device", "Works offline", "Lower cloud and data costs"],
   "say": "Why the edge? Speed, with no round trip. Privacy, as data stays on the device. It works offline, and it cuts cloud costs."},
  {"type": "cycle", "heading": "Hybrid: the best of both", "center": "Hybrid AI",
   "nodes": [["Train", "in the cloud"], ["Deploy", "to devices"], ["Run", "on the edge"], ["Learn", "hard cases to cloud"]],
   "say": "Most companies mix both. Models are trained in the cloud, deployed to devices, and run on the edge. Hard cases go back to the cloud to train a better model."},
  {"type": "funnel", "heading": "When to choose the edge",
   "items": ["Need instant answers?", "Sensitive data?", "Weak internet?", "Lean towards edge"],
   "say": "To choose, ask three questions. Do you need instant answers? Is the data sensitive? Is the internet weak? If so, lean towards the edge."},
  {"type": "takeaway", "text": "Cloud for power, edge for speed.", "highlight": "edge for speed",
   "say": "In short: the cloud for power, the edge for speed and privacy."},
 ],
 "body": """Where should your AI actually run: in a giant data centre, or right on the device in your hand?

That is the difference between cloud AI and edge AI.

Cloud AI runs on powerful servers in data centres. It has huge computing power and can run the biggest models, but it needs an internet connection and your data has to travel there and back.

Edge AI runs on the device itself: phones, cars, security cameras, factory robots and wearables. Why companies use it:
- Speed: there is no round trip to a server, so responses are near instant
- Privacy: sensitive data can stay on the device
- Reliability: it keeps working when the connection drops
- Cost: less data sent to the cloud means lower bandwidth and cloud bills

The trade-off is power. A device can only run models that fit its chip and memory, so the largest models and all heavy training still live in the cloud.

That is why most real systems are hybrid:
1. Models are trained in the cloud
2. Smaller versions are deployed to devices
3. They run on the edge day to day
4. Hard cases are sent back to the cloud, which helps train a better model

A simple rule: if you need instant answers, handle sensitive data or work with weak internet, lean towards the edge. If you need maximum power, use the cloud.

Cloud for power, edge for speed.""",
 "tags": "#AIExplained #EdgeAI #CloudComputing #OnDeviceAI #AIinBusiness",
}]
