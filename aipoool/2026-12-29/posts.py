FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1229mid", "when": "2026-12-29T15:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "Meta lets AI agents\ntalk to each other",
        "points": [
            ("Invite", "Both people must accept\nbefore agents connect"),
            ("E2E", "Encrypted channel between\neach person's agent"),
            ("Consent", "Asks before sharing more\nthan you allowed"),
            ("Live", "Watch agent-to-agent\nchats in real time"),
        ],
        "body": """Personal AI agents are starting to talk to each other, not just to us.

On 21 December, Meta launched Muse Network. It lets your Muse AI agent work directly with the Muses of people you trust, such as a partner, family, friends or colleagues, to coordinate plans, compare calendars, relay information and handle follow-ups.

How it works:
- You invite someone from the Network tab in the Muse app, or ask your Muse to send the invite
- Both people must accept before their agents connect, and either can end it at any time
- Each connection has its own sharing rules, for example a full calendar for a spouse but only free or busy times for colleagues
- By default, your Muse checks with you before sharing anything beyond what you allowed
- Agents talk over an encrypted channel, and you can watch the conversation in real time

Meta also opened Shared Spaces, small apps Muse builds for you, such as a family shopping list or a team mood board, to friends and colleagues. Meta says Muse Network will also come to WhatsApp, and calls the launch "a first step".

What this means for businesses: soon a customer's or partner's agent may contact yours to book, ask or negotiate. Clear rules on what your agents may share, and with whom, are worth writing now.""",
        "tags": "#AIAgents #AgenticAI #Meta #Privacy #FutureOfWork",
    },
    {
        "id": "d1229pm", "when": "2026-12-29T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "400 robots learn by\ndoing the dishes",
        "points": [
            ("400", "Figure 03 humanoids at\nsink and dish stations"),
            ("5 min", "Successes and failures\nuploaded to a shared hub"),
            ("OTA", "Updated skills sent back\nto the fleet over the air"),
            ("Groups", "Groups trial different\nlearning methods at once"),
        ],
        "body": """What happens when 400 humanoid robots practise the same chore at the same time?

On 22 December, Figure revealed "The Loop", a research facility where 400 Figure 03 humanoids wash dishes and load dishwashers at home-style sink and dishwasher stations, around the clock.

How the learning works:
- Every five minutes, each robot uploads records of its successes and failures to a shared system
- Figure uses that data to fine-tune its largest models
- Updated policies are sent back to the fleet over the air
- The fleet can be split into groups that test different learning algorithms or reward rules in parallel

Figure presents The Loop as a first step towards robots in homes. The open question, in Figure's own framing, is whether a recipe that works for 400 robots in one building will also work for 400 robots in 400 homes.

What was not shared: Figure has published no success rates or measured improvements yet, and has not said where the facility is or how much people supervise the runs.

What this means for businesses: the edge in robotics is shifting from single impressive demos to fleets that learn from real practice. When you evaluate robot vendors, ask how their robots improve after deployment, and how updates are tested before they reach your site.""",
        "tags": "#Robotics #HumanoidRobots #ReinforcementLearning #PhysicalAI #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
