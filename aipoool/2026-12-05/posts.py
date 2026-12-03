FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1205mid", "when": "2026-12-05T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Ai2 research agent\ntrained in simulation",
        "points": [
            ("4B", "Parameters: a small open\nmodel for deep research"),
            ("9 of 10", "Benchmarks where it leads\nopen research agents"),
            ("$17.52", "Search cost in simulation\nvs $4,548 on the live web"),
            ("128K", "Token context, with up to\n150 tool calls per task"),
        ],
        "body": """Training an AI research agent on the live web is slow and expensive. Ai2 has found a cheaper way.

On 1 December, the Allen Institute for AI (Ai2) released DR Tulu 2, an open deep research agent that searches, reads documents and assembles answers.

The key facts:
- A 4 billion parameter model, trained with reinforcement learning from Qwen3.5-4B
- Trained in simulated search environments built with Ai2's new DR-Anything framework, instead of on the live web
- Search costs for a comparison run: $17.52 in simulation, against $4,548 on the live web
- A 128,000-token context window and up to 150 tool calls per attempt
- New state of the art among open deep research agents on 9 of 10 benchmarks, according to Ai2
- Average score of 49.3, within 0.9 points of Qwen3.5-397B-A17B, a model with nearly 100 times as many total parameters
- Model weights, training data, code and the simulated environments are all released

The limits: the results are Ai2's own, and Tongyi DeepResearch still leads on one benchmark, BrowseComp-Plus.

What this means for businesses: research agents no longer need giant models or large search bills to train. Small open agents like this could handle internal research and document work on your own infrastructure. Test them on your own sources first.""",
        "tags": "#AIAgents #OpenSource #DeepResearch #Ai2 #SmallLanguageModels",
    },
    {
        "id": "d1205pm", "when": "2026-12-05T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Sidewalk robots learn\nsocial judgment",
        "points": [
            ("1/3", "Fewer human interventions\nacross the fleet"),
            ("50%+", "Faster in crowded,\ndifficult places"),
            ("2,000+", "Delivery robots deployed\nin the US and Australia"),
            ("4,000+", "Restaurants supported\nfor delivery"),
        ],
        "body": """Delivery robots are learning when to wait, when to yield and how to stay out of people's way.

On 2 December, Serve Robotics launched its Shared-Space Foundation Model, an end-to-end AI model for robots that move through spaces shared with people. It powers a new autonomy system that will run across Serve's fleet.

How it works:
- It learns from millions of real-world experiences on sidewalks and in hallways
- It uses lidar and cameras to read social cues and infer what a person intends to do
- It adjusts the robot's path as the scene changes

Early results reported by Serve:
- Human interventions are down by a third across the board
- Speeds are up by more than 50% in difficult, crowded environments
- More than 2,000 robots are deployed in the US and Australia, supporting delivery for more than 4,000 restaurants

"Sidewalks aren't just a navigation problem; they're a social one," said CEO Ali Kashani. He describes a flywheel: a robot that needs less help completes more deliveries, and every delivery makes the model better.

The results are early and come from Serve itself.

What this means for businesses: robots that need fewer remote supervisors cost less per delivery. When you evaluate any robot service, ask how often a person has to step in.""",
        "tags": "#Robotics #PhysicalAI #DeliveryRobots #ServeRobotics #Logistics",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
