FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d0101mid", "when": "2027-01-01T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Moonshot's new Kimi\nmodel cuts AI costs",
        "points": [
            ("1M", "Token context window,\nreads images and video"),
            ("$0.30", "Per million input tokens\nin the API"),
            ("$1.20", "Per million output\ntokens in the API"),
            ("43", "Artificial Analysis\nIntelligence Index score"),
        ],
        "body": """China's Moonshot AI has launched a smaller, cheaper model built for everyday work.

On 22 December, Moonshot released Kimi K3.2 Flash, its first small "Flash" model. It is aimed at summarising, document processing, extracting information, classification, small agent tasks and light coding.

The key facts:
- A 1 million token context window, with image and video input
- API pricing of $0.30 per million input tokens and $1.20 per million output tokens
- Rolling out in the Kimi apps, Kimi Work and Kimi Code, with open weights promised in the coming weeks
- Optimised for Chinese chips, including Huawei Ascend
- A score of 43 on the Artificial Analysis Intelligence Index, level with Moonshot's larger K3.1 Pro

The catch: Artificial Analysis found it very wordy, using about 277,000 output tokens per test task against a median of about 80,000. Moonshot itself says K3.1 Pro is still stronger on harder tasks.

What this means for businesses: a low price per token does not always mean a low bill. For high-volume jobs such as sorting documents or extracting data, test a model like this on your own tasks and measure the total cost per finished job, not just the price list.""",
        "tags": "#AIModels #GenerativeAI #LLM #MoonshotAI #AICosts",
    },
    {
        "id": "d0101pm", "when": "2027-01-01T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "100th AI weeding robot\nheads to the fields",
        "points": [
            ("100th", "Maverick robot now\nin production"),
            ("2 mm", "Weeding accuracy in\nthe crop row"),
            ("~2 ha", "Covered per day,\nworking day and night"),
            ("5", "European countries\nusing the robots"),
        ],
        "body": """A Dutch robot that removes weeds without chemicals has reached a milestone.

On 22 December, Odd.Bot announced that its 100th Maverick weeding robot has gone into production, alongside working capital financing of several million euros from Rabobank.

How the Maverick works:
- AI and precision cameras scan the crop row to tell weeds from crops
- Weeding arms remove the weeds mechanically, with accuracy of up to 2 mm
- It covers about two hectares a day and can work day and night
- No herbicides are needed

The robots are already working in five European countries, and the company says it has been sold out for the past two years. Odd.Bot, founded in 2018, is also changing leadership: founder Martijn Lukaart has handed day-to-day management to a new executive board.

"With the 100th robot and this funding, we are taking the step from start-up to scale-up," said board member Wouter Stevens.

What this means for businesses: farming is one of the clearest early markets for AI robots, because hand weeding is slow, costly and hard to staff. Robots that do one job well, reliably and at scale, are often where automation pays off first.""",
        "tags": "#Robotics #AgTech #PrecisionAgriculture #Automation #Sustainability",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
