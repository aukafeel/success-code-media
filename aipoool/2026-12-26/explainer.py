EXPLAINERS = [{
 "id": "k1226", "when": "2026-12-26T08:30:00", "tag": "ROBOTICS 101",
 "title": "How warehouse\nrobots work",
 "scenes": [
  {"type": "title", "sub": "Mobile robots, picking arms and sorting",
   "say": "When you order online, there is a good chance robots helped. Here is how warehouse robots actually work."},
  {"type": "flow", "heading": "An order's journey",
   "nodes": [["Order", "comes in"], ["Fetch", "robot brings goods"], ["Pick", "arm grabs item"], ["Pack", "into a box"], ["Sort", "by destination"], ["Ship", "out the door"]],
   "say": "Once an order comes in, robots fetch the goods, an arm picks the item, then it is packed, sorted by destination, and shipped."},
  {"type": "compare", "heading": "AGV vs AMR",
   "left": {"title": "AGV", "points": ["Follows fixed paths", "Tape, wires or magnets", "Layout change = rework"]},
   "right": {"title": "AMR", "points": ["Plans its own route", "Sensors and maps", "Steers around obstacles"]},
   "say": "Older A.G.V.s follow fixed paths marked by tape, wires or magnets. Newer A.M.R.s, autonomous mobile robots, plan their own routes and steer around obstacles."},
  {"type": "cycle", "heading": "How an AMR finds its way", "center": "AMR",
   "nodes": [["Sense", "cameras, lidar"], ["Locate", "spot on the map"], ["Plan", "best route"], ["Move", "and adjust"]],
   "say": "An A.M.R. works in a loop. It senses with cameras and lidar, finds itself on the map, plans a route, moves, and repeats."},
  {"type": "funnel", "heading": "How a picking arm grabs",
   "items": ["Camera scans the bin", "AI finds the grip point", "Suction or fingers grab", "Weight check: just one"],
   "say": "Picking arms rely on vision. A camera scans the bin, A.I. finds the best grip point, suction or fingers grab, and a weight check confirms it took just one item."},
  {"type": "timeline", "heading": "Amazon's robot story",
   "items": [["2012", "Buys Kiva Systems"], ["2022", "Proteus roams freely"], ["2025", "One millionth robot"]],
   "say": "Amazon bought robot maker Kiva in twenty twelve, launched its free-roaming Proteus robot in twenty twenty-two, and deployed its one millionth robot in twenty twenty-five."},
  {"type": "stats", "heading": "Amazon's robot fleet (2025)",
   "items": [["1M+", "robots deployed"], ["300+", "facilities in its network"], ["10%", "better fleet travel with AI"]],
   "source": "Source: Amazon, July 2025",
   "say": "Its network spans more than three hundred facilities, and its DeepFleet A.I. model improves the fleet's travel efficiency by ten percent."},
  {"type": "takeaway", "text": "Robots do the walking. People do the thinking.", "highlight": "do the walking",
   "say": "The big idea: warehouse robots do the walking, lifting and sorting, so people can focus on judgement."},
 ],
 "body": """When you order something online, there is a good chance robots helped get it to your door. Here is how warehouse robots actually work.

An order's journey:
1. The order comes in
2. A mobile robot fetches the goods
3. A picking arm grabs the item
4. It is packed, sorted by destination and shipped

AGV vs AMR
Older automated guided vehicles (AGVs) follow fixed paths marked by tape, wires or magnets, so a layout change means rework. Autonomous mobile robots (AMRs) plan their own routes and steer around people and obstacles.

How an AMR finds its way: it senses its surroundings with cameras and lidar, locates itself on a map, plans a route, moves, and repeats the loop as conditions change.

How a picking arm grabs one item:
- A camera scans the bin
- AI finds the best grip point
- A suction cup or fingers make the grab
- A weight check confirms it picked just one item

Amazon shows how fast this has moved. It bought robot maker Kiva Systems in 2012, launched Proteus, its first fully autonomous mobile robot, in 2022, and deployed its one millionth robot in 2025. Amazon says its DeepFleet AI model improves the fleet's travel efficiency by 10%.

For businesses, the lesson is simple: start with the walking, lifting and sorting. Robots handle the repetitive movement, and people focus on judgement and exceptions.""",
 "tags": "#Robotics101 #WarehouseAutomation #Logistics #AMR #SupplyChain",
}]
