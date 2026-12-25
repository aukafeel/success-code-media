FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1227mid", "when": "2026-12-27T15:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "SAP moves to buy AI\nplanner Pigment",
        "points": [
            ("$3B", "Reported price, per CNBC\nand the FT (about €3bn)"),
            ("2019", "Pigment founded in Paris\nby its two co-CEOs"),
            ("$100M+", "Annual recurring revenue\nPigment reported in Oct"),
            ("H1 2027", "Expected close, pending\nworks council + regulators"),
        ],
        "body": """One of Europe's biggest software companies is betting on AI agents for business planning.

On 22 December, SAP announced exclusive talks to acquire Pigment, a Paris-based AI planning platform. SAP did not disclose terms. CNBC reports a price of about $3 billion and the Financial Times about €3 billion, which would make it SAP's largest deal since it bought Qualtrics for $8 billion in 2018.

The key facts:
- Pigment was founded in 2019 by Éléonore Crespo and Romain Niccoli, who run it as co-CEOs and will stay on
- Its software puts budgets, forecasts, sales targets and hiring plans into one shared model, with AI agents doing much of the modelling
- Customers named by SAP include Unilever, Siemens, Uber and Anthropic
- Pigment was valued at $2.3 billion in October and said it had more than $100 million in annual recurring revenue
- The deal needs consultation with Pigment's French works council and regulatory approval, and is expected to close in the first half of 2027

SAP plans to make Pigment its main planning platform and connect it to its Joule AI assistant. SAP CEO Christian Klein said the move means "leapfrogging traditional enterprise planning."

What this means for businesses: planning is shifting from spreadsheets updated once a quarter to AI agents working on live data. If your forecasts still live in disconnected files, now is a good time to clean up the data those agents will depend on.""",
        "tags": "#AIinBusiness #SAP #EnterpriseAI #AIAgents #FinanceTransformation",
    },
    {
        "id": "d1227pm", "when": "2026-12-27T18:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Amazon opens its store\nto an outside AI agent",
        "points": [
            ("Browse", "Instinct can recommend\nproducts from Amazon"),
            ("Alexa", "Checkout hands over to\nAlexa for Shopping"),
            ("MCP", "Runs on Amazon's Shopping\nModel Context Protocol"),
            ("US", "Via iMessage and RCS, no\naccount linking needed"),
        ],
        "body": """Amazon has let an outside AI shopping agent into its store, on Amazon's own terms.

On 21 December, Amazon and Instinct, a personal AI assistant, launched a partnership that lets Instinct recommend products from Amazon's catalogue of hundreds of millions of items. Financial terms were not disclosed.

How it works:
- Instinct users in the US chat through iMessage or RCS, with no setup or account linking required
- When a conversation turns to shopping, Instinct can suggest Amazon products based on what it knows about the user
- Instinct cannot complete the purchase. For checkout, users follow a link to Alexa for Shopping in the Amazon app or website
- The two systems talk agent to agent through Amazon's Shopping Model Context Protocol (MCP)

The contrast is notable. In September, Amazon blocked Meta's Muse agent from its store, and the two companies have not reached a deal. Amazon appears open to outside agents only when the final purchase stays with Amazon.

Instinct founder Noah Shinn said: "Our job isn't to sell people more things—it's to help them find the right things."

What this means for businesses: AI agents are becoming a new storefront. Retailers will need to decide which agents can read their catalogue, what those agents are allowed to do, and where the customer relationship and checkout stay.""",
        "tags": "#AIAgents #AgenticCommerce #Ecommerce #Retail #Amazon",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
