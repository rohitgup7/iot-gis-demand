import paho.mqtt.client as mqtt
import json
import sqlite3
from datetime import datetime

# MQTT Broker settings
BROKER = "localhost"
PORT = 1883
TOPIC = "iitb/traffic/demand"

# Database setup
DB_NAME = "backend/data.db"

def init_database():
    """Create database table if it doesn't exist"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS traffic_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT NOT NULL,
            node_name TEXT,
            latitude REAL,
            longitude REAL,
            passenger_count INTEGER,
            timestamp TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized")

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to MQTT Broker!")
        client.subscribe(TOPIC)
        print(f"📥 Subscribed to topic: {TOPIC}")
    else:
        print(f"❌ Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    """Handle incoming MQTT messages"""
    try:
        # Parse JSON payload
        data = json.loads(msg.payload.decode())
        
        # Insert into database
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO traffic_data 
            (node_id, node_name, latitude, longitude, passenger_count, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            data['node_id'],
            data['node_name'],
            data['latitude'],
            data['longitude'],
            data['passenger_count'],
            data['timestamp']
        ))
        
        conn.commit()
        conn.close()
        
        print(f"💾 Saved: {data['node_name']} - {data['passenger_count']} passengers")
        
    except Exception as e:
        print(f"❌ Error processing message: {e}")

# Initialize database
init_database()

# Create MQTT client
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Connect to broker
print("🔌 Connecting to MQTT Broker...")
client.connect(BROKER, PORT, 60)

print("🎧 MQTT Subscriber started!")
print("=" * 50)

# Start listening (blocking call)
client.loop_forever()