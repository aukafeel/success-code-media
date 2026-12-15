FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1217mid", "when": "2026-12-17T15:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "AI shaped $1 in $4\nspent in Cyber Week",
        "points": [
            ("$77.5B", "AI-influenced online\nspend, of $352.4B total"),
            ("1 in 5", "Shoppers started Cyber\nWeek shopping with AI"),
            ("+27%", "More spent by shoppers\nwho used AI"),
            ("+93%", "Traffic from AI search,\nagents and AI feeds"),
        ],
        "body": """AI has become part of how people shop, and this year's Cyber Week shows it.

Salesforce's shopping data puts global online spending over Cyber Week at a record $352.4 billion. Of that, $77.5 billion was influenced by AI, including retailers' own shopping agents and third-party tools such as ChatGPT. That is nearly one dollar in every four.

The key facts, according to Salesforce:
- One in five shoppers started their Cyber Week shopping with AI
- Shoppers who used AI spent 27% more
- Shoppers who interacted with a brand's own AI agent spent 54% more
- Brands with their own AI agents grew sales 69% faster than those without
- Traffic from AI search engines, personal agents and AI-enabled social feeds grew 93% over the five days
- Non-human traffic made up nearly a third of all visits to brand websites

"AI became a meaningful part of the journey, helping shoppers discover products and compare prices," said Caila Schwartz, head of agentic commerce shopper insights at Salesforce.

What this means for businesses: customers increasingly meet your products through an AI first. Make sure your product data, prices and stock levels are accurate and easy for AI tools to read, and consider whether your own brand needs a shopping assistant.""",
        "tags": "#AIinBusiness #Ecommerce #Retail #AgenticCommerce #AIAgents",
    },
    {
        "id": "d1217pm", "when": "2026-12-17T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "A wheeled humanoid\nthat reaches past 2 m",
        "points": [
            ("52", "Degrees of freedom,\n15 in each hand"),
            ("1.5 m/s", "Top speed on four driven\nand steered wheels"),
            ("40 N", "Fingertip force; senses\nabout 0.49 N of touch"),
            ("2027", "Korean supply starts;\nproduction model in 2028"),
        ],
        "body": """South Korean robotics company WIRobotics has announced ALLEX-02, a wheeled humanoid built to work anywhere from floor level to above two metres high.

The robot pairs a newly designed ALLEX upper body with a wheeled lower body, and will make its public debut at CES 2027 in Las Vegas in January.

The key facts, according to the company:
- 52 degrees of freedom in total, including 7 in each arm and 15 in each hand
- Four independently driven and steered wheels let it move sideways and turn on the spot, at up to 1.5 metres per second
- About 180 cm tall and about 120 kg
- Each hand can hold more than 30 kg with a hook grip and press with up to 40 newtons at the fingertips
- It can sense fingertip forces of about 0.49 newtons without dedicated touch sensors
- Mechanical gravity compensation lets it hold its posture even when the power is off
- Supply in Korea starts in 2027, research platforms come first in the US, and a mass-production model is planned for 2028

What this means for businesses: not every humanoid needs legs. On flat factory, warehouse and retail floors, wheels can be simpler, faster and more stable, while the upper body does the skilled work. Expect more robots built around the job, not around looking human.""",
        "tags": "#Robotics #HumanoidRobots #PhysicalAI #Automation #CES2027",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
