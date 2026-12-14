FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1216mid", "when": "2026-12-16T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "Search built for AI\nagents hits $7B",
        "points": [
            ("$500M", "Series D led by\nMenlo Ventures"),
            ("$7B", "Valuation, up from $2.2B\nseven months earlier"),
            ("$100M+", "Annual recurring\nrevenue reported"),
            ("AWS", "Customers include AWS,\nCognition and Vercel"),
        ],
        "body": """AI agents need their own search engine, and investors are paying billions for it.

On 9 December, Exa announced a $500 million Series D led by Menlo Ventures, valuing the company at $7 billion. TCV, Tiger Global, Sapphire Ventures and Evantic Capital also took part.

Exa crawls and indexes the web, organises pages by meaning, and returns clean, compact content that AI agents can use directly, instead of a page of links built for people.

The key facts:
- The valuation more than tripled from $2.2 billion at its $250 million Series C, seven months earlier
- Annual recurring revenue is above $100 million, as reported
- Customers include Amazon Web Services, Cognition, Vercel, Mercor and Legora
- Specialist data now covers areas such as flights, financial documents, weather and live sports scores
- The money will push Exa beyond web search into a wider "information engine" for agents, including non-text and real-world data
- Founded in 2021 by Will Bryk and Jeffrey Wang

What this means for businesses: as more research and buying is done by AI agents, being found by machines matters as much as ranking on Google. Keep your public information accurate, structured and easy for agents to read.""",
        "tags": "#AITools #AIAgents #AISearch #Startups #GenerativeAI",
    },
    {
        "id": "d1216pm", "when": "2026-12-16T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Robots learn from\nhuman hands: $1.4B",
        "points": [
            ("$126M", "Series C led by\nLightspeed"),
            ("$1.4B", "Valuation, about two\nmonths after Series B"),
            ("$100M+", "Annualised run-rate\nrevenue, says Mecka"),
            ("$300M", "Run-rate target the company\nset for year-end"),
        ],
        "body": """The race to build useful robots is now a race for data, and the companies supplying it are becoming unicorns.

On 8 December, New York startup Mecka announced a $126 million Series C led by Lightspeed Venture Partners, at a $1.4 billion valuation. It came about two months after a $60 million Series B led by Sequoia.

Language models learned from the internet, but there is no internet of physical movement. Mecka fills that gap: contributors wear tactile gloves and body sensors and record first-person video while doing everyday tasks, capturing motion, force and touch. Mecka turns these recordings into training data for robot AI models.

The key facts:
- Annualised run-rate revenue above $100 million, according to the company
- It says it is on track for $300 million by year-end
- Earlier backers include Sequoia, NVIDIA and Microsoft
- Customers are AI labs, robotics companies and large tech firms
- The money will expand its robotics data and evaluation products

What this means for businesses: robots will increasingly learn tasks by watching people, so the bottleneck is shifting from hardware to data. Companies with skilled manual work should expect robot vendors to ask for demonstration data, and decide early who owns it.""",
        "tags": "#Robotics #PhysicalAI #TrainingData #Startups #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
