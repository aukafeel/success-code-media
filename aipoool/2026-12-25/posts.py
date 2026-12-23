FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1225mid", "when": "2026-12-25T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Claude Opus 5.6 tops\nan independent index",
        "points": [
            ("65", "Top Artificial Analysis\nIntelligence Index score"),
            ("~10%", "Of Fable 5.2's cost per task\nfor a similar score (AA)"),
            ("$4/$20", "Opus price per million\ntokens, unchanged"),
            ("Free", "Sonnet 5.6 is now the\ndefault on the free plan"),
        ],
        "body": """Anthropic has a new top model, and it costs the same as the last one.

On 21 December, Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6. Anthropic says the biggest gains in Opus 5.6 are in vision, spatial reasoning and computer use, while Sonnet 5.6 is more dependable on high-volume work.

The key facts:
- Independent tester Artificial Analysis ranks Opus 5.6 first on its Intelligence Index, with a score of 65
- At its "xhigh" setting, Opus 5.6 roughly matched Fable 5.2 at maximum effort for about 10% of the cost per task, by Artificial Analysis's count
- Prices are unchanged: $4 per million input tokens and $20 per million output tokens for Opus, $2 and $10 for Sonnet
- Sonnet 5.6 is now the default model on Claude's free plan
- Anthropic delayed the launch to add safeguards for biology, cybersecurity and a narrow slice of AI research, and says these may sometimes block legitimate work

What this means for businesses: top-tier performance keeps getting cheaper. Re-test your important workflows on new models, compare cost per finished task rather than price per token, and check whether safety filters affect your use case before you switch.""",
        "tags": "#AIModels #Claude #Anthropic #GenerativeAI #LLM",
    },
    {
        "id": "d1225pm", "when": "2026-12-25T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Atlas finished 98% of\nHyundai parts jobs",
        "points": [
            ("98%", "Parts sequences completed\nin a factory-style test"),
            ("~20 min", "About one human assist,\nmostly a spoken instruction"),
            ("2x", "Speed increase still needed\nfor real production"),
            ("2028", "Hyundai plan for Atlas on\nsequencing in Georgia"),
        ],
        "body": """A humanoid robot passed a real factory job test, and its maker is honest about what is still missing.

On 16 December, Boston Dynamics shared results from a week-long proof of concept with its Atlas humanoid at Hyundai Motor Group Metaplant America in Georgia. The test ran in an area built to replicate factory conditions, not on the live line.

The job was parts sequencing: moving supplier containers of trim pieces onto dollies in the exact order the assembly line needs them.

The results Boston Dynamics reported:
- Atlas completed 98% of the parts sequences
- People stepped in about once every 20 minutes, mostly with spoken instructions
- Atlas is still too slow for real production and needs to work about twice as fast
- A reasoning model based on Google DeepMind's Gemini plans the work, while faster controllers handle movement and balance

Boston Dynamics says Atlas will be ready for real production in 2027, and Hyundai plans to use it for sequencing in Georgia from 2028.

What this means for businesses: humanoid pilots are moving from demos to measured trials. When you evaluate one, ask for completion rate, how often a person must step in, and speed versus your current process.""",
        "tags": "#Robotics #HumanoidRobots #Manufacturing #Automation #BostonDynamics",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
