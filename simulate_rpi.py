import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime

# MQTT Broker settings
BROKER = "localhost"
PORT = 1883
TOPIC = "iitb/traffic/demand"

# IITB Campus nodes (simulated bus stops)
NODES = [
    {"id": "node_1", "name": "Main Gate", "lat": 19.1334, "lon": 72.9133},
    {"id": "node_2", "name": "Hostel 15", "lat": 19.1312, "lon": 72.9167},
    {"id": "node_3", "name": "Academic Area", "lat": 19.1345, "lon": 72.9156},
    {"id": "node_4", "name": "Library", "lat": 19.1328, "lon": 72.9148},
    {"id": "node_5", "name": "Sports Complex", "lat": 19.1298, "lon": 72.9142}
]

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to MQTT Broker!")
    else:
        print(f"❌ Failed to connect, return code {rc}")

def simulate_traffic():
    """Generate realistic passenger counts based on time of day"""
    hour = datetime.now().hour
    
    # Peak hours: 8-10 AM and 5-7 PM
    if 8 <= hour <= 10 or 17 <= hour <= 19:
        base_count = random.randint(15, 35)
    # Normal hours
    elif 10 < hour < 17:
        base_count = random.randint(5, 15)
    # Low traffic (night/early morning)
    else:
        base_count = random.randint(0, 8)
    
    return base_count

# Create MQTT client
client = mqtt.Client()
client.on_connect = on_connect

# Connect to broker
print("🔌 Connecting to MQTT Broker...")
client.connect(BROKER, PORT, 60)
client.loop_start()

print("📡 Simulated Raspberry Pi started!")
print(f"📤 Publishing to topic: {TOPIC}")
print("=" * 50)

try:
    while True:
        # Simulate data from each node
        for node in NODES:
            passenger_count = simulate_traffic()
            
            payload = {
                "node_id": node["id"],
                "node_name": node["name"],
                "latitude": node["lat"],
                "longitude": node["lon"],
                "passenger_count": passenger_count,
                "timestamp": datetime.now().isoformat()
            }
            
            # Publish to MQTT
            client.publish(TOPIC, json.dumps(payload))
            print(f"📤 {node['name']}: {passenger_count} passengers")
        
        print("-" * 50)
        time.sleep(5)  # Send data every 5 seconds
        
except KeyboardInterrupt:
    print("\n🛑 Stopping simulation...")
    client.loop_stop()
    client.disconnect()
    print("✅ Disconnected from broker")