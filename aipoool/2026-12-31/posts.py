FOOT = ("Follow AIPOOOL to stay ahead in the race of Tech & AI.\n"
        "Subscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
BASE = "#tech #innovation #AI #AIautomation #ArtificialIntelligence"

POSTS = [
    {
        "id": "d1231mid", "when": "2026-12-31T15:30:00", "kind": "image",
        "tag": "AI MODELS",
        "title": "Mistral launches 4\nnew speech models",
        "points": [
            ("4", "Models: 3 for transcribing,\n1 for text-to-speech"),
            ("54", "Languages for recorded\naudio transcription"),
            ("43", "Preset voices, plus\nvoice cloning"),
            ("$0.0035", "Per minute for the\nMini transcriber"),
        ],
        "body": """Speech AI is getting cheaper and more multilingual, fast.

On 21 December, Mistral AI released Voxtral 3.1, a family of four speech models, in public preview on its API and AI Studio.

The four models:
- Mini Transcribe 3.1: fast transcription of recorded audio in 54 languages, at $0.0035 per minute
- Small Transcribe 3.1: the accuracy-focused version, with speaker labels, at $0.004 per minute
- Mini Transcribe Realtime 3.1: live transcription for captions and voice agents, in 46 languages and dialects, at $0.008 per minute
- Mini TTS 3.1: text-to-speech in 39 languages and more than 50 dialects, with 43 preset voices and voice cloning, at $13 per million characters

Mistral says its new transcription models make 37% fewer errors than ElevenLabs Scribe v3 on one benchmark. That figure comes from Mistral itself and has not been independently confirmed. The models are hosted by Mistral, and no general availability date has been announced.

What this means for businesses: transcribing meetings, support calls and interviews now costs fractions of a cent per minute, in dozens of languages. Before switching providers, test any speech model on your own recordings, accents and industry terms, because results on real audio matter more than benchmark scores.""",
        "tags": "#SpeechAI #VoiceAI #MistralAI #Transcription #GenerativeAI",
    },
    {
        "id": "d1231pm", "when": "2026-12-31T18:30:00", "kind": "image",
        "tag": "ROBOTICS",
        "title": "Mujin raises $168M\nfor physical AI",
        "points": [
            ("$168M", "Series D extension,\nequity plus debt"),
            ("$70M", "Equity from DENSO, Hulic,\nMizuho Capital and others"),
            ("$98M", "Debt from a group of\nJapanese lenders"),
            ("~$579M", "Total raised by Mujin\nsince its 2011 founding"),
        ],
        "body": """Investors are backing the software that makes factory and warehouse robots work together.

On 22 December, Tokyo-based robotics company Mujin announced a $168 million extension of its Series D funding round.

The numbers:
- $70 million in equity, from investors including DENSO, Hulic, Mizuho Capital, Artemis Ventures, TGC Square (backed by SK Square), Tokyo Century and Sumitomo Mitsui Trust Bank
- $98 million in debt from a group of Japanese financial institutions
- About $579 million raised in total since Mujin was founded in 2011

The money will go into MujinOS and physical AI. MujinOS is a digital twin platform that connects robots, material handling systems and automated storage, so they can be coordinated and optimised as one operation rather than as separate machines. Mujin also plans to expand its robot portfolio and speed up factory and warehouse automation worldwide.

Co-founders Ross Diankov and Issei Takino say the company's ambition "goes beyond selling intelligent robots."

What this means for businesses: the next gains in automation are less about buying a single smarter robot and more about the software layer that runs a whole site. When planning automation, look at how well each new machine will connect to and share data with the systems you already have.""",
        "tags": "#Robotics #PhysicalAI #Automation #Logistics #Manufacturing",
    },
]


def caption(p):
    return f"{p['body']}\n\n{FOOT}\n\n{BASE} {p['tags']}"
