FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d0102mid", "when": "2027-01-02T15:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "Netflix cut its AI\nwait from 9h to 1h",
        "points": [
            ("9x", "Faster typical turnaround\nper episode"),
            ("19x", "Faster for the slowest\nruns, same models"),
            ("39%", "Share of the old wait\nthat was real compute"),
            ("20 min", "Artwork median after a\nfollow-up rewrite"),
        ],
        "body": """Netflix made its AI pipeline about nine times faster without changing a single model.

In a Netflix Tech Blog post on 28 December, the company explained how it rebuilt the platform that runs machine learning on every title it receives. The system produces launch material such as artwork candidate frames, clips, tags and synopses for marketing, publicity and localisation teams.

The numbers Netflix shared:
- Median turnaround for a 45-60 minute episode fell from about 9 hours to about 1 hour
- The slowest 5% of runs fell from nearly 25 hours to 1 hour 18 minutes
- On the old platform, only 39% of the wait was actual computing; the rest was queues and handoffs
- A later rewrite of the artwork pipeline brought its median down to about 20 minutes, and shipped in two days

How they did it: measuring waiting time separately from compute time, caching results so finished work is never repeated, reusing shared building blocks across pipelines, and giving every code change its own test environment.

What this means for businesses: when AI feels slow, the model is often not the problem. Measure where the time actually goes before buying bigger models or more GPUs. The plumbing around AI can matter as much as the AI itself.""",
        "tags": "#AIinBusiness #MachineLearning #MLOps #Netflix #DigitalTransformation",
    },
    {
        "id": "d0102pm", "when": "2027-01-02T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "222,000 robot task\nruns before launch",
        "points": [
            ("222K", "Real-world task runs\nacross three jobs"),
            ("12", "Alpha Wheeled robots\nin the R&D fleet"),
            ("818K", "Simulated test episodes\nrun alongside"),
            ("Q1 2027", "First commercial installs\nand a new generation"),
        ],
        "body": """How much practice does a robot need before it goes to work? British robotics company Humanoid has shared a rare look.

In an update released on 22 December, Humanoid said its Alpha Wheeled research fleet has completed more than 222,000 real-world task runs, ahead of its first commercial installations.

The numbers, all company figures:
- Bottle picking: more than 100,000 runs, including over 10,000 done entirely by AI
- Ring picking: more than 91,000 runs
- Metal tote handling: more than 31,000 runs
- A fleet of 12 robots, over 2,700 hours of curated real-world data, 818,000 simulated test episodes and over 10,000 trained policy checkpoints

Humanoid did not publish an overall success rate, so these figures show the scale of data collection and testing, not finished commercial work. The company plans its first commercial installations and a new generation of wheeled robots in Q1 2027. Schaeffler has agreed to receive robots, and Bosch has a manufacturing agreement to support production.

What this means for businesses: robots learn from repetition, in the real world and in simulation. When you assess a robot vendor, ask how many real task runs sit behind the demo, and what share were fully autonomous.""",
        "tags": "#Robotics #HumanoidRobots #PhysicalAI #Manufacturing #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
