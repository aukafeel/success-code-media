FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1223mid", "when": "2026-12-23T15:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "Chipotle lets AI plan\nhow much to cook",
        "points": [
            ("Prep", "AI sets the quantity to\nprepare per ingredient"),
            ("3", "Inputs: past demand, catering\nand same-day sales"),
            ("Early", "US rollout moved ahead of\nits 2027 schedule"),
            ("New VP", "Graham Ganssle is its first\nVP of AI and Architecture"),
        ],
        "body": """Chipotle is putting AI to work on one of the oldest problems in restaurants: how much food to cook.

On 14 December, the company announced the US national rollout of Cook to Needs, an AI tool that tells kitchen crews how much of each ingredient to prepare, based on expected demand.

How it works:
- It forecasts from past restaurant demand, catering orders and same-day sales
- It gives crews a quantity for each ingredient, without manual data entry
- The aim is less overproduction and waste, while keeping ingredients available

Chipotle says strong pilot results led it to move the rollout ahead of its planned 2027 timeline. Pilot restaurants that used the tool most had higher guest satisfaction scores, fewer complaints and fewer refunds than those that used it least. The company did not publish exact figures for those results, or for waste or cost savings.

It also named Graham Ganssle as its first Vice President of AI and Architecture. Chipotle has more than 4,200 restaurants worldwide.

What this means for businesses: useful AI does not have to be a chatbot. Start with one decision your team makes many times a day, use data you already have, and measure adoption as closely as accuracy. A good forecast only helps if people follow it.""",
        "tags": "#AIinBusiness #Restaurants #Forecasting #Operations #FoodTech",
    },
    {
        "id": "d1223pm", "when": "2026-12-23T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "A robot brain that\nstays on task longer",
        "points": [
            ("~7 min", "Task horizon, up from 39 s\nfor its previous model"),
            ("10,000+", "Test runs across more than\n300 instructions"),
            ("$1.5B+", "Reported new funding at a\n$20.6B valuation"),
            ("Beta", "Partners get early access\nthrough an API"),
        ],
        "body": """Robots are getting better at finishing longer jobs, not just single moves.

On 16 December, Physical Intelligence unveiled π1 (Pi 1), a general-purpose AI model that controls robots made by other companies. The same day, Reuters reported that the San Francisco company had raised more than $1.5 billion at a $20.6 billion valuation, citing a source familiar with the matter.

What the company reports:
- A task horizon of just under 7 minutes, against 39 seconds for its previous model
- More than 10,000 test runs across over 300 instructions
- Demos include unpacking groceries, preparing a meal, putting laundry away and assembling electrical components
- It also worked on FANUC and Dexmate robots it had not seen in training

One detail matters. The task horizon marks the task length where the model gets about halfway on average, measured by how long a skilled human operator would need. It does not mean seven minutes of flawless work. These are the company's own tests, and it says substantial challenges remain.

What this means for businesses: the software that runs a robot is becoming separate from the robot itself. If you are planning automation, ask vendors which AI models their hardware can run, and test on your own tasks before you commit.""",
        "tags": "#Robotics #PhysicalAI #RobotLearning #Automation #Startups",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
