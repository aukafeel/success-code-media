EXPLAINERS = [{
 "id": "k1208", "when": "2026-12-08T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI makes\nimages from noise",
 "scenes": [
  {"type": "title", "sub": "Diffusion, explained simply",
   "say": "How does A.I. turn a sentence into a picture or a video? Most of today's tools use a trick called diffusion."},
  {"type": "flow", "heading": "Training: learn to undo noise",
   "nodes": [["Real image", ""], ["Add noise", "step by step"], ["Pure static", ""], ["Learn to undo", "predict the noise"]],
   "say": "In training, the model sees huge numbers of images with random noise added, step by step, until only static is left. It learns to undo that noise."},
  {"type": "stats", "heading": "Generating a new image",
   "items": [["Static", "where it starts"], ["Shapes", "early steps"], ["Detail", "final steps"]],
   "say": "To make a new image, it starts from pure static. The early steps form rough shapes, and the final steps add fine detail."},
  {"type": "stack", "heading": "How your prompt steers it",
   "layers": [["Your prompt", "words in"], ["Text encoder", "meaning to numbers"], ["Denoiser", "guided every step"], ["Image", "matches your words"]],
   "say": "Your prompt steers every step. A text encoder turns your words into numbers that guide the denoiser, so the picture slowly matches what you asked for."},
  {"type": "compare", "heading": "Why it is fast enough",
   "left": {"title": "Pixel space", "points": ["Every pixel, every step", "Slow and costly"]},
   "right": {"title": "Latent space", "points": ["Works on a compressed copy", "Much faster", "Decoder restores detail"]},
   "say": "Working on every pixel is slow, so tools like Stable Diffusion work on a compressed version of the image, and a decoder restores the detail at the end."},
  {"type": "timeline", "heading": "A short history",
   "items": [["2015", "Idea first proposed"], ["2020", "Big leap in quality"], ["2022", "DALL-E 2, Stable Diffusion"], ["2024", "Sora shown for video"]],
   "say": "The idea appeared in 2015. A 2020 paper made the big leap in quality, in 2022 Dall-E two and Stable Diffusion reached the public, and in 2024 Sora showed it for video."},
  {"type": "list", "heading": "Video adds time",
   "items": ["Video cut into spacetime patches", "Patches cleaned up together", "Objects stay consistent", "Physics is still hard"],
   "source": "OpenAI Sora technical report",
   "say": "Video works the same way, across time. Sora cuts video into small spacetime patches and cleans them up together, so objects stay consistent. Getting physics right is still hard."},
  {"type": "takeaway", "text": "Diffusion sculpts pictures out of noise.", "highlight": "out of noise",
   "say": "In short, diffusion sculpts pictures out of noise, guided by your words."},
 ],
 "body": """How does AI turn a sentence into a picture or a video? Most of today's image and video tools use a technique called diffusion.

Training: the model sees huge numbers of images with random noise added step by step, until only static is left. Its job is to learn how to undo that noise, one step at a time.

Generating: to make a new image, it starts from pure static and removes noise in a series of steps.
- The early steps form rough shapes and colours
- The final steps add fine detail

Your prompt steers every step. A text encoder turns your words into numbers that guide the denoiser, so the image gradually matches what you asked for.

Working on every pixel is slow, so tools like Stable Diffusion work on a compressed version of the image, called latent space, and a decoder restores full detail at the end.

A short history: the idea was proposed in 2015, a 2020 paper delivered a big leap in quality, and in 2022 DALL-E 2 and Stable Diffusion brought it to the public. In 2024, OpenAI showed Sora, which applies diffusion to video by cleaning up many small spacetime patches together.

What this means for businesses:
1. Be specific in prompts, because the words guide every step
2. Expect to generate several versions and pick the best
3. Check details such as hands, text and physics before publishing

The simple version: diffusion sculpts pictures out of noise.""",
 "tags": "#AIExplained #GenerativeAI #DiffusionModels #AIImages #AIVideo",
}]
