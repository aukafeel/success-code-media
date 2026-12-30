EXPLAINERS = [{
 "id": "k0101", "when": "2027-01-01T08:30:00", "tag": "ROBOTICS 101",
 "title": "How drones find\ntheir way",
 "scenes": [
  {"type": "title", "sub": "GPS, sensors and vision",
   "say": "How does a drone know where it is, and how does it avoid hitting things?"},
  {"type": "hub", "heading": "Sensors on board", "center": "Flight controller",
   "nodes": [["GPS", "where on Earth"], ["IMU", "tilt and motion"], ["Compass", "which way"], ["Barometer", "how high"], ["Cameras", "what's around"]],
   "say": "Every drone has a flight controller. It reads G.P.S. for location, an I.M.U. for tilt and motion, a compass for direction, a barometer for height, and cameras for its surroundings."},
  {"type": "stats", "heading": "Fast and slow sensors",
   "items": [["1,000+", "IMU readings a second"], ["~1", "GPS fix a second"]],
   "source": "Analog Devices",
   "say": "These sensors work at very different speeds. The I.M.U. updates more than a thousand times a second, but G.P.S. gives a new position only about once a second."},
  {"type": "flow", "heading": "Sensor fusion",
   "nodes": [["Predict", "IMU tracks motion"], ["Correct", "GPS fixes drift"], ["Estimate", "best position"], ["Steer", "motors adjust"]],
   "say": "So the drone blends them, in a process called sensor fusion. The I.M.U. predicts each movement, G.P.S. corrects the drift, and the best estimate steers the motors."},
  {"type": "timeline", "heading": "Flying without GPS",
   "items": [["Seconds", "consumer IMU"], ["~1 minute", "industrial IMU"], ["~10 minutes", "mission-critical IMU"], ["Hours", "navigation grade"]],
   "source": "Analog Devices, approximate",
   "say": "If G.P.S. drops out, the I.M.U. flies alone, but errors build up. A consumer sensor lasts seconds, industrial about a minute, mission critical about ten minutes, and navigation grade for hours."},
  {"type": "funnel", "heading": "Avoiding obstacles",
   "items": ["Two cameras look ahead", "Build a depth map", "Spot what is too close", "Steer around it"],
   "say": "To avoid obstacles, two cameras look ahead like eyes. Comparing the images builds a depth map, the drone spots anything too close, and steers left, right, up or down around it."},
  {"type": "takeaway", "text": "Drones fly by blending many senses.", "highlight": "blending many senses",
   "say": "In short, a drone stays on course by blending many senses, not trusting just one."},
 ],
 "body": """How does a drone know where it is, and how does it avoid hitting things?

Every drone has a small onboard computer called a flight controller. It listens to several sensors at once:
- GPS for location
- An IMU (gyroscopes and accelerometers) for tilt and motion
- A compass for direction
- A barometer for height
- Cameras, and on some drones lidar or radar, for what is around it

These sensors work at very different speeds. The IMU updates more than a thousand times a second, while GPS gives a new position only about once a second.

So the drone blends them, a process called sensor fusion:
1. The IMU predicts every small movement
2. GPS corrects the drift that builds up over time
3. The result is a best estimate of position, which steers the motors

If GPS drops out, the IMU keeps flying alone, but its errors grow. According to Analog Devices, a consumer-grade IMU lasts seconds, an industrial one about a minute, and navigation-grade units can last hours.

Obstacle avoidance often works like human eyes. Two cameras look ahead, the drone compares the images to build a depth map, spots anything too close and steers around it.

The simple version: a drone stays on course by blending many senses, not trusting just one.""",
 "tags": "#Robotics101 #Drones #SensorFusion #Robotics #Automation",
}]
