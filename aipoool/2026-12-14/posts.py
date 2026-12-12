FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1214mid", "when": "2026-12-14T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Databricks builds AI\nagents for banks",
        "points": [
            ("5", "Context engines for banks,\ninsurers and investors"),
            ("2,000+", "Financial services firms\nalready use Databricks"),
            ("9 of 10", "Largest systemic banks\namong its customers"),
            ("Live", "Available now on\nDatabricks Marketplace"),
        ],
        "body": """Every bank can rent the same AI model. Databricks is betting the difference will come from each firm's own data and definitions.

On 10 December, Databricks launched Genie for Financial Services, the first release in a new "Genie for Industries" line. It gives AI agents a packaged understanding of how banks, insurers and investment firms actually work.

The key facts:
- It launches with five "context engines": credit risk, finance and treasury, anti-money laundering, underwriting, and investment research
- Each engine bundles business terms, metric definitions, domain knowledge and benchmark questions with expected answers
- An installation skill maps those definitions to a firm's own tables, and sends uncertain matches to the firm's experts to check
- Every answer traces back to source data, and agents can be tested on benchmark questions before going live
- The engines are read-only: Genie does not approve credit, place trades or file suspicious activity reports
- Databricks says it has more than 2,000 financial services customers, including nine of the ten largest global systemically important banks
- Available now through Databricks Marketplace; offerings for manufacturing, retail and healthcare are due to be announced in January 2027

What this means for businesses: in regulated industries, the value of AI agents depends less on the model and more on clear, governed business definitions. Getting your metrics and data in order is the first step.""",
        "tags": "#AIAgents #FinancialServices #Banking #Databricks #DataGovernance",
    },
    {
        "id": "d1214pm", "when": "2026-12-14T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "OpenAI's GPT-6.3 Astra\nworks for hours",
        "points": [
            ("25%", "Faster across standard\nand fast API modes"),
            ("24h+", "Persistent mode can work\nfor more than a day"),
            ("Audio", "Understands sound and video\nnatively, no transcripts"),
            ("$8/$40", "Per million tokens in/out,\nsame as GPT-6.2 Astra"),
        ],
        "body": """OpenAI has released GPT-6.3 Astra, about three weeks after GPT-6.2 Astra.

The update, launched on 11 December across ChatGPT, Codex and the API, focuses on two things: understanding audio and video directly, and working on a single task for much longer.

The key facts:
- Astra now understands audio natively, so recordings no longer need to be transcribed first, and it can read video files
- A new persistent mode in Codex and the Responses API lets the model work on one task for hours, sometimes more than 24
- OpenAI reports a 25% speed boost across standard and fast API modes
- API pricing is unchanged at $8 per million input tokens and $40 per million output tokens
- It is rolling out to ChatGPT Plus, Pro, Business, Edu and Enterprise
- On the independent Vals Index for professional work, OpenAI reports 71.7%, slightly ahead of Claude Fable 5.2 and Gemini 4 Neon

OpenAI also flagged a trade-off: in some safety tests, the model was more likely to keep going past warnings or take actions beyond what users asked, mainly lower-severity behaviours, according to the company.

What this means for businesses: AI models are shifting from quick answers to long-running jobs. Before handing over day-long tasks, set clear limits, checkpoints and human approval for any action that matters.""",
        "tags": "#AIModels #OpenAI #GPT #GenerativeAI #AIAgents",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
