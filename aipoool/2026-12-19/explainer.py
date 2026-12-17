EXPLAINERS = [{
 "id": "k1219", "when": "2026-12-19T08:30:00", "tag": "AI EXPLAINED",
 "title": "How speech AI\nlistens and talks",
 "scenes": [
  {"type": "title", "sub": "Speech-to-text and text-to-speech, explained",
   "say": "Every time you talk to a voice assistant, two kinds of speech A.I. are at work. Here is how machines learn to listen, and to talk."},
  {"type": "compare", "heading": "Two skills, opposite directions",
   "left": {"title": "Speech-to-text", "points": ["Listens", "Audio goes in", "Written text comes out"]},
   "right": {"title": "Text-to-speech", "points": ["Speaks", "Text goes in", "A natural voice comes out"]},
   "say": "Speech to text listens: sound goes in, and written words come out. Text to speech does the reverse: you give it words, and it gives back a natural voice."},
  {"type": "funnel", "heading": "How AI listens",
   "items": ["Raw audio", "Tiny frames", "Speech sounds", "Likely words", "Final text"],
   "say": "To listen, the A.I. slices your audio into tiny frames, works out which speech sounds they contain, weighs the most likely words, and settles on the final text."},
  {"type": "stats", "heading": "Some real numbers",
   "items": [["16 kHz", "typical speech sampling rate"], ["20-30 ms", "length of each audio frame"], ["680K hrs", "audio OpenAI's Whisper learned from"]],
   "source": "Microsoft Learn, OpenAI",
   "say": "Speech is usually recorded sixteen thousand times a second, then cut into slices of twenty to thirty milliseconds. OpenAI's Whisper learned from six hundred and eighty thousand hours of audio."},
  {"type": "flow", "heading": "How AI talks",
   "nodes": [["Text", "what to say"], ["Clean up", "Dr. becomes Doctor"], ["Sounds", "words to phonemes"], ["Spectrogram", "a picture of sound"], ["Voice", "made by a vocoder"]],
   "say": "Talking works the other way. The A.I. cleans up the text, turns words into sounds, draws a picture of the sound called a spectrogram, and a vocoder turns it into a voice."},
  {"type": "hub", "heading": "Where you meet it", "center": "Speech AI",
   "nodes": [["Meeting notes", ""], ["Call centres", ""], ["Voice assistants", ""], ["Live captions", ""], ["Audiobooks", ""]],
   "say": "You meet speech A.I. in meeting notes, call centres, voice assistants, live captions, and audiobooks."},
  {"type": "takeaway", "text": "Speech AI is two skills: listening and speaking.", "highlight": "listening and speaking",
   "say": "So speech A.I. is really two skills, listening and speaking. In fact, the voice you are hearing right now is text to speech."},
 ],
 "body": """How does AI turn your voice into text, and text back into a voice?

Speech AI is really two skills that work in opposite directions:
- Speech-to-text listens: audio goes in, written words come out
- Text-to-speech speaks: text goes in, a natural voice comes out

How AI listens:
1. The audio is recorded as a stream of numbers, typically 16,000 samples a second for speech
2. It is cut into tiny overlapping frames of about 20 to 30 milliseconds
3. An acoustic model works out which speech sounds each frame contains
4. A language model weighs the likely words, so "their" and "there" end up in the right place
5. The result is cleaned up with punctuation, capitals and numbers

Modern systems learn this from huge amounts of recorded speech. OpenAI's Whisper, for example, was trained on 680,000 hours of audio.

How AI talks:
1. The text is cleaned up, so "Dr." becomes "Doctor" and "$5" becomes "five dollars"
2. Words are turned into speech sounds, called phonemes
3. A model draws a spectrogram, a picture of the sound over time
4. A vocoder turns that picture into the voice you hear

Where you already meet it: meeting notes, call centres, voice assistants, live captions and audiobooks.

The voice in this video was made with text-to-speech.""",
 "tags": "#AIExplained #SpeechAI #VoiceAI #TextToSpeech #SpeechRecognition",
}]
