FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1204am", "when": "2026-12-04T08:30:00", "kind": "video",
        "tag": "ROBOTICS",
        "title": "One AI brain for\nhousehold chores",
        "points": [
            ("35B", "Parameters in Embo's\nCortex robot model"),
            ("40+", "Household skills in\none single model"),
            ("30 Hz", "Runs in the cloud and\nupdates 30 times a second"),
            ("24%", "Success taking a bowl\nout of the dishwasher"),
        ],
        "voiceover": [
            "Robotics startup Embo has unveiled Cortex, one A.I. brain for household chores.",
            "Cortex is a thirty-five billion parameter model that controls a humanoid's whole body.",
            "It combines more than forty household skills in a single model.",
            "It runs in the cloud, sending new movements thirty times a second.",
            "But taking a bowl out of the dishwasher still succeeds only twenty-four percent of the time.",
            "outro",
        ],
        "body": """Robotics startup Embo has unveiled Cortex, a single AI model that controls a humanoid's body to do household chores.

Embo announced Cortex on 30 November and calls it the largest humanoid brain developed so far.

The key facts Embo shared:
- 35 billion parameters in one dense transformer model
- More than 40 skills, including opening cabinets, pulling out dishwasher racks, handling towels and moving between rooms
- Multi-step routines lasting several minutes, such as taking a bowl from the dishwasher and putting it away
- It runs in the cloud at 30 Hz, turning camera and sensor data straight into movements, while a separate onboard controller keeps the robot balanced
- It recovers from disruptions, such as retrying a missed grasp or picking up a bottle it dropped
- Pretrained on internet video, then post-trained on data from Embo's own robot fleet

The results are mixed, and Embo published them. Placing a bowl on a desk reached 781 completions an hour with 100% success. Taking a bowl out of the dishwasher succeeded only 24% of the time, and picking a bottle out of the fridge 56%. All figures come from Embo's own demos and have not been independently verified.

What this means for businesses: one general model that learns many tasks is where robotics is heading, but reliability varies widely by task. Judge any robot on its success rate for your specific job.""",
        "tags": "#Robotics #HumanoidRobots #PhysicalAI #SmartHome #Embo",
    },
    {
        "id": "d1204mid", "when": "2026-12-04T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Amazon releases its\nfirst open AI model",
        "points": [
            ("1.1T", "Total parameters, about\n55B active per token"),
            ("1M", "Token context window,\nup to 128K output"),
            ("400+", "Output tokens a second\non AWS Trainium3"),
            ("$1/$3", "Per million input and\noutput tokens on Bedrock"),
        ],
        "body": """Amazon has released its first in-house open-weight AI model, aimed at coding and AI agents.

On 1 December, at AWS re:Invent in Las Vegas, Amazon unveiled Ergo, built for agentic coding and professional work.

The key facts:
- A mixture-of-experts model with 1.1 trillion total parameters and about 55 billion active per token
- A 1 million token context window and up to 128,000 output tokens
- More than 400 output tokens per second on Amazon Bedrock, running on AWS Trainium3 chips
- Bedrock pricing of $1 per million input tokens and $3 per million output tokens
- Weights on Hugging Face under the Amazon Ergo Open-Weights License, which allows commercial use and fine-tuning, subject to Amazon's acceptable use policy
- Supported in SGLang and vLLM, and Amazon says it works with coding tools such as Claude Code, Codex and Kiro

Amazon's Ron Diamant told Reuters the company "decided to plug that hole" in the market for an open-weight model from a major American company.

The limits: benchmark figures are Amazon's own, and Ergo does not lead every test. Moonshot AI's Kimi K3.1 Pro scores higher on several coding benchmarks in Amazon's own comparison.

What this means for businesses: open-weight models from large US providers give more options to run AI on your own infrastructure. Compare cost and quality on your own tasks before switching.""",
        "tags": "#AIModels #OpenSource #AWS #AICoding #LLM",
    },
    {
        "id": "d1204pm", "when": "2026-12-04T18:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Akamai wants to find\nevery AI agent",
        "points": [
            ("4", "Agent platforms covered:\nAWS, Microsoft, Google, SF"),
            ("Access", "Flags agents with more\naccess than they need"),
            ("Block", "Spots successful attacks\nand lets teams stop them"),
            ("Q1 2027", "When Agent Security goes\non sale"),
        ],
        "body": """AI agents are multiplying inside companies, and security teams often cannot see all of them.

On 1 December, Akamai launched Agent Security, a product to discover, govern and protect the AI agents a company builds or its employees use.

How it works:
- It finds agents on AWS, Microsoft, Google and Salesforce platforms, plus agents developers build outside them
- It maps what each agent can reach and flags agents with more access than they need
- It identifies successful attacks on agents and lets security teams block them
- Akamai says it connects in minutes, with no changes to the agents themselves
- It works with Akamai Workforce Protector, formerly LayerX, which finds approved and unapproved AI tools employees use and controls what data they share

Akamai's argument is that the controls built into AWS Bedrock, Microsoft Foundry and Google Vertex AI only govern their own agents, leaving gaps between platforms.

"Enterprises should not need a different security tool for every agent platform and every kind of agent they build or use," said Mani Sundaram, who leads Akamai's Security Technology Group.

Agent Security will be available to buy in the first quarter of 2027.

What this means for businesses: before scaling AI agents, list every agent you run, who owns it and what it can access. Agents with broad permissions are a new target for attackers.""",
        "tags": "#AIAgents #CyberSecurity #Akamai #AgenticAI #EnterpriseAI",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
