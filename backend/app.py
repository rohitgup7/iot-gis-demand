from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # Enable CORS for dashboard

DB_NAME = "backend/data.db"

def get_latest_data():
    """Get the most recent passenger count for each node"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Get latest record for each node
    cursor.execute('''
        SELECT node_id, node_name, latitude, longitude, passenger_count, timestamp
        FROM traffic_data
        WHERE id IN (
            SELECT MAX(id)
            FROM traffic_data
            GROUP BY node_id
        )
        ORDER BY node_id
    ''')
    
    rows = cursor.fetchall()
    conn.close()
    
    # Format as JSON
    data = []
    for row in rows:
        data.append({
            "node_id": row[0],
            "node_name": row[1],
            "latitude": row[2],
            "longitude": row[3],
            "passenger_count": row[4],
            "timestamp": row[5]
        })
    
    return data

@app.route('/')
def home():
    return jsonify({
        "status": "running",
        "message": "IoT Traffic Monitoring API",
        "endpoints": {
            "/latest": "Get latest passenger counts for all nodes"
        }
    })

@app.route('/latest')
def latest():
    """API endpoint for dashboard"""
    try:
        data = get_latest_data()
        return jsonify({
            "status": "success",
            "count": len(data),
            "data": data
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 Flask API Server starting...")
    print("📍 API available at: http://localhost:5000")
    print("📍 Latest data: http://localhost:5000/latest")
    print("=" * 50)
    app.run(debug=True, port=5000)