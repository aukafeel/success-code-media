FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1209mid", "when": "2026-12-09T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "AWS uses maths to find\nbugs AI models miss",
        "points": [
            ("800+", "Bugs found across 22\npopular open-source projects"),
            ("Lean", "Theorem prover checks code\nagainst intended behaviour"),
            ("Fixes", "Reproduces each bug, then\nproposes and proves a fix"),
            ("Preview", "Opening first to a limited\nnumber of customers"),
        ],
        "body": """AWS has unveiled Project C2, short for Project Code Confidence, a tool that combines AI agents with mathematical proof to find software bugs that testing and AI models often miss.

Announced at re:Invent on 30 November, C2 reads the code and its documentation to understand what the system is meant to do, then tries to prove that the code actually does it. When the proof fails, it has either misunderstood the intent or found a real bug.

The key facts:
- It uses automated reasoning with the Lean theorem prover, which can cover every possible ordering of events instead of testing them one by one
- AWS says it found more than 800 bugs across 22 popular open-source projects and shared fixes with the maintainers
- For each bug it builds a test that reproduces it, rates its severity, and develops and proves a fix
- AWS has applied it to Amazon Aurora, DynamoDB and Elastic Block Store
- Access is opening first to a limited number of customers

The limits: the bug counts are AWS's own, and it has not published how many fixes were merged.

What this means for businesses: as AI writes more code, rare bugs in error-handling and timing get more costly. Pair AI coding with stronger verification, not just more tests.""",
        "tags": "#AITools #SoftwareEngineering #AWS #AIAgents #CodeQuality",
    },
    {
        "id": "d1209pm", "when": "2026-12-09T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Robot brain shrunk to\nfit an 8GB board",
        "points": [
            ("~60%", "Smaller than the original\npi0.5 robot model"),
            ("8 GB", "Runs on an NVIDIA Jetson\nOrin Nano Super board"),
            ("230 ms", "Per decision on that\nboard, about 4 per second"),
            ("41.8%", "RoboLab tasks completed\nvs 30.6% for the original"),
        ],
        "body": """Robot AI models usually need powerful computers. Spain's Multiverse Computing has shrunk one to fit on a small, low-cost board.

On 4 December, Multiverse released Ash on Hugging Face: two compressed versions of Physical Intelligence's pi0.5 vision-language-action model, which turns camera images and instructions into robot actions.

The key facts:
- Ash-Droid (general purpose) has 1.51 billion parameters and Ash-Libero (specialist) 1.46 billion, against 3.62 billion for the original, roughly 60% smaller
- Both run on an 8 GB NVIDIA Jetson Orin Nano Super at about 221 to 230 milliseconds per decision; the original did not fit in memory there in a standard setup
- On the RoboLab simulation benchmark, Ash-Droid completed 41.8% of 120 tasks, against 30.6% for the original in Multiverse's own runs
- Free to use, including commercially, for organisations with under US$20 million in annual revenue; larger firms need a licence for commercial use

The limits: all results are Multiverse's own, in simulation only, and Ash has not been tested on a physical robot. Multiverse says its success rates are still too low for unsupervised use.

What this means for businesses: robot intelligence is moving onto cheaper on-device hardware, which could lower costs and keep data local. For now, treat it as a research and prototyping tool.""",
        "tags": "#Robotics #PhysicalAI #EdgeAI #RobotLearning #OpenSource",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
