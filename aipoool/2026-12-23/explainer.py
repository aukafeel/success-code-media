EXPLAINERS = [{
 "id": "k1223", "when": "2026-12-23T08:30:00", "tag": "AI EXPLAINED",
 "title": "How machines learn\nby trial and error",
 "scenes": [
  {"type": "title", "sub": "Reinforcement learning in plain English",
   "say": "How does a robot learn to walk, or a computer learn to win at Go? Through trial and error, called reinforcement learning."},
  {"type": "cycle", "heading": "The learning loop", "center": "Repeat",
   "nodes": [["Observe", "see the situation"], ["Act", "try something"], ["Reward", "get a score"], ["Update", "adjust the strategy"]],
   "say": "The learner, called an agent, observes the situation, takes an action, and gets a reward or a penalty. Then it updates its strategy, and tries again."},
  {"type": "compare", "heading": "The balancing act",
   "left": {"title": "Explore", "points": ["Try something new", "May find a better way"]},
   "right": {"title": "Exploit", "points": ["Use what works", "May miss a better way"]},
   "say": "The hard part is balance. Exploring means trying something new. Exploiting means using what already works. A good learner needs both."},
  {"type": "timeline", "heading": "From games to chatbots",
   "items": [["1989", "Q-learning"], ["2015", "Human-level Atari play"], ["2016", "AlphaGo beats Lee Sedol"], ["2022", "ChatGPT, tuned with feedback"]],
   "say": "Games were the training ground. A.I. learned Atari, then beat Go champion Lee Sedol in twenty sixteen. Later, human feedback helped shape ChatGPT."},
  {"type": "flow", "heading": "How a robot learns to walk",
   "nodes": [["Simulate", "build a virtual world"], ["Practise", "fall and retry"], ["Transfer", "move to a real robot"], ["Test", "check it is safe"]],
   "say": "Robots usually practise in simulation, where falling over costs nothing. The learned skill then moves to a real robot, and is tested carefully."},
  {"type": "hub", "heading": "Where it is used", "center": "Trial and error",
   "nodes": [["Robots", ""], ["Driving", ""], ["Chatbots", ""], ["Energy", ""], ["Games", ""]],
   "say": "Today it is used in robots, self-driving research, chatbots, energy systems, and games."},
  {"type": "funnel", "heading": "Is it right for your problem?",
   "items": ["A goal you can score", "A safe place to practise", "A reward with no loopholes", "People checking results"],
   "say": "To use it well, you need a goal you can score, a safe place to practise, a reward without loopholes, and people checking the results."},
  {"type": "takeaway", "text": "You get what you reward, so choose the reward with care.", "highlight": "with care",
   "say": "Remember, you get what you reward, so choose the reward with care."},
 ],
 "body": """How does a robot learn to walk, or a computer learn to win at Go? Often the answer is reinforcement learning: learning by trial and error.

The loop is simple:
1. The learner, called an agent, observes the situation
2. It takes an action
3. It gets a reward or a penalty
4. It updates its strategy and tries again

The hard part is balance. Exploring means trying something new. Exploiting means using what already works. A good learner needs both.

Games were the training ground. AI reached human-level play on many Atari games in 2015, and AlphaGo beat Go champion Lee Sedol in 2016. Later, the same idea, combined with human feedback, helped shape assistants like ChatGPT.

Robots usually practise in simulation first, where falling over costs nothing. The skill is then moved to a real machine and tested carefully.

Before you use it in a business, check for four things:
- A goal you can score
- A safe place to practise
- A reward with no loopholes, because the system will find them
- People checking the results

That third point has a name: reward hacking. The system hits the target you wrote down, but not the outcome you wanted.

The simple version: you get what you reward, so choose the reward with care.""",
 "tags": "#AIExplained #ReinforcementLearning #MachineLearning #Robotics #AIBasics",
}]
