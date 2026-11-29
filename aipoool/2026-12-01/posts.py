FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1201am", "when": "2026-12-01T08:30:00", "kind": "video",
        "tag": "ROBOTICS",
        "title": "Robot dogs check\nCalifornia culverts",
        "points": [
            ("$60K", "Saved on one job, by a\nCaltrans estimate"),
            ("10 min", "Robot operation for a\nfull 3D scan of the pipe"),
            ("300 ft", "Culvert scanned under a\nhighway, 42-inch pipe"),
            ("2", "Spot robots bought so far\nby Caltrans engineers"),
        ],
        "voiceover": [
            "California's road agency is sending robot dogs into tunnels and culverts.",
            "On one job, Caltrans estimates the robot saved more than sixty thousand dollars.",
            "It needed less than ten minutes of operation for a full three D scan.",
            "The robot scanned a three hundred foot pipe under a highway and found a fracture.",
            "Caltrans engineers have bought two Spot robots so far.",
            "outro",
        ],
        "body": """California's road agency is sending robot dogs where people should not have to go.

Caltrans is using Boston Dynamics' Spot robots to inspect drainage culverts, tunnels and other confined spaces, as recent coverage highlighted ahead of the winter storm season.

The key facts, from Boston Dynamics' case study with Caltrans:
- After a highway culvert in northern California split and caused a sinkhole, Spot went into the 300-foot, 42-inch pipe under the road and found a two-foot fracture
- Traffic was stopped for about five minutes during the lidar scan, and the robot needed less than 10 minutes of operation for a complete 3D image
- Caltrans technology coordinator Ken Sutterfield estimates the first job saved upwards of $60,000
- Spot carries a lidar mapping sensor, a 360-degree camera, a long-range radio and lights
- Caltrans has bought a second Spot for the southern part of the state

Senior transportation engineer Aaron Chamberlin said: "A good rule of thumb is that any time you can use one of these robots in a confined space, it's going to save you money."

What this means for businesses: the strongest early case for robots is dangerous, dirty inspection work. Start where a robot removes risk for people and replaces costly access work, then measure the savings per job.""",
        "tags": "#Robotics #BostonDynamics #Infrastructure #Inspection #PhysicalAI",
    },
    {
        "id": "d1201mid", "when": "2026-12-01T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "A search box built\nfor AI agents",
        "points": [
            ("1 click", "Cloudflare dashboard\ntoggle switches it on"),
            ("100K", "Pages crawled per site\nby default"),
            ("Source", "Agents get passages from\nthe site, not answers"),
            ("Dec 1", "Billing for AI Search\nusage begins"),
        ],
        "body": """Websites can now offer a search box made for AI agents, not just for people.

On 25 November, Cloudflare launched Search for Agents. One toggle in the Cloudflare dashboard indexes a site and opens a search endpoint that AI agents can query directly.

How it works:
- The site gets a standard endpoint at /.well-known/search, which agents query with a simple request
- Cloudflare crawls the site from its sitemaps and links, up to 100,000 pages by default, refreshed every 24 hours
- It uses hybrid keyword and vector search
- Results come back as Markdown passages from the site itself, not a generated answer
- Meta tags in each page tell agents where the endpoint is and how to use it
- Bot management, AI Crawl Control and firewall rules still apply

Availability and cost: it is open to all Cloudflare customers, including the Free plan with limits. The Free plan crawls up to 500 pages a day. Billing for AI Search usage begins on 1 December, and the monthly allowance includes 1,000 hybrid search queries before per-query charges apply.

As Cloudflare puts it, the agent already has an AI model and a conversation with the user, and all it needs is the relevant information from your site.

What this means for businesses: AI agents are becoming a real audience for your website. Giving them a clean, controlled way to search your content means they quote your own pages, instead of guessing from scraped copies.""",
        "tags": "#AITools #AIAgents #Cloudflare #AISearch #WebDevelopment",
    },
    {
        "id": "d1201pm", "when": "2026-12-01T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "This AI model runs\nits layers twice",
        "points": [
            ("28 x2", "Core layers run twice\nfor every token"),
            ("200/s", "Tokens per second at\noff-peak times, per Z.ai"),
            ("Vision", "Now reads images, such\nas UI mockups and charts"),
            ("Coding", "Live in GLM Coding Plan,\nAPI coming soon"),
        ],
        "body": """Chinese AI lab Z.ai is betting that a model can think harder by reusing its own layers.

On 23 November, Z.ai released GLM-5.4, its first flagship built on a looped Transformer design.

The key facts:
- A core block of 28 layers runs twice for every token, so the model gets more thinking per token without adding more weights
- It was adapted from an existing GLM-5 base through continued training, not trained from scratch
- The second pass reuses work from the first pass, including the attention index and part of the memory cache, to keep it fast
- Z.ai reports up to 200 tokens per second off-peak and 70 to 80 at peak load
- Unlike the text-only GLM-5.3, it accepts images, such as UI mockups and diagrams

Availability: GLM-5.4 is live in Z.ai's GLM Coding Plan. API access is coming soon, and open weights are planned after further safety work, with no date given.

The limits: Z.ai has not published benchmark scores for the flagship itself. Its test results come from smaller models built the same way, and its claim of intelligence at the level of 2 to 3 trillion parameter models cannot yet be checked independently.

What this means for businesses: model makers are now competing on efficiency, not only size. Wait for independent tests, then compare cost and speed on your own coding tasks before switching.""",
        "tags": "#AIModels #GenerativeAI #LLM #AICoding #ZAI",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
