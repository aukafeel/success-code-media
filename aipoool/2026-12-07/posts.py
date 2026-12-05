FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1207mid", "when": "2026-12-07T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Alibaba's first open\nQwen4 model",
        "points": [
            ("3B", "Active parameters per\ntoken, out of 35B"),
            ("1M", "Token context window,\ntext, image and video in"),
            ("$0.55", "Per benchmark task vs\n$3.53 for Qwen3.8-27B"),
            ("18-25GB", "Memory for compressed\nversions to run locally"),
        ],
        "body": """Alibaba has released the first open-weight model in its new Qwen4 family, and it is small enough to run on a well-equipped laptop.

On 4 December, the Qwen team published Qwen4-35B-A3B on Hugging Face and ModelScope under the Apache 2.0 licence, which allows commercial use.

The key facts:
- A mixture-of-experts model: about 3 billion of its 35 billion core parameters are active for each token
- A native context window of about 1 million tokens
- Accepts text, image and video input
- Compressed versions need roughly 18 to 25 GB of memory, so they can run locally on some laptops and desktops
- Independent tester Artificial Analysis measured $0.55 per task on its Intelligence Index, against $3.53 for the previous Qwen3.8-27B, more than six times cheaper

The limits: it still trails closed frontier models by a wide margin, it produces far more output text than similar models, and it scored low on a factual recall test, though it often declines to answer rather than guess. Alibaba has not released its training data, so it is open-weight rather than fully open source.

What this means for businesses: capable models that run on your own hardware are getting cheaper fast. For private data or high-volume tasks, test a small open model before paying for a large one.""",
        "tags": "#AIModels #OpenSource #Qwen #Alibaba #LocalAI",
    },
    {
        "id": "d1207pm", "when": "2026-12-07T18:30:00", "kind": "image",
        "tag": "AI IN BUSINESS",
        "title": "AI predicts car crash\nresults in seconds",
        "points": [
            ("1.5B", "Parameters in the largest\nof three model sizes"),
            ("40,000+", "Crash simulations used\nto train it, 8 designs"),
            ("Seconds", "Per prediction, vs hours\nfor standard simulation"),
            ("Jan '27", "Open weights due on\nHugging Face"),
        ],
        "body": """Mistral AI has released its first physics foundation model, and it targets one of the slowest steps in car design: crash simulation.

On 3 December, Mistral announced Mistral Crash Dynamics, nicknamed Crashtral. It predicts how a whole vehicle deforms in a frontal crash in seconds. A traditional full-vehicle simulation takes hours on hundreds or thousands of processor cores.

The key facts:
- Three sizes, from 29 million to 1.5 billion parameters
- Trained on more than 40,000 full-vehicle crash simulations across eight vehicle designs
- On an unseen truck it reached target accuracy with 44 simulations, against 108 for the best single-vehicle model
- Stellantis is evaluating it against its own crash data, and Tata Consultancy Services is exploring feasibility studies
- Available now as an early preview, with open weights due on Hugging Face in January 2027

The limits: it covers frontal impacts only, and all benchmarks are Mistral's own. Mistral says traditional simulation, physical testing and engineering sign-off remain the basis for safety certification.

What this means for businesses: AI is moving from documents into engineering. Fast AI estimates let teams test more design ideas early, then confirm the best ones with full simulation.""",
        "tags": "#AIinBusiness #Mistral #Automotive #Engineering #Simulation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
