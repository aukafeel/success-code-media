FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1226mid", "when": "2026-12-26T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Mistral opens up its\nnew Mistral 5 models",
        "points": [
            ("1M", "Token context window on\nboth Nano and Flash"),
            ("6.7B", "Active parameters in Nano,\nout of 95B in total"),
            ("24.1B", "Active parameters in Flash,\nout of 422B in total"),
            ("$0.60", "Flash API price per million\noutput tokens"),
        ],
        "body": """Europe's best-known AI lab has started rolling out its next generation of models, and anyone can download them.

On 17 December, Paris-based Mistral AI released Mistral 5 Nano and Mistral 5 Flash, the first two models in its Mistral 5 family. Both are in public preview on Mistral's API and available as open weights.

The facts:
- Both are mixture-of-experts models, which switch on only part of the model for each request
- Nano has 95 billion parameters in total, with 6.7 billion active at a time
- Flash has 422 billion in total, with 24.1 billion active
- Both read text and images and handle a context window of 1 million tokens
- API prices: Nano $0.105 per million input tokens and $0.30 output; Flash $0.21 input and $0.60 output
- They were pretrained with NVIDIA through the Nemotron Coalition, then post-trained by Mistral

Mistral calls them, weight for weight, the best open models ever released. That is the company's own claim, so independent tests are worth watching.

What this means for businesses: open-weight models that you can run on your own infrastructure keep getting more capable and cheaper. For companies with strict data rules, keeping AI in-house is becoming a more realistic option.""",
        "tags": "#AIModels #OpenSource #MistralAI #LLM #GenerativeAI",
    },
    {
        "id": "d1226pm", "when": "2026-12-26T18:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Cohere puts guardrails\non AI coding agents",
        "points": [
            ("Jira", "Agents act on new bugs\nand failed builds"),
            ("Audit", "Every model request goes\nto an exportable log"),
            ("Caps", "Spending limits per\nperson and per team"),
            ("3x+", "Internal use vs Cohere's\nprevious top coding tool"),
        ],
        "body": """Coding agents are moving from individual laptops into company-wide platforms, and control is becoming the selling point.

On 17 December, Toronto-based Cohere launched North Code, an enterprise platform that runs AI coding agents for implementation, code review and maintenance, while engineers still approve and ship the changes.

What it does:
- Takes tasks from Jira, refactors code to repository standards and writes tests
- Runs on a schedule or when a build fails or a new bug is filed
- Reviews pull requests as they open, with an optional security check on each one

The controls:
- Every model request passes through a central layer and lands in an exportable audit log
- Admins choose which models, tools, shell commands and MCP servers each team can use
- Some commands can require human approval, others can be blocked outright
- Budgets can be capped per person and per team
- It works with models from many providers, including Amazon Bedrock, Microsoft Azure and Google Vertex AI

North Code runs on dedicated Cohere infrastructure today, with customer-cloud and on-premises options planned for 2027. Cohere says its own engineers used it more than three times as much as their previous most-used coding tool, measured in weekly tokens.

What this means for businesses: before rolling out AI agents, decide who controls the models, the spending and the final approval.""",
        "tags": "#AIAgents #AICoding #SoftwareDevelopment #AIGovernance #EnterpriseAI",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
