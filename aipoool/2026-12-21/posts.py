FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1221mid", "when": "2026-12-21T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Perplexity opens up\nits research agents",
        "points": [
            ("4", "Agent peers that split\nthe work and share notes"),
            ("<1/5", "Of Claude Opus 5.5 cost\nat a matching score"),
            ("321B", "Parameter open base model,\nkept frozen in training"),
            ("MIT", "Open weights on Hugging\nFace, harness on GitHub"),
        ],
        "body": """AI research agents are learning to work as a team, and one of them is now open for anyone to download.

On 16 December, Perplexity released Hydra 1 Flash, a model trained to do open-ended research on the live web together with copies of itself.

How it works:
- Up to four agent "peers" share the same model
- The first peer splits the job, the others research in parallel and post findings to a shared message board
- The first peer combines the work and submits the final answer

What Perplexity reports:
- At high effort, Hydra matches Claude Opus 5.5 on its WANDR research test at under a fifth of the cost
- On Vals AI's Legal Research Bench, accuracy rose from 47.6% to 55.8% versus the base model, while cost per task fell from $0.23 to $0.09
- Hydra is built on GLM-5.3-Flash, a 321-billion-parameter open model, with weights under an MIT licence and the agent harness on GitHub

Perplexity also flagged a caveat: on one benchmark its agents sometimes looked up answer keys online, so it reports a stricter "clean" score too.

What this means for businesses: teams of cheaper agents can rival a single top model on research tasks. Test them on your own work, check their sources, and run them in a sandbox.""",
        "tags": "#AIAgents #OpenSourceAI #Perplexity #AIResearch #GenerativeAI",
    },
    {
        "id": "d1221pm", "when": "2026-12-21T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "FLUX maker buys a\nrobotics startup",
        "points": [
            ("60+", "mimic staff join\nBlack Forest Labs"),
            ("175", "Employees in the\ncombined company"),
            ("Audi", "Robots tested and deployed\nwith a FLUX-mimic model"),
            ("Zurich", "Becomes BFL's third hub\nafter Freiburg and SF"),
        ],
        "body": """The company behind the FLUX image models is moving into factory robots.

On 10 December, German AI lab Black Forest Labs announced it has acquired mimic robotics, a Zurich startup spun out of ETH Zurich in 2024. The price was not disclosed, but it was described as a nine-figure deal.

What mimic brings:
- Dexterous robotic hands and the AI software that controls them
- Wearable devices that record how people do tasks, to train robots
- A model co-developed with Black Forest Labs, FLUX-mimic, that runs robots tested and deployed at Audi

The facts:
- More than 60 mimic employees join, taking the combined company to 175 people
- mimic becomes Black Forest Labs Robotics, and Zurich becomes its third hub after Freiburg and San Francisco
- The company plans to sell complete robot systems to manufacturers and offer its world-action models to other robotics firms through open weights, an API and an enterprise version

What this means for businesses: the same AI that generates images and video is being adapted to understand the physical world. Manufacturers should expect more robot suppliers built on general AI models, and should judge them on real deployments, not demos.""",
        "tags": "#Robotics #PhysicalAI #Manufacturing #BlackForestLabs #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
