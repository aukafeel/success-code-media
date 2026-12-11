FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1213mid", "when": "2026-12-13T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Google's Gemini agent\ngets AI coworkers",
        "points": [
            ("Global", "Gemini agent now rolling\nout to businesses"),
            ("Minis", "AI coworker agents built\nfrom a simple prompt"),
            ("3", "Model families: Gemini,\nClaude and OpenAI"),
            ("20+", "Partner integrations incl.\nAtlassian, Box, GitHub"),
        ],
        "body": """Google wants every employee to have AI coworkers inside Workspace.

On 9 December, Google began rolling out its Gemini agent for business globally, on web and mobile. You give it a goal rather than step-by-step prompts, and it works in the cloud across Gmail, Docs, Sheets, Drive and Chat, plus tools such as Microsoft 365, Salesforce and Slack.

The key facts:
- New "minis" are specialised coworker agents you create from a plain-language prompt, for recurring work such as customer onboarding or weekly pipeline reports
- Personal minis launch first; team minis, with their own Workspace accounts, are coming
- Gmail and Chat are where you hand work over and approve external actions before anything is sent
- Admins can choose Gemini 4 models or opt in to Anthropic's Claude Opus 5.5 and Sonnet 5.5, with OpenAI models entering preview
- More than 20 partner integrations, including Atlassian, Box and GitHub
- A new admin console gives IT one place to manage agents, models and spend
- Rollout starts with Business Starter, Standard and Plus plans, expanding over the coming weeks

What this means for businesses: agents are becoming part of everyday office software, not a separate project. Decide early which tasks agents may handle, who approves their actions, and which models your data may reach.""",
        "tags": "#AIAgents #GoogleWorkspace #Gemini #AgenticAI #FutureOfWork",
    },
    {
        "id": "d1213pm", "when": "2026-12-13T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Slip Robotics raises\n$60M for loading bots",
        "points": [
            ("$60M", "Series C led by\nEvent Horizon Capital"),
            ("5 min", "To load a trailer, vs\nabout 45 with forklifts"),
            ("1.7B lb", "Freight moved in\nproduction since 2023"),
            ("20,000", "Pounds placed in one\nmove on a flatbed"),
        ],
        "body": """Loading a truck is one of the slowest, most manual jobs in logistics, and robots are starting to take it over.

On 10 December, Atlanta-based Slip Robotics announced a $60 million Series C led by Event Horizon Capital, bringing its total funding to $105 million.

Slip's autonomous robots work with load-specific carriers, so a whole trailer can be loaded or unloaded at once instead of pallet by pallet with a forklift.

The key facts, as reported by the company:
- A trailer that takes about 45 minutes with forklifts loads in about 5 minutes
- Flatbed loads of up to 20,000 pounds are placed in one move
- More than 1.7 billion pounds of freight moved in production since 2023
- Hundreds of units deployed across the US and Mexico
- Customers include John Deere, GE Appliances, Nissan and Valeo
- Sold as robots-as-a-service, with no Wi-Fi, dock changes or warehouse software integration needed
- The money will expand production, sales and support, and extend the system to more heavy loads

What this means for businesses: automation is reaching the loading dock, one of the biggest bottlenecks in the supply chain. If trucks wait at your docks, measure your loading times and ask whether a pay-as-you-go robot service could cut them.""",
        "tags": "#Robotics #Logistics #SupplyChain #Automation #Warehousing",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
