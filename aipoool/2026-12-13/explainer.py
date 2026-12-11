EXPLAINERS = [{
 "id": "k1213", "when": "2026-12-13T08:30:00", "tag": "ROBOTICS 101",
 "title": "How self-driving\ncars see the road",
 "scenes": [
  {"type": "title", "sub": "Cameras, lidar, radar and sensor fusion",
   "say": "How does a self-driving car see the road? Not with one pair of eyes, but with several kinds of sensors working together."},
  {"type": "hub", "heading": "One car, many senses", "center": "Self-driving car",
   "nodes": [["Cameras", "colour and detail"], ["Lidar", "3D shape"], ["Radar", "speed and motion"]],
   "say": "A self-driving car carries cameras, lidar and radar, all feeding the same onboard computer. Each one sees the world in a different way."},
  {"type": "compare", "heading": "Cameras vs lidar",
   "left": {"title": "Cameras", "points": ["See colour and detail", "Read lights and signs", "Struggle in the dark"]},
   "right": {"title": "Lidar", "points": ["Laser pulses measure distance", "Builds a 3D shape", "Works day or night"]},
   "say": "Cameras see colour and detail, like traffic lights and signs, but struggle in the dark. Lidar uses laser pulses to build a three D shape of everything around, day or night."},
  {"type": "stats", "heading": "Waymo's sensors in numbers",
   "items": [["300 m", "lidar range, all around"], ["500 m+", "cameras spot stop signs"], ["Fog", "radar still tracks speed"]],
   "source": "Source: Waymo",
   "say": "Waymo says its lidar sees three hundred metres around the car, its cameras spot stop signs over five hundred metres away, and its radar tracks speed in rain, fog and snow."},
  {"type": "pipeline", "heading": "Sensor fusion",
   "inputs": ["Cameras", "Lidar", "Radar"], "core": "Sensor fusion", "outputs": ["One 3D picture", "More confidence"],
   "say": "Sensor fusion combines all three into one picture. Where one sensor is weak, another fills the gap, so the car is more confident in what it sees."},
  {"type": "funnel", "heading": "From data to understanding",
   "items": ["Raw sensor data", "Find objects", "Label: car, cyclist, person", "Track speed and direction"],
   "say": "From that picture, the A.I. finds objects, labels them as cars, cyclists or people, and tracks where each one is heading."},
  {"type": "flow", "heading": "The driving loop",
   "note": "Then the loop repeats",
   "nodes": [["See", "sensors"], ["Predict", "what others do"], ["Plan", "a safe path"], ["Act", "steer and brake"]],
   "say": "Then it predicts what everyone will do next, plans a safe path, and steers, brakes or accelerates, repeating the loop again and again."},
  {"type": "takeaway", "text": "Self-driving cars see by combining sensors, never trusting just one.", "highlight": "combining sensors",
   "say": "Self-driving cars see by combining sensors, never trusting just one."},
 ],
 "body": """How does a self-driving car actually see the road? Not with one pair of eyes, but with several kinds of sensors working together.

The three main sensors:
- Cameras see colour and detail, such as traffic lights, lane markings and signs, but struggle in the dark
- Lidar fires laser pulses and measures how long they take to bounce back, building a 3D shape of everything around the car, day or night
- Radar measures the speed and direction of moving objects and keeps working in rain, fog and snow

Waymo, for example, says its lidar sees up to 300 metres in every direction, and its cameras can identify things like stop signs more than 500 metres away.

Sensor fusion is the key step. The car combines all three feeds into one picture, so where one sensor is weak, another fills the gap and the car is more confident in what it sees.

From there, the AI:
1. Finds the objects around the car
2. Labels them as cars, cyclists or pedestrians
3. Tracks their speed and direction
4. Predicts what they will do next, plans a safe path and acts

Then it repeats that loop, again and again.

The same idea applies to robots in warehouses, farms and factories: reliable machines do not trust a single sensor.

The simple version: self-driving cars see by combining sensors, never trusting just one.""",
 "tags": "#Robotics101 #SelfDrivingCars #Lidar #SensorFusion #AutonomousVehicles",
}]
