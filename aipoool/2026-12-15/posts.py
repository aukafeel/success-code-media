FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1215mid", "when": "2026-12-15T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "An AI employee just\nraised $100 million",
        "points": [
            ("$100M", "Series B led by\nDST Global"),
            ("$2B", "Valuation, about 10\nmonths after launch"),
            ("$50M", "Annual recurring revenue,\nas reported by Viktor"),
            ("80,000+", "Teams have signed up,\nper the company"),
        ],
        "body": """The "AI employee" is becoming a real product category, and investors are paying for it.

On 7 December, Viktor announced a $100 million Series B at a $2 billion valuation, led by DST Global, with new investors including Accel and Balderton. The product launched in February, and the company raised a $75 million Series A in May.

Viktor lives inside a team's Slack or Microsoft Teams as an always-on digital colleague. It pulls data from connected apps, builds reports, creates files and can even write code.

The key facts, as reported by the company:
- $50 million in annual recurring revenue
- More than 80,000 teams have signed up
- Customers have built nearly 30,000 internal tools with it
- A team of just over 50 people, with Viktor writing the company's own code changes
- New "Viktor Jobs" lets a team set one goal, such as selling out a launch event, and Viktor plans and works on it for weeks
- It asks for approval before irreversible steps, such as spending money or sending anything outside the company

What this means for businesses: AI is moving from answering questions to owning outcomes. Before giving an agent a goal, decide what it can access, what it can spend, and which actions always need a human yes.""",
        "tags": "#AIAgents #AgenticAI #FutureOfWork #Productivity #Startups",
    },
    {
        "id": "d1215pm", "when": "2026-12-15T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "A $1B bet on cleaner\nAI training data",
        "points": [
            ("$100M", "Series B co-led by\nBain Capital Ventures, NEA"),
            ("$1B", "Valuation, as reported\nby Reuters"),
            ("$30M+", "Annual recurring revenue,\nup from under $3M"),
            ("10-150x", "Less training compute,\nthe company claims"),
        ],
        "body": """The next edge in AI may come from better data, not bigger computers.

On 7 December, DatologyAI raised a $100 million Series B at a $1 billion valuation, as reported by Reuters. The round was co-led by Bain Capital Ventures and NEA, with Battery Ventures and HRT Ventures joining.

DatologyAI's software selects, cleans, de-duplicates and improves training data before a model ever sees it. It runs inside a customer's own cloud or servers, so the data stays private.

The key facts:
- Annual recurring revenue is above $30 million, up from just under $3 million at the start of 2026, according to CEO Ari Morcos
- The company claims its methods can cut the compute needed to train a model by 10 to 150 times, depending on the case
- Customers include Thomson Reuters, which trained its Thomson-1 legal model on DatologyAI-curated data, and Hudson River Trading
- Two unnamed "Magnificent Seven" tech giants are also customers
- Founded in 2023 by former Meta and DeepMind researchers, with about 75 staff
- The money will fund more compute, hiring, and expansion into video, audio and robotics data

What this means for businesses: if you plan to build or fine-tune your own model, the quality of your data matters as much as the model you choose. Clean, well-organised data is the cheapest performance boost available.""",
        "tags": "#AIModels #TrainingData #GenerativeAI #DataQuality #Startups",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
