EXPLAINERS = [{
 "id": "k1207", "when": "2026-12-07T08:30:00", "tag": "ROBOTICS 101",
 "title": "How humanoid\nrobots learn",
 "scenes": [
  {"type": "title", "sub": "Demos, simulation and practice",
   "say": "How does a humanoid robot learn to fold laundry or stack boxes? Not from a rulebook. It learns a lot like an apprentice."},
  {"type": "hub", "heading": "Four ways robots learn", "center": "Robot brain",
   "nodes": [["Video", "watching people"], ["Teleoperation", "human demos"], ["Simulation", "virtual practice"], ["Practice", "on real robots"]],
   "say": "Today's robot brains learn in four ways: by watching videos of people, by copying human demonstrations, by practising in simulation, and by practising in the real world."},
  {"type": "pipeline", "heading": "Teleoperation: learning by example",
   "inputs": ["Operator in VR", "Hand tracking"], "core": "Robot copies", "outputs": ["Camera video", "Joint movements"],
   "say": "In teleoperation, a person wears a V.R. headset and steers the robot. The robot records what it sees and how it moves, and that becomes training data."},
  {"type": "compare", "heading": "Simulation vs real world",
   "left": {"title": "Simulation", "points": ["Thousands of robots at once", "Safe to fail", "Fast and cheap"]},
   "right": {"title": "Real world", "points": ["Real physics and friction", "Slow and costly", "Closes the sim-to-real gap"]},
   "say": "In simulation, thousands of virtual robots can practise at once, safely and cheaply. But a virtual world is never perfect, so skills must be tested on real robots too."},
  {"type": "cycle", "heading": "Learning by trial and error", "center": "Reinforcement learning",
   "nodes": [["Try", "attempt the task"], ["Score", "reward or penalty"], ["Adjust", "improve the policy"], ["Repeat", "again and again"]],
   "say": "Much of that practice uses reinforcement learning. The robot tries, gets a score, adjusts, and tries again, until walking or grasping becomes reliable."},
  {"type": "funnel", "heading": "The robot data pyramid",
   "items": ["Internet video: huge, cheap", "Simulation and world models", "Human demonstrations", "Real robot data"],
   "source": "Concept: NVIDIA Isaac GR00T",
   "say": "N.V.I.D.I.A. describes a data pyramid. Lots of internet video at the base, then simulated data and A.I. world models, then human demos, and at the top, small amounts of precious real robot data."},
  {"type": "takeaway", "text": "Robots learn by watching, copying and practising.", "highlight": "watching, copying and practising",
   "say": "In short, robots learn like apprentices: they watch, they copy, and they practise."},
 ],
 "body": """How does a humanoid robot learn to fold laundry or stack boxes? Not from a rulebook. It learns a lot like an apprentice.

Today's robot brains learn in four ways:
1. Watching video of people, to understand how humans handle objects
2. Teleoperation: a person wears a VR headset and steers the robot, which records what it sees and how it moves
3. Simulation: thousands of virtual robots practise at once, safely and cheaply
4. Real-world practice on physical robots

Much of that practice uses reinforcement learning. The robot tries a task, gets a score, adjusts and tries again, until walking or grasping becomes reliable.

Simulation is fast, but it is never a perfect copy of reality. Friction, lighting and wobbly objects behave differently in the real world. Engineers call this the sim-to-real gap, which is why skills are always tested on real robots.

NVIDIA describes the result as a data pyramid:
- At the base: huge amounts of internet and human video
- In the middle: simulated data, increasingly from AI world models
- At the top: smaller amounts of real robot data, the most precise and the most expensive to collect

What this means for businesses: when you evaluate a robot, ask how it was trained, how much real-world data it has seen for your type of task, and how it improves after it is deployed.

The simple version: robots learn by watching, copying and practising.""",
 "tags": "#Robotics101 #HumanoidRobots #PhysicalAI #RobotLearning #Simulation",
}]
