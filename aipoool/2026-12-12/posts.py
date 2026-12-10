FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1212mid", "when": "2026-12-12T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "Google's new AI image\nmodel edits in layers",
        "points": [
            ("Layers", "Splits a flat image into\nbackground, object, text"),
            ("8K", "Upscaling from native\n1K and 2K output"),
            ("Hex", "Recolours objects to\nexact brand colours"),
            ("SVG", "Editable vector output\nvia the API and Flow"),
        ],
        "body": """Google's newest image model is built for editing, not just generating.

Launched on 8 December, Nano Banana 3 lets you change one object in a picture while leaving the rest of the scene untouched. Google calls it its most precise image model yet.

The key facts:
- Select an object with a tap, a doodle or a text prompt, then edit only that object
- Split a flat image into background, object and text layers, with hidden areas filled in
- Recolour objects using exact hex codes and restyle text by naming a font
- Create transparent backgrounds for stickers, icons and logos
- Native 1K and 2K output, with upscaling to 4K and 8K
- Editable SVG output through the Gemini API and Google Flow
- API pricing is unchanged from Nano Banana 2.1, starting at $0.034 per 1K image
- Available in the Gemini app, Search and Workspace, and rolling out in Adobe, Figma Weave, Comfy and Unreal Engine
- Every image carries a SynthID watermark and C2PA Content Credentials

What this means for businesses: AI images are becoming editable design files rather than one-off pictures. Marketing teams can keep brand colours, fonts and products consistent across versions, but should still review every image before it is published.""",
        "tags": "#AITools #GenerativeAI #Google #Design #Marketing",
    },
    {
        "id": "d1212pm", "when": "2026-12-12T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Farm robot maker Burro\nraises $30 million",
        "points": [
            ("$30M", "Series C, co-led by Capri\nand Catalyst Investors"),
            ("800+", "Autonomous robots working\nin 17 countries"),
            ("1M", "Hours of autonomous\noperation logged"),
            ("6,000", "Pounds the Burro Grande\n44 can tow"),
        ],
        "body": """Robots are leaving the factory floor and heading outdoors.

On 8 December, Philadelphia-based Burro raised a $30 million Series C, co-led by Capri Ventures and Catalyst Investors. The company has now raised $63 million in total.

Burro builds rugged autonomous vehicles that work alongside people on farms, vineyards, nurseries, construction sites and industrial yards, hauling loads, towing trailers and spraying crops.

The key facts:
- More than 800 Burro robots are deployed with customers in 17 countries
- They have logged about 1 million hours of autonomous operation
- The flagship Burro Grande 44 can tow up to 6,000 pounds or carry 1,500 pounds
- Customers include Driscoll's and Bell Nursery
- Its fleet learning software shares what one robot learns about new terrain with the rest of the fleet
- The money will expand manufacturing, grow sales and build dealer networks, with a focus on Europe

What this means for businesses: the first robots to scale are often not humanoids but practical machines doing one heavy, repetitive job. If your work involves moving materials outdoors, autonomous carts are worth a pilot today.""",
        "tags": "#Robotics #Agriculture #Automation #PhysicalAI #AgTech",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
