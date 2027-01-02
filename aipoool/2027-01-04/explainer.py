EXPLAINERS = [{
 "id": "k0104", "when": "2027-01-04T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI recognises\nwhat it sees",
 "scenes": [
  {"type": "title", "sub": "Computer vision basics in one minute",
   "say": "How does A.I. recognise what is in a photo? Here is computer vision, explained simply."},
  {"type": "compare", "heading": "You vs a computer",
   "left": {"title": "You", "points": ["See a cat instantly", "Use context and memory", "Learned over years"]},
   "right": {"title": "A computer", "points": ["Sees a grid of numbers", "Each pixel = colour values", "Must learn the patterns"]},
   "say": "You see a cat instantly. A computer sees only a grid of numbers, where every pixel is stored as colour values, so it has to learn what the patterns mean."},
  {"type": "stack", "heading": "Layers build understanding",
   "layers": [["Pixels", "raw numbers"], ["Edges", "lines and corners"], ["Shapes", "curves and textures"], ["Parts", "ears, eyes, wheels"], ["Object", "cat or car"]],
   "say": "A neural network reads those numbers in layers. Early layers spot edges, the next find shapes and textures, then parts like ears or wheels, and the top layer names the object."},
  {"type": "cycle", "heading": "How it learns", "center": "Training",
   "nodes": [["Show", "a labelled photo"], ["Guess", "what is in it"], ["Check", "against the label"], ["Adjust", "the network"]],
   "say": "It learns from examples. Show it a labelled photo, let it guess, check the answer, and adjust the network. Then repeat that across a huge number of images."},
  {"type": "list", "heading": "Three main jobs",
   "items": ["Classify: what is in the image", "Detect: where each object is", "Segment: outline exact pixels"],
   "say": "Vision models do three main jobs. They classify what is in an image, detect where each object is, and segment, which outlines the exact pixels of every object."},
  {"type": "pipeline", "heading": "Vision at work",
   "inputs": ["Camera feed"], "core": "Vision model", "outputs": ["Label + confidence", "Alert to a person"],
   "say": "In business, a camera feed goes into a vision model, which returns a label with a confidence score, and can alert a person when something looks wrong."},
  {"type": "hub", "heading": "What can trip it up", "center": "Accuracy",
   "nodes": [["Poor lighting", ""], ["Odd angles", ""], ["Hidden objects", ""], ["Unfamiliar data", ""]],
   "say": "It can still be fooled by poor lighting, odd angles, hidden objects, or images that look nothing like its training data."},
  {"type": "takeaway", "text": "AI does not see like us. It learns patterns.", "highlight": "learns patterns",
   "say": "So, A.I. does not see like we do. It learns patterns from examples."},
 ],
 "body": """How does AI know there is a cat in your photo, or a crack in a product on a factory line?

That is computer vision, and the basics are simpler than they sound.

To a computer, an image is just a grid of numbers. Every pixel is stored as colour values. The AI has to learn what patterns in those numbers mean.

Most image recognition uses a neural network that works in layers:
- Early layers spot edges and corners
- Middle layers find shapes and textures
- Higher layers recognise parts, like ears, eyes or wheels
- The final layer names the object

It learns from labelled examples: see a photo, make a guess, check it against the label, adjust, and repeat across a very large number of images.

Vision models do three main jobs:
1. Classification: what is in the image
2. Detection: where each object is
3. Segmentation: the exact pixels of each object

In business, this powers quality inspection, shelf monitoring, document reading, medical imaging support and safety cameras. A typical setup sends a camera feed to a vision model, which returns a label with a confidence score and alerts a person when something looks wrong.

It still has limits. Poor lighting, unusual angles, hidden objects and images unlike the training data can all cause mistakes. Train on real conditions, test before you trust, and keep a person in the loop for decisions that matter.""",
 "tags": "#AIExplained #ComputerVision #ImageRecognition #DeepLearning #MachineLearning",
}]
