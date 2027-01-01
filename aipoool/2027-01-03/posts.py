FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d0103mid", "when": "2027-01-03T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Alibaba image AI that\nsurvives 100+ edits",
        "points": [
            ("100+", "Rounds of edits with the\nrest of the image unchanged"),
            ("10", "Reference images can be\ncombined in one request"),
            ("RGBA", "Transparent backgrounds,\nready for design work"),
            ("API", "Via Alibaba Cloud; no open\nweights for this version"),
        ],
        "body": """AI image editing has a consistency problem, and Alibaba says it has tackled it.

On 30 December, Alibaba's Qwen team released Qwen-Image-3.5, a single model for creating images from text, transforming existing images and editing them over many rounds.

What is new:
- Qwen says edits stay confined to the area you ask to change, with text, faces and backgrounds holding steady through more than 100 rounds of editing
- Up to 10 reference images per request, so a person, product, props and setting can be combined while matching scale, perspective and lighting
- Native transparent (RGBA) output, and transparent assets can be edited without losing the see-through background
- Text rendered directly in dozens of languages, including English, Chinese, Arabic and Hindi
- Available through Alibaba Cloud Model Studio and QwenCloud; unlike earlier Qwen-Image models, no open weights have been released for 3.5

What this means for businesses: the hard part of using AI for marketing images has been revisions. A model that changes only what you ask for, and keeps product details and on-image text stable across many rounds, makes AI far more practical for catalogues, ads and localised campaigns. Test it on your own brand assets before switching workflows.""",
        "tags": "#AIModels #GenerativeAI #Alibaba #Qwen #Marketing",
    },
    {
        "id": "d0103pm", "when": "2027-01-03T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Xiaomi robots folded\n3,294 boxes in 20h",
        "points": [
            ("3,294", "Boxes folded by two robots\nat Xiaomi's EV factory"),
            ("20 h", "Continuous autonomous run\nat the box-folding station"),
            ("200+", "New tasks done with no extra\ntraining, Xiaomi says"),
            ("54.2%", "Success rate on Xiaomi's\n48-task formal test"),
        ],
        "body": """Xiaomi has put its new robot brain to work on a real factory floor.

On 30 December, Xiaomi unveiled Xiaomi-Robotics-2, a general-purpose robot foundation model: one set of AI weights meant to let robots handle many different tasks, including ones they were not trained on.

The results Xiaomi reported:
- Two robots ran autonomously for 20 hours straight at the box-folding station of the Xiaomi EV Super Factory and folded 3,294 boxes
- With one set of weights and no fine-tuning, robots completed more than 200 tasks in new environments, from pushing a cart to turning on a tap
- In a formal test of 48 tasks over 96 trials, the success rate was 54.2%
- On six complex tasks it beat Xiaomi-Robotics-1 and the π0.5 model, with its biggest lead when trained on only a fifth of the data
- Xiaomi plans to open-source the model and offer it as an API "in the near future", with no date yet

What this means for businesses: a 20-hour run on a live production line matters more than a polished demo video, because uptime is what factory buyers pay for. But a 54.2% success rate on varied tasks shows general-purpose robots still work best on narrow, repetitive jobs like packing, with people handling the exceptions.""",
        "tags": "#Robotics #PhysicalAI #Xiaomi #Manufacturing #Automation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
