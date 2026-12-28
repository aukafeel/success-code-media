FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1230mid", "when": "2026-12-30T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Google's new guard\nchecks AI agents",
        "points": [
            ("3x", "Fewer successful attacks\nin Gray Swan AI testing"),
            ("4x", "Fewer attacks than an\nAI-only monitor"),
            ("~99%", "Of live actions pass\nwithout interruption"),
            ("3", "Verdicts for each action:\nAllow, Ask or Deny"),
        ],
        "body": """AI agents are getting a security guard that checks their work before they act.

On 21 December, Google DeepMind introduced a real-time security oversight agent. It reviews each action an AI agent proposes, such as running a command or opening a web link, before that action happens.

How it works:
- Most decisions are made by fast, rule-based code, with AI judgement called in only for targeted checks
- Every action gets one of three verdicts: Allow, Ask or Deny
- It checks code packages against Open Source Insights to block known malicious code
- It tracks where data came from during a session, to catch attacks that unfold over several steps

The results Google reports:
- Nearly 3x fewer successful attacks in third-party testing by Gray Swan AI, compared with existing safeguards alone
- 4x fewer attacks than a purely AI-based monitor
- Nearly 99% of live internal actions pass without interruption

It is rolling out first in Google Antigravity's Auto mode and for code execution in the Gemini app. DeepMind calls this an early assessment and says no single safeguard stops every attack.

What this means for businesses: as agents take on real work, the question is not only what they can do, but what checks them before they do it. Layered controls, where routine actions run freely and risky ones pause for a person, are becoming the standard design.""",
        "tags": "#AIAgents #AISafety #CyberSecurity #GoogleDeepMind #AgenticAI",
    },
    {
        "id": "d1230pm", "when": "2026-12-30T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Robots to clean 1,300\nTesco Express stores",
        "points": [
            ("1,300", "Tesco Express stores\nin the UK rollout"),
            ("20 min", "Setup in a 3,000 sq m\nsupermarket (Gausium)"),
            ("LiDAR", "3D maps that update when\nshelves are moved"),
            ("1 pass", "Sweeps and scrubs\nin a single run"),
        ],
        "body": """Robots are taking over one of retail's least-loved jobs: cleaning the floors.

On 21 December, robotics company Gausium announced that its Mira cleaning robots are rolling out across 1,300 Tesco Express stores in the UK, with its exclusive UK supply partner ICE. Gausium calls it the largest deployment of robotic cleaning machines in the UK and its own largest deployment worldwide.

How Mira works:
- A staff member guides it through the main aisles once while it maps the store with 3D LiDAR
- It filters out shoppers and trolleys, then sets up cleaning zones for that store's layout
- When shelves or promotional displays move, it updates its map without manual remapping
- A front roller brush picks up debris and rear brushes scrub, so one pass replaces a separate sweeping run

Gausium says setup takes as little as 20 minutes in a 3,000 square metre supermarket. It has not published a rollout schedule, and Tesco has not issued its own statement.

What this means for businesses: the robots winning in retail today are not humanoids. They are focused machines that do one repetitive job reliably, need very little setup, and free staff to spend time with customers. That is a useful bar for judging any automation project.""",
        "tags": "#Robotics #Retail #Automation #ServiceRobots #FutureOfWork",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
