FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1222mid", "when": "2026-12-22T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Gemini Helium: faster\nAI at the same price",
        "points": [
            ("40%+", "Fewer output tokens to match\nHydrogen's top score"),
            ("2x", "Faster coding turns at the\nhighest thinking level"),
            ("$1.50", "Per million input tokens,\n$7.50 per million output"),
            ("1M", "Token context window for\ntext, image, video, audio"),
        ],
        "body": """Google has replaced its main workhorse model just five weeks after launching it.

On 18 December, Google released Gemini Helium, the successor to Gemini 4 Hydrogen, which arrived on 12 November. The headline is efficiency rather than raw power.

What Google says Helium delivers:
- It matches Hydrogen's top intelligence score while using more than 40% fewer output tokens
- Coding turns finish up to twice as fast at the highest thinking level
- Google estimates live coding work costs 20% to 30% less at medium thinking
- It is built for multi-step agent work and is the default model for the new Gemini agent

The price is unchanged from Hydrogen: $1.50 per million input tokens and $7.50 per million output tokens, with a context window of about one million tokens. It is available in the Gemini API, Google AI Studio and the Gemini app.

Two caveats: the performance figures come from Google's own testing, and independent benchmark results so far are mixed. Google's Cloud guide also lists no EU endpoint for Helium yet.

What this means for businesses: the cost of running AI is now falling through efficiency, not just price cuts. Fewer tokens per answer means lower bills for the same work, so it is worth re-testing your own tasks on each new model before switching.""",
        "tags": "#Gemini #Google #AIModels #GenerativeAI #AIAgents",
    },
    {
        "id": "d1222pm", "when": "2026-12-22T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "A car maker's robot\ndog joins the family",
        "points": [
            ("Dec 17", "Brio unveiled at Volcano\nEngine FORCE in Shanghai"),
            ("Doubao", "ByteDance's model powers\nits talk and reasoning"),
            ("8", "Personality types that\nevolve with each family"),
            ("Opt-in", "No memories kept by\ndefault without permission"),
        ],
        "body": """Car makers are turning into robot makers, and the latest one is building a robot dog for the home.

On 17 December, AIROB, the new robotics brand of Chinese automaker Seres, unveiled Brio at ByteDance's Volcano Engine FORCE conference in Shanghai. It is AIROB's first consumer product, launched just three days after the brand itself.

What Brio is:
- A four-legged robot that looks like a dog, with wheels at the ends of its legs
- Two small screens in its head act as expressive eyes, and it holds voice conversations
- It runs ByteDance's Doubao model for understanding and reasoning, with perception and movement handled on the robot
- It has eight personality types that develop over time and differ for each family member
- It can help with schedules and reminders, keep you company on runs, tell bedtime stories and watch over the home

AIROB also set privacy rules: no listening in on casual conversation, no memories kept by default, permission before remembering, no storing of sensitive data such as bank PINs, and full deletion on request. Price, specifications and release date have not been announced.

What this means for businesses: home robots will live or die on trust. Clear, opt-in rules on what a device hears and remembers are becoming part of the product, not just the fine print.""",
        "tags": "#Robotics #ConsumerRobots #PhysicalAI #Privacy #SmartHome",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
