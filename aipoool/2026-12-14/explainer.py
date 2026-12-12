EXPLAINERS = [{
 "id": "k1214", "when": "2026-12-14T08:30:00", "tag": "ROBOTICS 101",
 "title": "How robot hands\nget a grip",
 "scenes": [
  {"type": "title", "sub": "From simple jaws to fingers that feel",
   "say": "How does a robot pick up an egg without crushing it, then lift a heavy box a moment later? It all comes down to the hand."},
  {"type": "list", "heading": "Four common grippers",
   "items": ["Two-finger jaws clamp parts", "Suction cups lift boxes", "Soft fingers hold fragile food", "Magnets grab sheet metal"],
   "say": "Most factory robots use simple grippers. Two-finger jaws clamp parts, suction cups lift boxes, soft fingers hold fragile food, and magnets grab sheet metal."},
  {"type": "compare", "heading": "Gripper vs robot hand",
   "left": {"title": "Gripper", "points": ["One job, fast", "Cheap, reliable", "Easy upkeep"]},
   "right": {"title": "Robot hand", "points": ["Many joints", "Uses tools", "Hard to control"]},
   "say": "Simple grippers are cheap, fast and reliable. Humanoid robots aim higher, with dexterous hands that have many joints and can use tools, but they are much harder to build and control."},
  {"type": "stack", "heading": "What makes a grip work",
   "layers": [["Motor or air", "powers the grip"], ["Fingers or cups", "make contact"], ["Sensors", "force and touch"], ["Software", "decides how hard"]],
   "say": "Every grip has layers. A motor or air pressure powers it, fingers or cups make contact, sensors measure force and touch, and software decides how hard to squeeze."},
  {"type": "stats", "heading": "A fingertip that can feel",
   "items": [["18+", "sensing features"], ["1 mN", "smallest force felt"], ["360°", "touch all around"]],
   "source": "Meta AI and GelSight, Digit 360",
   "say": "Touch is the new frontier. Meta and GelSight's Digit 360 fingertip has more than eighteen sensing features, can feel forces as small as one millinewton, and senses touch all around the tip."},
  {"type": "cycle", "heading": "The grip feedback loop", "center": "Grip",
   "nodes": [["Reach", ""], ["Touch", ""], ["Sense", "pressure or slip"], ["Adjust", "squeeze more or less"]],
   "say": "It works as a loop. The robot reaches, touches, senses pressure or slipping, and adjusts its grip, again and again until the object is secure."},
  {"type": "takeaway", "text": "Gripping hard is easy. Holding gently takes touch.", "highlight": "takes touch",
   "say": "Gripping hard is easy. Holding gently takes touch."},
 ],
 "body": """How does a robot pick up an egg without crushing it, then lift a heavy box a moment later? It all comes down to the hand.

Most factory robots use simple grippers, each built for one kind of job:
- Two-finger jaws clamp parts
- Suction cups lift boxes and flat surfaces
- Soft fingers wrap around fragile items such as food
- Magnets grab sheet metal

Humanoid robots aim higher, with dexterous hands that have many joints, like ours. They can use tools and handle a wider range of objects, but they are much harder to build and control. For many business tasks, a simple gripper is still the cheaper, faster and more reliable choice.

Every grip has four layers:
1. A motor or air pressure powers it
2. Fingers or cups make contact
3. Sensors measure force and touch
4. Software decides how hard to squeeze

Touch is the new frontier. Meta and GelSight's Digit 360 fingertip sensor has more than 18 sensing features and can detect forces as small as one millinewton, all around the tip.

Together these form a feedback loop: reach, touch, sense pressure or slipping, adjust, and repeat until the object is secure.

The simple version: gripping hard is easy. Holding gently takes touch.""",
 "tags": "#Robotics101 #Robotics #Grippers #TactileSensing #Automation",
}]
