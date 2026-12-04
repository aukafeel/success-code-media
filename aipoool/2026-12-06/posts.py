FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1206mid", "when": "2026-12-06T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "AI agents get their\nown ID and memory",
        "points": [
            ("Dec 8", "Agent Identity and Scoped\nAccess generally available"),
            ("32%", "Higher task success in\nSalesforce's own tests"),
            ("100+", "Early adopter customers\nusing the capabilities"),
            ("67%", "Expected growth in agents\nover the next two years"),
        ],
        "body": """As companies run more AI agents, two questions keep coming up: who is this agent acting for, and what does it actually know?

On 3 December, Salesforce announced Agent Identity and Agent Memory to answer both.

Agent Identity:
- Gives every AI agent its own distinct identity
- Scoped Access sets what each agent can see and do on an employee's behalf
- An agent acting for an employee can never exceed that employee's permissions
- Generally available on 8 December, with a toolkit for third-party agents acting for the whole organisation expected in early 2027

Agent Memory:
- Builds a shared, governed memory and knowledge graph on Salesforce Data 360
- Connects to data where it already lives, including Snowflake, Databricks, AWS and Microsoft, without copying it
- Works with outside assistants such as Claude, ChatGPT, Copilot and Gemini through APIs, SDKs and MCP
- Gives each agent only the context its task and permissions allow

Salesforce says more than 100 early adopter customers are using these capabilities, and reports a 32% increase in task success in its own internal benchmarks.

What this means for businesses: treat every AI agent like a new employee. Give it an identity, limit its access to what the job needs, and make sure you can see what it did and why.""",
        "tags": "#AIAgents #Salesforce #AgenticAI #EnterpriseAI #DataGovernance",
    },
    {
        "id": "d1206pm", "when": "2026-12-06T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Home robot folds\n1,860 garments",
        "points": [
            ("1,860", "Garments folded in 20\nreal family homes"),
            ("99.8%", "Task time with no remote\nteleoperator in control"),
            ("0", "Hardware failures across\nthe beta fleet"),
            ("20 min", "From opening the box\nto folding laundry"),
        ],
        "body": """A home robot has spent recent months folding laundry in real family homes, not a lab.

On 3 December, robotics startup Sunday published results from the first cohort of its Founding Family Beta, and said it is opening the beta to more households. Its wheeled robot, Memo, focused on one chore: laundry.

The results Sunday reported:
- 20 homes and 121 folding missions over several weeks
- 1,860 garments folded and sorted
- A remote teleoperator was in control for only 0.2% of task time, so 99.8% of task time ran without one
- Zero hardware failures across the fleet
- One AI model ran in every home, with no extra training per house
- Memo could start folding within 20 minutes of a family opening the box
- Families set sorting preferences for more than 20 garment types in an app, and started most tasks by voice

The limits: these are Sunday's own figures. The 99.8% measures time without a remote operator, not folding success, and Sunday has not published a success rate or quality score. Memo is not for sale yet, and there is no price.

What this means for businesses: home and service robots are moving from demos to real deployments. When you evaluate one, ask for task success rates and how often a person has to step in.""",
        "tags": "#Robotics #HomeRobots #PhysicalAI #SundayRobotics #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
