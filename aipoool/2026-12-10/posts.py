FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1210mid", "when": "2026-12-10T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "MiniMax M4: a giant\nbuilt for Huawei chips",
        "points": [
            ("2.74T", "Total parameters, with\n66B active at a time"),
            ("47", "Artificial Analysis score,\ntied with Kimi K3.1 Pro"),
            ("$1.74", "Cost per index task,\nvs $3.68 for Kimi K3.1 Pro"),
            ("Huawei", "Runs on Huawei Ascend\nand T-Head chips"),
        ],
        "body": """China's MiniMax has launched M4, one of the largest AI models built to run on Chinese chips instead of Nvidia hardware.

Announced on 3 December, M4 is a mixture-of-experts model with 2.74 trillion parameters in total, of which 66 billion are active at a time. MiniMax's Hong Kong-listed shares closed up 19% after the launch.

The key facts:
- It handles text and images, with a context window of 1 million tokens
- It runs on Huawei Ascend and Alibaba T-Head chips
- Independent tester Artificial Analysis gives it 47 points on its Intelligence Index, level with Kimi K3.1 Pro as the top open Chinese model
- It cost $1.74 per index task, against $3.68 for Kimi K3.1 Pro, about half the price
- It is available now through MiniMax's API, M Plan and MiniMax Code

The limits: the weights are not public yet. MiniMax says it will release them in the coming weeks, once security reviews are complete, and it has restricted the model's cybersecurity capabilities for the public release.

What this means for businesses: competition between model makers keeps pushing prices down. Compare cost per task, not only benchmark scores, and check where a model is hosted before you send it sensitive data.""",
        "tags": "#AIModels #MiniMax #OpenWeights #AIChips #China",
    },
    {
        "id": "d1210pm", "when": "2026-12-10T18:30:00", "kind": "image",
        "tag": "AI AGENTS",
        "title": "F5 buys Zenity to\nguard AI agents",
        "points": [
            ("$900M+", "Total deal value, including\nretention equity"),
            ("$700M", "Cash-free, debt-free\npurchase price"),
            ("2021", "Zenity founded in Israel,\n230+ staff worldwide"),
            ("47%", "Firms with an AI agent\nsecurity incident (CSA)"),
        ],
        "body": """AI agents now need their own security guards, and one of the big networking companies is paying up to get them.

On 3 December, F5 agreed to acquire Israeli startup Zenity, which secures and governs AI agents. F5 will pay about $700 million on a cash-free, debt-free basis, plus extra equity to retain staff, which Calcalist reports brings the total to over $900 million.

The key facts:
- Zenity finds the AI agents running inside a company, maps which systems and data they can reach, and checks whether their actions match their intended purpose
- It was founded in 2021 and has more than 230 employees
- It raised a $125 million Series C in August
- F5 will fund the deal with cash and a new term loan of up to $500 million, with closing expected in its second fiscal quarter of 2027
- F5 raised its fiscal 2027 revenue growth forecast to 9 to 10%, including about $20 million from Zenity

F5 cites a Cloud Security Alliance survey in which 47% of organisations reported an AI agent security incident in the past year.

What this means for businesses: every agent that can act on your systems is a new identity to manage. Keep an inventory of your agents, limit what each one can access, and monitor what they actually do.""",
        "tags": "#AIAgents #CyberSecurity #AgenticAI #F5 #Zenity",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
