FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1218mid", "when": "2026-12-18T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Claude Duet: AI that\nworks before you ask",
        "points": [
            ("150+", "Countries at launch,\nwaitlist removed"),
            ("15K+", "Integrations in the\nClaude Marketplace"),
            ("Ask", "Approval needed before\npayments or deletions"),
            ("1/3", "Fewer check-ins than in\nthe research preview"),
        ],
        "body": """The AI assistant that waits for your prompt is giving way to one that starts the work itself.

On 10 December, Anthropic moved Claude Duet out of research preview and opened it in more than 150 countries with no waitlist. Duet is a proactive work agent: it watches your connected email, calendars and chats, and picks up tasks without being asked.

The key facts:
- Available to Claude Pro, Max, Ultra and Team subscribers, with a private beta for Enterprise
- Runs on Claude Opus 5.5 by default, with its own cloud computer and browser that keeps working while you are away
- Sends a morning briefing, flags urgent requests and prepares drafts for your approval
- Draws on more than 15,000 integrations in the Claude Marketplace
- Asks for explicit approval before riskier steps such as a payment or deleting something, and you can take over the browser to sign in
- Checks in about a third less often than during the preview
- Not yet available in the European Economic Area, the UK or Switzerland

What this means for businesses: personal AI agents are arriving through ordinary subscriptions, not big IT projects. Decide now which inboxes, calendars and apps staff may connect, and which actions must always wait for a human yes.""",
        "tags": "#AIAgents #Anthropic #Claude #Productivity #FutureOfWork",
    },
    {
        "id": "d1218pm", "when": "2026-12-18T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "NVIDIA's AI model for\nfast agent decisions",
        "points": [
            ("8B", "Open model that scores\nthe options it is given"),
            ("~18 ms", "Median time per decision\non one NVIDIA GPU"),
            ("98.7%", "SAP invoice decisions\ncorrect in testing"),
            ("72/72", "Sensitive-data cases caught\nin Thoughtworks test"),
        ],
        "body": """Not every step an AI agent takes needs a big, expensive model.

On 15 December, NVIDIA released Nemotron 3.5 Decision, an open 8-billion-parameter "decision model". Instead of writing text, it is given a situation, a question and a set of options, and returns a probability for each option in a single pass.

What it is used for:
- Routing a request to the right model or tool
- Checking an agent's planned action for risks such as prompt injection
- Judging whether retrieved documents are relevant
- Triaging and prioritising messages and tickets

The key facts, as reported by NVIDIA and its partners:
- Median of about 18 milliseconds per decision on one NVIDIA RTX PRO 6000
- SAP: 98.7% of 4,062 held-out invoice-to-pay decisions correct
- Thoughtworks: caught 59 of 66 hidden prompt injections and all 72 sensitive-data cases
- CrowdStrike: 15% relative accuracy gain at about one-fifth of the compute
- Low-confidence answers can be passed to a larger model or a person
- Free on Hugging Face under the permissive OpenMDW licence, and available on AWS, Google Cloud and Microsoft Foundry

What this means for businesses: the cheapest agent is one that uses a small, fast model for routine choices and saves large models, and people, for the hard calls.""",
        "tags": "#AIModels #NVIDIA #AIAgents #OpenSource #GenerativeAI",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
