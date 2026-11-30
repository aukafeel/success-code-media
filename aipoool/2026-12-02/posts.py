FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1202am", "when": "2026-12-02T08:30:00", "kind": "video",
        "tag": "ROBOTICS",
        "title": "Samsung's first\nhumanoid nears debut",
        "points": [
            ("90 min", "Private robot demo for\nSamsung's board, 26 Nov"),
            ("Jan", "Planned first showing at\nCES 2027 in Las Vegas"),
            ("99.99%", "Success rate factories need,\nsays Samsung's robot lead"),
            ("2030", "Samsung's goal for AI-run\nautonomous factories"),
        ],
        "voiceover": [
            "Samsung is getting ready to show its first humanoid robot.",
            "Its board watched a ninety-minute private demo on November twenty-sixth.",
            "The robot is planned to appear at C.E.S. in Las Vegas in January.",
            "Samsung's robotics lab head says factories need a ninety-nine point nine nine percent success rate.",
            "The bigger goal is A.I.-driven autonomous factories by twenty thirty.",
            "outro",
        ],
        "body": """Samsung is preparing to show its first humanoid robot, and it is built for factory work, not for dance videos.

On 29 November, Reuters and Korean outlet MoneyToday reported that Samsung's new Robotics eXperience (RX) unit gave the company's board a private demonstration of its humanoid prototype on 26 November.

The key facts reported:
- The demo at Samsung's Seoul R&D campus lasted about 90 minutes and covered full-body control and picking up and handling objects with arms and hands
- Samsung plans to unveil the robot at CES 2027 in Las Vegas in January
- It is designed for precision tasks on manufacturing floors
- Its hands use ultra-precision machining and assembly know-how from making hinges for Galaxy foldable phones
- The RX unit was set up in July and reports to co-CEO TM Roh
- Samsung aims to turn its production sites into AI-driven autonomous factories by 2030

The bar is high. Kris Hauser, head of the RX robotics lab, said in September that a factory owner would still laugh at a 99% success rate, because deployment needs 99.99%.

Reuters cited a person familiar with the matter. Samsung declined to comment.

What this means for businesses: the humanoid race is moving from demos to reliability. When you assess any robot, ask for its success rate on your exact task, not its best video.""",
        "tags": "#Robotics #HumanoidRobots #Samsung #Manufacturing #PhysicalAI",
    },
    {
        "id": "d1202mid", "when": "2026-12-02T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "A 30B model beats\na 120B rival",
        "points": [
            ("30B", "Total size, with about 3B\nactive per token"),
            ("60.1", "Average on 25 benchmarks,\nvs 56.2 for Nemotron 3 Super"),
            ("73.5", "BrowseComp web research\nscore, vs 36.1 for Super"),
            ("Dec", "On-premises version details\ndue early to mid December"),
        ],
        "body": """Smaller models are getting better at research work than much larger ones.

On 25 November, Tokyo-based Sakana AI launched Namazu Small, a reasoning model built for web research, long documents and answers grounded in evidence.

The key facts:
- 30 billion parameters in total, with about 3 billion active per token
- Built on NVIDIA's Nemotron 3 Nano with Sakana's own continued pretraining and post-training
- Average score of 60.1 across 25 benchmarks, ahead of NVIDIA's 120B Nemotron 3 Super at 56.2
- BrowseComp, a web research test: 73.5, against 36.1 for Nemotron 3 Super
- Strong on long-document reading and grounding, including Japanese-language tests
- Supported by Japan's METI and NEDO through the GENIAC programme
- Details of an on-premises version are due in early to mid December

The limits: the scores are Sakana's own. The model is weak on facts it must recall from memory, scoring 6.8 on SimpleQA Verified against 18.1 for Nemotron 3 Super, so it is designed to look things up rather than answer from memory.

What this means for businesses: for search, document Q&A and work over internal knowledge bases, a small model that can run on your own servers may be enough. Match the model to the job, and test it on your own documents.""",
        "tags": "#AIModels #SakanaAI #SmallLanguageModels #LLM #EnterpriseAI",
    },
    {
        "id": "d1202pm", "when": "2026-12-02T18:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "AI agent firm Sierra\nnow valued at $30B",
        "points": [
            ("$30B", "Valuation, about double\nits May 2026 round"),
            ("$1.75B", "Series F led by Greenoaks\nand Lightspeed"),
            ("$400M+", "Annual recurring revenue,\nreported by Sierra"),
            ("~50%", "Of Fortune 50 companies\nare Sierra customers"),
        ],
        "body": """Customer service AI agents are now one of the biggest bets in enterprise software.

On 23 November, Sierra, the AI agent company led by Bret Taylor and Clay Bavor, announced a $1.75 billion Series F at a $30 billion valuation.

The key facts:
- The round was led by Greenoaks and Lightspeed, with Benchmark, Sequoia, GV and Tiger Global also investing
- The valuation is about double the one from its $950 million round in May
- Sierra says its annual recurring revenue has passed $400 million
- According to TechCrunch, it serves almost half of the Fortune 50
- Named customers include JPMorganChase, Wells Fargo and Singtel
- The money will go into its technology and into sales teams for enterprise deals

Sierra builds AI agents that handle customer service by chat and voice. Taylor and Bavor wrote that AI agents will become the digital front door for every company.

What this means for businesses: investors are betting that customer experience is where AI agents pay off first. If you run a support team, start mapping which requests an agent could resolve end to end, and which must stay with people.""",
        "tags": "#AIAgents #CustomerExperience #Startups #VentureCapital #EnterpriseAI",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
