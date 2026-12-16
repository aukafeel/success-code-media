EXPLAINERS = [{
 "id": "k1218", "when": "2026-12-18T08:30:00", "tag": "ROBOTICS 101",
 "title": "What is a VLA\nrobot model?",
 "scenes": [
  {"type": "title", "sub": "Vision-language-action models, explained",
   "say": "How can a robot understand a plain request and act on it? Meet the vision language action model, or V.L.A."},
  {"type": "compare", "heading": "Chatbot vs VLA model",
   "left": {"title": "Chatbot", "points": ["Reads words", "Answers with words", "Lives on a screen"]},
   "right": {"title": "VLA model", "points": ["Sees through cameras", "Answers with movements", "Controls a robot"]},
   "say": "A chatbot reads words and answers with words. A V.L.A. model sees through cameras, reads your instruction, and answers with movements for a robot."},
  {"type": "pipeline", "heading": "What goes in, what comes out",
   "inputs": ["Camera images", "Instruction"], "core": "VLA model", "outputs": ["Arm moves", "Gripper action"],
   "say": "It takes camera images and an instruction, like pick up the red cup. Out come the robot's next moves for its arm and gripper."},
  {"type": "stack", "heading": "Inside the model",
   "layers": [["Vision", "sees the scene"], ["Language", "understands the task"], ["Action", "outputs motor commands"]],
   "say": "Inside, a vision part understands the scene, a language part understands the task, and an action part turns both into motor commands."},
  {"type": "cycle", "heading": "It runs in a loop", "center": "Many times a second",
   "nodes": [["See", ""], ["Decide", ""], ["Move", ""], ["Check", ""]],
   "say": "This runs in a loop. The robot sees, decides, moves a little, then checks again, many times a second, so it can adjust as things change."},
  {"type": "timeline", "heading": "How VLAs arrived",
   "items": [["2023", "Google DeepMind RT-2"], ["2024", "OpenVLA, open source"], ["2024", "Physical Intelligence pi-zero"], ["2025", "Gemini Robotics, NVIDIA GR00T N1"]],
   "say": "Google DeepMind's R.T. 2 popularised the idea in twenty twenty-three. OpenVLA and pi zero followed in twenty twenty-four, then Gemini Robotics and NVIDIA's GR00T N1."},
  {"type": "list", "heading": "Why it matters",
   "items": ["Learns from web and robot data", "One model, many tasks", "Still needs many demonstrations", "Test safely before real work"],
   "say": "Because they learn from web and robot data, one model can handle many tasks and new objects. But they still need lots of demonstrations and careful testing."},
  {"type": "takeaway", "text": "A VLA turns seeing and understanding into doing.", "highlight": "into doing",
   "say": "In short, a V.L.A. turns seeing and understanding into doing."},
 ],
 "body": """How does a robot understand "pick up the red cup" and actually do it? Increasingly, the answer is a vision-language-action model, or VLA.

A chatbot reads words and answers with words. A VLA sees through cameras, reads an instruction and answers with movements.

What goes in and what comes out:
- In: camera images plus a plain-language instruction
- Out: the robot's next arm and gripper movements

Inside, a vision part understands the scene, a language part understands the task, and an action part turns both into motor commands. This runs in a fast loop: see, decide, move a little, check again.

How VLAs arrived:
- 2023: Google DeepMind's RT-2 showed a vision-language model could output robot actions as tokens. On unseen scenarios its success rate rose to 62%, from 32% for the earlier RT-1
- 2024: OpenVLA (open source) and Physical Intelligence's pi-zero
- 2025: Google DeepMind's Gemini Robotics and NVIDIA's Isaac GR00T N1

Why it matters for business: because VLAs learn from web data as well as robot data, one model can handle many tasks and objects it has never seen. The limits are real, though. They still need large amounts of demonstration data, and every deployment needs careful testing before real work.

The simple version: a VLA turns seeing and understanding into doing.""",
 "tags": "#Robotics101 #VLA #PhysicalAI #Robotics #HumanoidRobots",
}]
