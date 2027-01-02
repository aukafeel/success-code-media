FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d0104mid", "when": "2027-01-04T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Grok 5 enters beta\nfor engineering work",
        "points": [
            ("1.8T", "Parameters, says the\ncompany (Grok 4.7: 2.1T)"),
            ("60", "Launch-post Intelligence\nIndex (Opus 5.6: 65)"),
            ("50%", "API discount during\nthe closed beta"),
            ("$2/$6", "List price per million\ninput/output tokens"),
        ],
        "body": """Grok 5 is here, but only for a limited group for now.

On 31 December, SpaceX Super Intelligence, the company formerly known as xAI, released Grok 5 as a closed beta. It calls it a frontier model for coding, engineering and knowledge work.

What we know:
- 1.8 trillion parameters, according to the company, down from 2.1 trillion for Grok 4.7
- A "looped transformer" design that runs tokens through the same layers more than once
- Text and image input, with a 576,000-token context window today and a 1 million token version planned
- List price of $2 per million input tokens and $6 per million output tokens, with 50% off during the beta
- Access by application, with API use limited to selected enterprise teams

The launch post scores Grok 5 at 60 on the Artificial Analysis Intelligence Index, up from 34 for Grok 4.7, but behind Claude Opus 5.6 at 65. The strongest engineering claims rest on the company's own internal tests, and the full model card has not yet been published.

What this means for businesses: the frontier race now has another serious option, especially for engineering-heavy work. Before switching, test it on your own tasks and watch the price jump on very long prompts.""",
        "tags": "#AIModels #Grok #GenerativeAI #LLM #AItools",
    },
    {
        "id": "d0104pm", "when": "2027-01-04T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Tesla unveils\nOptimus Gen 3",
        "points": [
            ("Gen 3", "Third-generation humanoid\nshown on 31 December"),
            ("Auto", "Tesla: no teleop, runs on\nonboard cameras and AI"),
            ("Fremont", "Early production is under\nway in California"),
            ("Texas", "Second, larger Optimus\nplant under construction"),
        ],
        "body": """Tesla has shown the third generation of its Optimus humanoid robot.

On 31 December, Tesla posted videos on X of Optimus Gen 3 robots moving around a training facility and playing football. Tesla said: "Everything you see is autonomous & no teleop, running fully based on the cameras & the AI compute on the bot itself."

Key facts:
- Tesla has previously described Gen 3 as its first Optimus design intended for mass production
- An Optimus engineer said the robots were trained first in controlled settings, then outdoors on uneven ground, bumps and mud
- Tesla also showed "Optimus Academy", where robots practise tasks such as picking up dropped objects and moving items from shelves into trays
- Early production is under way at Tesla's Fremont factory in California, with a larger plant in Texas still being built

What has not been shared: a price, confirmed production volumes or a delivery schedule. A short video also cannot show how reliably a robot performs over long shifts.

What this means for businesses: humanoid robots are moving from prototypes towards production lines. The real test will be uptime, safety and cost per task in real workplaces, so watch for pilot results rather than demo videos.""",
        "tags": "#Robotics #HumanoidRobots #Tesla #PhysicalAI #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
