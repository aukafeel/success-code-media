FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1224mid", "when": "2026-12-24T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "ChatGPT voice can\nnow see as it talks",
        "points": [
            ("Video", "Sees your camera or shared\nscreen while you talk"),
            ("Default", "Voice model for Plus, Pro,\nBusiness and Enterprise"),
            ("40", "API voices, after 10\nnew ones were added"),
            ("4 of 5", "Voice benchmarks where it\nscored highest (OpenAI)"),
        ],
        "body": """ChatGPT's voice mode can now look while it listens.

On 18 December, OpenAI released GPT-Live-1.2, a voice model that can listen, speak and see at the same time. During a voice conversation it can follow live camera video or a shared screen, then answer questions, give step-by-step guidance or translate written text.

What OpenAI announced:
- GPT-Live-1.2 is the default voice model for Plus, Pro, Business and Enterprise users
- Live video and screen sharing are available on iOS and Android for those plans
- Free and Go users get a lighter version, GPT-Live-1.2 Quip
- Developers can use it in the API with full-duplex video, plus 10 new voices for a total of 40
- OpenAI says it scored highest on 4 of 5 voice benchmarks and highest or tied on 4 of 5 video benchmarks it tested

OpenAI is also clear about the limits: the model may miss quick movements, misread small text, or think you completed a step you actually skipped. The camera is only on when you switch on live video.

What this means for businesses: voice assistants are moving from "tell me" to "show me". Field service, IT support, training and customer help desks can soon guide people through a task they can see, as long as a person still checks the critical steps.""",
        "tags": "#OpenAI #ChatGPT #VoiceAI #MultimodalAI #CustomerExperience",
    },
    {
        "id": "d1224pm", "when": "2026-12-24T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "A humanoid in the\nexcavator's seat",
        "points": [
            ("No mods", "Works existing machines\nwithout modifying them"),
            ("FY2027", "Planned demo of excavator\nwork by end of fiscal 2027"),
            ("173 cm", "cinnamon 2 is 173 cm tall\nand weighs 60 kg"),
            ("8 hrs", "Battery life of up to\neight hours per charge"),
        ],
        "body": """What if you did not need a new machine to automate one, just a new operator?

Japanese humanoid maker Donut Robotics and Nishimatsu Construction have formed a capital and business alliance to develop AI that lets humanoid robots operate ordinary heavy equipment, such as excavators, without modifying the machines.

The plan, as reported by The AI Insider:
- Fiscal 2026: test how humanoids get in and out of the cab and work the controls
- Within about a year: a demonstration of loading soil
- Fiscal 2027: more excavator experiments and AI development, with a demonstration planned by the end of that year

The robot is Donut's cinnamon 2: 173 cm tall, 60 kg, with up to eight hours of battery life. It is currently offered on lease at 250,000 yen a month for inspection and security work, not yet for driving machinery. The investment amount was not disclosed.

Why it matters: Japan's construction workforce is ageing and shrinking, and many jobs on site are dangerous or physically hard.

What this means for businesses: a humanoid that can use existing equipment could automate work without replacing expensive machines. Early versions will still need close human supervision on site.""",
        "tags": "#Robotics #HumanoidRobots #Construction #PhysicalAI #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
