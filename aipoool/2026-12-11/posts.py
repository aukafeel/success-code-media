FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1211mid", "when": "2026-12-11T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "Canva bets on one\nAI design agent",
        "points": [
            ("90%+", "Lower running cost than\nthe April Canva AI"),
            ("80M+", "People have used Canva's\nAI features, says Canva"),
            ("12+", "Specialist agents replaced\nby one agent, Cora"),
            ("3", "Model tiers: Standard,\nPremium and Ultra"),
        ],
        "body": """Canva has replaced its collection of AI helpers with a single design agent called Cora.

Launched on 8 December, Cora replaces the more than a dozen specialised agents behind Canva AI. From one conversation it can create fully editable presentations, websites, social posts, emails and spreadsheets.

The key facts:
- Canva says Cora costs more than 90% less to run than the April version of Canva AI, which it paused because output quality fell short and costs were too high
- It runs on Canva's own models for image generation and design editing
- It can pull context from apps such as Slack, Salesforce, Gmail and Notion, plus your existing designs and brand assets
- It can keep working after you close your laptop, in its own cloud environment
- A model selector offers three levels: Standard, Premium and Ultra
- Rollout began globally, including free-plan users, and will expand over the coming weeks

Canva says more than 80 million people have already used its AI features. The cost figures are Canva's own.

What this means for businesses: AI features are moving from many separate tools to one agent that does the whole job, and running cost is now a deciding factor. Set up your brand kit and templates well, because agents build from what you give them.""",
        "tags": "#AITools #AIAgents #Canva #Design #Marketing",
    },
    {
        "id": "d1211pm", "when": "2026-12-11T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "AMD buys Robotec.ai\nto train robots in sim",
        "points": [
            ("Warsaw", "Robotec.ai is based in\nWarsaw, Poland"),
            ("$8.2B", "AMD's earlier World Labs\ndeal, all stock"),
            ("Sim", "Digital twins and physics-\nbased simulation"),
            ("HIL", "Real sensors and controllers\nlinked to the simulator"),
        ],
        "body": """Chipmaker AMD is buying its way deeper into physical AI, the technology behind robots and self-driving vehicles.

On 7 December, AMD announced it has acquired Robotec.ai, a Warsaw-based company that builds simulation software for robots and autonomous vehicles. The price was not disclosed.

The key facts:
- Robotec.ai connects open-source and commercial simulation tools into one stack
- It covers digital twins, physics-based simulation and hardware-in-the-loop testing, where real sensors and controllers are linked to the simulator
- AMD wants developers to test their robot software in simulation and compare how it runs on different AMD processors before choosing hardware
- Earlier this year, Robotec.ai, AMD and Liquid AI built a warehouse robot demo running on a Ryzen AI mini-PC
- It follows AMD's all-stock deal for world-model startup World Labs, worth about $8.2 billion, which closed on 16 November

AMD has not shared how many employees are joining or a product timeline.

What this means for businesses: robots are increasingly trained and tested in virtual worlds before they touch a real factory floor. If you are planning automation, ask vendors how they simulate and validate their robots, and avoid locking into one hardware platform too early.""",
        "tags": "#Robotics #PhysicalAI #Simulation #AMD #DigitalTwin",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
