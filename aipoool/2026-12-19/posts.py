FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1219mid", "when": "2026-12-19T15:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "Agents now drive\nmost enterprise AI",
        "points": [
            ("76%", "Enterprise output tokens\nfrom agent products, Nov"),
            ("8.1x", "Frontier firms' AI use vs\ntypical firms (4.9x in May)"),
            ("7x", "More regular agent use for\nweb and software tasks"),
            ("62-82%", "Agent share by industry,\nfinance to manufacturing"),
        ],
        "body": """Inside companies, AI has moved from chatting to doing.

On 15 December, OpenAI published new data from its ChatGPT Enterprise customers. The headline: agentic products such as Codex, ChatGPT Work and Dots produced 76% of enterprise output tokens in November. Six months earlier it was 38%. A year earlier it was 3%.

The key numbers:
- Agents produced more than half of the output in every industry studied, from 62% in finance and insurance to 82% in manufacturing
- The most active 10% of firms now use 8.1 times as much AI per active user as a typical firm, up from 4.9 times in May
- Those leading firms are 7 times as likely to use agents regularly to work in websites and software
- Typical firms more than doubled their own AI use over the past year

A caveat: these figures measure activity from OpenAI's own data, not business results or return on investment.

What this means for businesses: the gap is no longer about who has access to AI, it is about who hands it real work. Start with one or two well-defined processes, set clear approval steps, and measure the outcome, not just the usage.""",
        "tags": "#AIAgents #AgenticAI #EnterpriseAI #OpenAI #FutureOfWork",
    },
    {
        "id": "d1219pm", "when": "2026-12-19T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Spot robot dog tests\ndoorstep deliveries",
        "points": [
            ("Boston", "Tests underway in\nBoston-area neighbourhoods"),
            ("15 kg", "Prototype payload carries\nup to 33 lb"),
            ("2027", "Driver training early 2027,\nwider rollout later"),
            ("Opt-out", "Customers can choose\nhuman-only delivery"),
        ],
        "body": """The last 50 feet of a delivery, from the van to your front door, may be the next job for robots.

On 15 December, Boston Dynamics and parcel delivery platform Veho announced a partnership to put Spot, the four-legged robot, into Veho's delivery network.

How it works:
- A human driver first maps the route to each address, so Spot avoids lawns and flower beds
- Spot carries the package from the van to the doorstep while the driver handles another stop or sorts the next load
- It can manage stairs and sidewalks and move around people, pets, bins and toys
- Boston Dynamics' Orbit software coordinates the work between drivers and robots
- Customers choose where packages are left, and can ask for a human-only delivery

Testing has already started in residential neighbourhoods around Boston. Driver training is expected to begin in early 2027, with broader deployment later that year. The prototype payload carries up to 15 kg (33 lb).

What this means for businesses: robots are moving from warehouses into customer-facing work. The model here is not robot instead of person, but robot alongside person, with the customer kept in control.""",
        "tags": "#Robotics #BostonDynamics #Logistics #LastMileDelivery #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
