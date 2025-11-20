\# 🚍 IoT Traffic Monitoring System - IIT Bombay



Real-time passenger demand monitoring system using IoT sensors, MQTT protocol, and GIS visualization.



\## 🎯 Project Overview



This system simulates an IoT-based traffic monitoring solution for campus transportation:

\- \*\*Simulated IoT Devices\*\* → Publish passenger counts via MQTT

\- \*\*MQTT Broker\*\* → Message routing (Mosquitto)

\- \*\*Backend\*\* → Data collection and REST API (Python, Flask, SQLite)

\- \*\*Dashboard\*\* → Live GIS visualization (Leaflet.js)



\## 🏗️ Architecture

```

Simulated RPi → MQTT Broker → Subscriber → SQLite DB → Flask API → Web Dashboard

```



\## 📁 Project Structure

```

iot-gis-demand/

├── backend/

│   ├── mqtt\_subscriber.py    # MQTT data collector

│   ├── app.py                 # Flask REST API

│   └── data.db                # SQLite database (auto-created)

├── dashboard/

│   └── index.html             # Live map dashboard

├── simulate\_rpi.py            # IoT device simulator

├── .gitignore

└── README.md

```



\## 🚀 Installation \& Setup



\### Prerequisites

\- Python 3.8+

\- Mosquitto MQTT Broker



\### 1. Install Mosquitto



\*\*Windows:\*\*

```bash

\# Download from: https://mosquitto.org/download/

\# Start service:

net start mosquitto

```



\*\*macOS:\*\*

```bash

brew install mosquitto

brew services start mosquitto

```



\*\*Linux:\*\*

```bash

sudo apt install mosquitto mosquitto-clients

sudo systemctl start mosquitto

```



\### 2. Clone Repository

```bash

git clone https://github.com/YOUR\_USERNAME/iot-gis-demand.git

cd iot-gis-demand

```



\### 3. Install Python Dependencies

```bash

pip install paho-mqtt flask flask-cors

```



\## 🎮 Running the System



Open \*\*3 terminal windows\*\* and run:



\*\*Terminal 1 - MQTT Subscriber:\*\*

```bash

python backend/mqtt\_subscriber.py

```



\*\*Terminal 2 - Flask API:\*\*

```bash

python backend/app.py

```



\*\*Terminal 3 - IoT Simulator:\*\*

```bash

python simulate\_rpi.py

```



\*\*Terminal 4 - Open Dashboard:\*\*

\- Open `dashboard/index.html` in your browser



\## 📊 Features



\- ✅ Real-time MQTT message streaming

\- ✅ SQLite database for data persistence

\- ✅ REST API for data access

\- ✅ Interactive GIS map with live updates

\- ✅ Color-coded crowd levels (Green/Yellow/Red)

\- ✅ Simulated time-based traffic patterns



\## 🔗 API Endpoints



| Endpoint | Method | Description |

|----------|--------|-------------|

| `/` | GET | API status |

| `/latest` | GET | Latest passenger counts |



\## 🛠️ Technologies Used



\- \*\*Backend:\*\* Python, Flask, SQLite

\- \*\*IoT Protocol:\*\* MQTT (Mosquitto)

\- \*\*Frontend:\*\* HTML, CSS, JavaScript

\- \*\*Mapping:\*\* Leaflet.js, OpenStreetMap

\- \*\*MQTT Client:\*\* Paho-MQTT



\## 📈 Future Enhancements



\- \[ ] Deploy actual Raspberry Pi with camera

\- \[ ] Implement computer vision for passenger counting

\- \[ ] Add historical data analytics

\- \[ ] Predictive modeling for demand forecasting

\- \[ ] Mobile app integration

\- \[ ] Multi-campus support



\## 👨‍💻 Author



\*\*Rohit Gupta\*\*

\- GitHub: \[@YOUR\_USERNAME](https://github.com/YOUR\_USERNAME)



\## 📄 License



MIT License - feel free to use this project for learning and development.



\## 🙏 Acknowledgments



\- IIT Bombay for project inspiration

\- OpenStreetMap contributors

\- Mosquitto MQTT community

