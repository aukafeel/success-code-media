FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1220mid", "when": "2026-12-20T15:30:00", "kind": "image",
        "tag": "AI TOOLS",
        "title": "ChatGPT can now drive\nyour Mac in real time",
        "points": [
            ("17x", "Faster than earlier computer\nuse at Default speed"),
            ("26x", "At the Fastest speed,\nfor Pro 500 users"),
            ("~2 min", "Average test task, down\nfrom about 11 minutes"),
            ("Pause", "Before sending messages or\ndeleting files for good"),
        ],
        "body": """AI that uses your computer just got a lot faster.

On 14 December, OpenAI launched Skydive in the ChatGPT desktop app for Mac. You tell it what you want, by speaking or typing, and it clicks, types and moves between apps while you watch. It often starts on the first step while you are still describing the task.

How it works:
- Instead of sending screenshots one at a time, Skydive streams a live video feed of your screen to the model
- OpenAI says it is about 17 times faster than ChatGPT's earlier computer use at Default speed, and up to 26 times faster at the Fastest speed
- In OpenAI's internal tests, average task time fell from about 11 minutes to about 2 minutes, with similar accuracy

You stay in control: moving the mouse takes over, pressing Escape twice stops it, and it pauses for review before sending a message or permanently deleting files.

Skydive is rolling out to Pro users outside the EEA, UK and Switzerland, and to all Business Premium users worldwide. A Windows version is coming.

What this means for businesses: computer-use agents are moving from slow demos to tools that keep pace with a person. Now is the time to decide which apps and tasks staff may hand over, and where a human must approve the final click.""",
        "tags": "#AITools #AIAgents #OpenAI #ChatGPT #Productivity",
    },
    {
        "id": "d1220pm", "when": "2026-12-20T18:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Google's Lyria 4 plans\na song before it plays",
        "points": [
            ("5 min", "Longest track, up from 30\nseconds for Lyria 3"),
            ("48kHz", "Audio quality of every\ntrack it renders"),
            ("$0.10", "Per song in the Gemini API;\neach edit billed separately"),
            ("SynthID", "Hidden watermark on every\ntrack made or edited"),
        ],
        "body": """Google's new music model writes the plan first, then the song.

On 15 December, Google launched Lyria 4. Before it produces any audio, it drafts a timestamped plan for each section of the track: tempo, instruments, style and lyrics. That means you can change one verse or swap one instrument without regenerating the whole song.

The facts:
- Tracks run from 45 seconds to five minutes, rendered at 48kHz. Lyria 3 launched in February with 30-second tracks
- Upload a drum beat, guitar loop or hummed melody and it builds a full arrangement around it
- Swap instruments with a text prompt, move a song into a new genre, or translate lyrics into Spanish, French, Italian, Portuguese or Japanese
- Available in Flow Music, the Gemini API and Google AI Studio, with an early preview for Google AI Ultra subscribers in the Gemini app
- Developers pay 10 cents per song, with each edit billed as a separate request
- Every track carries an invisible SynthID watermark

What this means for businesses: custom music for ads, videos and podcasts is becoming cheap and editable. Teams should still check usage rights and keep the watermark intact, as questions over how music models are trained are still before the courts.""",
        "tags": "#GenerativeAI #AIMusic #Google #AIModels #ContentCreation",
    },
]

def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
