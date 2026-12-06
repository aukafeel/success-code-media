FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1208mid", "when": "2026-12-08T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Google's MedGemma 2:\nopen AI for health",
        "points": [
            ("26B", "Server model with only 4B\nparameters active at once"),
            ("E4B", "Smaller model that can\nrun offline on phones"),
            ("2.5x+", "E4B's F1 score vs Gemma 4\non health-record tasks"),
            ("10M+", "Downloads of the original\nMedGemma so far"),
        ],
        "body": """Google has released MedGemma 2, its most capable open model for developers building health AI.

Announced on 3 December and built on Gemma 4, MedGemma 2 goes beyond answering medical questions. It can call tools, work with patient records and cite its sources.

The key facts:
- Two sizes: a 26B mixture-of-experts model that uses only 4B parameters at a time, for servers and private cloud, and a small E4B model for phones, tablets and laptops
- The E4B model can run fully offline, for example at the point of care
- It can write FHIR and SQL queries to find information in electronic health records
- It can ground answers in medical literature or a hospital's own protocols and cite the passages
- On the AgentEHR benchmark, Google reports the E4B model scores more than 2.5 times the F1 score of Gemma 4
- Weights are on Hugging Face, and the models are also in Google Cloud's Model Garden

Google says the original MedGemma has been downloaded more than 10 million times.

The limits: Google states the models are not intended to directly inform diagnosis or patient management, and need validation before any clinical use.

What this means for businesses: specialist open models now run on your own servers or devices, keeping sensitive data in-house. In regulated fields, build in testing and human review from day one.""",
        "tags": "#AIModels #HealthcareAI #MedGemma #OpenSource #Google",
    },
    {
        "id": "d1208pm", "when": "2026-12-08T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "XPENG prices its\nhumanoid like a car",
        "points": [
            ("300K+", "Yuan price in China,\nabout US$44,700"),
            ("~50%", "Profit margin the CEO\nsays IRON could reach"),
            ("Q1", "Store assistant training\nbegins early 2027"),
            ("98%", "Share of robots planned\nfor business partners"),
        ],
        "body": """A humanoid robot priced like a premium car is coming in 2027.

XPENG chairman and CEO He Xiaopeng said the company's IRON humanoid robot will be priced above 300,000 yuan in China, about US$44,700, according to Securities Times and CnEVPost on 3 December. That puts it in the price range of XPENG's high-end cars.

The key facts:
- He said profit margins on the robot could be around 50%
- Hardware mass production is planned for January 2027
- IRON will train as a store assistant in China from the first quarter of 2027, with an official launch planned for the second quarter
- About 98% of robots are planned to go to commercial partners
- Early roles are service jobs such as store guides and museum docents, with factory work possibly later
- XPENG is also exploring software upgrades, subscriptions and a skills store

The limits: the price and margin are company projections, and XPENG has not published detailed specifications. XPENG has also said wider adoption across many settings is unlikely before 2029.

What this means for businesses: humanoids are starting to get real price tags. Before buying, compare the full cost with the tasks a robot can reliably do today, and plan for software and support costs, not just hardware.""",
        "tags": "#Robotics #HumanoidRobots #XPENG #PhysicalAI #Retail",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
