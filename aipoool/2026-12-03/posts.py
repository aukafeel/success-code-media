FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1203am", "when": "2026-12-03T08:30:00", "kind": "video",
        "tag": "ROBOTICS",
        "title": "UBTech Walker S3\nworks 8-hour shifts",
        "points": [
            ("2,070", "TOPS of onboard AI\ncompute, says UBTech"),
            ("8 hrs", "Up to eight hours of\nwork per shift"),
            ("30 sec", "To hot-swap its\ndual batteries"),
            ("51", "Degrees of freedom, at\n174 cm and 59.3 kg"),
        ],
        "voiceover": [
            "UBTech has launched Walker S3, a humanoid robot built for factory shifts.",
            "It carries two thousand and seventy TOPS of onboard A.I. computing power.",
            "UBTech says it can work for up to eight hours per shift.",
            "Its dual batteries can be hot-swapped in about thirty seconds.",
            "It has fifty-one degrees of freedom and weighs fifty-nine point three kilograms.",
            "outro",
        ],
        "body": """Chinese robot maker UBTech has launched its next industrial humanoid, and the headline feature is how long it can keep working.

On 29 November, UBTech formally introduced Walker S3, following a demo video on 26 November that showed the robot rappelling, sprinting and crawling.

The key facts UBTech shared:
- 2,070 TOPS of onboard AI computing power
- Up to eight hours of work per shift
- Dual batteries that can be hot-swapped in about 30 seconds
- 174 cm tall, 59.3 kg, with 51 degrees of freedom
- A nine-camera panoramic array with 3-megapixel stereo vision
- An onboard vision-language-action model to turn what it sees into actions
- Modular quick-release arms to make repairs faster

It follows Walker S2, which began mass delivery to customers earlier in November. UBTech has not announced a price, first customers or delivery dates for Walker S3.

What this means for businesses: for factory robots, uptime matters as much as skill. When you evaluate a humanoid, ask how many hours it works per shift, how fast it gets back to work after a battery change, and how quickly it can be repaired.""",
        "tags": "#Robotics #HumanoidRobots #UBTech #Manufacturing #PhysicalAI",
    },
    {
        "id": "d1203mid", "when": "2026-12-03T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "AWS takes on Office\nwith AI-native apps",
        "points": [
            ("Dec", "Quick Docs preview\nstarts this month"),
            ("Jan", "Quick Sheets and Slides\npreviews in 2027"),
            ("150K+", "Amazon staff use the tech\nbehind Docs each month"),
            ("7", "Industry catalogs, from\nlegal to life sciences"),
        ],
        "body": """Amazon is building its own documents, spreadsheets and slides, with AI agents working inside them.

On 30 November, as AWS re:Invent 2026 got under way in Las Vegas, AWS announced Quick Docs, Quick Sheets and Quick Slides for AWS Quick, its AI workspace.

How it works:
- Agents work in the same files as people, with their own visible cursor
- They can keep data up to date, reply to comments and make tracked edits
- Files can be imported from and exported to Word, Excel and PowerPoint
- The apps are included in Quick's existing pricing

Timing:
- Quick Docs enters preview in December
- Quick Sheets and Quick Slides follow in preview in January 2027
- The technology behind Quick Docs is already used by more than 150,000 Amazon employees each month

AWS also announced industry catalogs of connectors, agents and skills for seven sectors, including financial services, legal and life sciences, and a link to Kiro, its AI coding tool, so Quick can turn bug reports and team discussions into specifications for coding agents. Quick is also coming to select HP AI PCs in 2027.

What this means for businesses: office software is being rebuilt around agents that edit alongside people. Before you pilot any of these tools, decide which edits an agent may make on its own and which need a person to accept them.""",
        "tags": "#AITools #AIAgents #AWS #Productivity #FutureOfWork",
    },
    {
        "id": "d1203pm", "when": "2026-12-03T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Mistral's open model\nfor visual search",
        "points": [
            ("1.24B", "Parameters, released\nunder Apache 2.0"),
            ("80.2", "Mean image retrieval R@1,\nin Mistral's own tests"),
            ("64.0", "Mean video retrieval R@1,\nin Mistral's own tests"),
            ("36", "Languages in the XM3600\ntest, where it scored 59.7"),
        ],
        "body": """Mistral has released an open model that can search images and video using plain text, or another picture.

On 30 November, Mistral launched Mistral Multimodal Embed, also known as Clipstral. It is an embedding model that places images, video and multilingual text in one shared space, so a query can be a sentence, a photo or a video clip.

The key facts:
- 1.24 billion parameters
- Weights, inference code and technical report released under Apache 2.0, on Hugging Face
- Video is read as 16 frames per clip
- Tested against 14 open-weight encoders on 37 image and video benchmarks
- Mean image retrieval score (R@1) of 80.2, and 64.0 for video
- 59.7 on XM3600, a test with captions in 36 languages, ahead of every model up to 4B parameters

The limits: these are Mistral's own evaluations. The larger Qwen3-VL-Embedding-8B scores higher on retrieval, and PE-Core-G leads on image classification.

Use cases include finding products from a photo, locating moments in video, sorting images into plain-text categories and spotting near-duplicate files.

What this means for businesses: if you hold large photo or video libraries, an open model like this lets you build search over them on your own infrastructure. Test it on your own content before relying on the benchmarks.""",
        "tags": "#AIModels #MistralAI #OpenSource #ComputerVision #GenerativeAI",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
