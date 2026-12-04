# 🚦 AI-Based Smart Traffic Monitoring and Ambulance Priority System

An intelligent traffic management system developed using **Python, YOLOv8, OpenCV, and Streamlit**. The system detects and tracks vehicles, automatically counts different vehicle types, monitors traffic density, and gives emergency priority to ambulances by automatically controlling traffic signals.

## 🎥 Project Live Demo

▶️ **Watch the Project Demonstration:** 


https://github.com/user-attachments/assets/a5245933-2cf3-4dfe-b65a-decd63ea9423










<!-- Add your YouTube demo video link above -->

---

## 📌 Project Overview

The **AI-Based Smart Traffic Monitoring System** is designed to improve traffic management and provide a faster path for emergency vehicles such as ambulances.

Traditional traffic signals generally operate based on fixed timings, which can cause unnecessary delays, especially when an ambulance is waiting at a traffic signal.

To overcome this problem, this project uses YOLOv8-based vehicle detection to identify different types of vehicles and provide automatic priority to ambulances.

The system also counts the number of vehicles crossing the traffic signal, helping monitor traffic flow and analyze vehicle density.

## ⭐ Key Features

### 🚑 1. Automatic Ambulance Detection and Priority Signal Control

This is one of the most important features of the project.

- The system continuously monitors traffic using vehicle detection.
- YOLOv8 detects and identifies ambulances.
- When an ambulance is detected, the traffic signal automatically changes to GREEN to provide priority for the ambulance.
- Other traffic signals can be controlled to allow a clear path for the emergency vehicle, according to the configured signal logic.
- Once the ambulance passes and is no longer detected, the traffic signal automatically returns to its previous operating mode.

**Example:**

1. Normal traffic signal is RED.
2. An ambulance is detected.
3. The signal automatically changes to GREEN.
4. The ambulance crosses the signal.
5. The ambulance is no longer detected.
6. The signal returns to its normal traffic control mode.

This feature aims to reduce emergency vehicle waiting time and support faster emergency response.

### 🚗 2. Automatic Vehicle Detection

The system uses the YOLOv8 object detection model to identify different vehicle categories.

Vehicles detected include:

- Bike
- Car
- Truck
- Bus
- Ambulance

The system identifies vehicles from the traffic input and tracks them for monitoring.

### 📊 3. Vehicle Counting System

The project automatically counts the number of vehicles crossing the traffic signal.

Instead of simply detecting vehicles, the system maintains vehicle counts by category.

**Example Vehicle Counting Output:**

| Vehicle Type | Total Count |
|---|---:|
| 🏍️ Bike | 20 |
| 🚗 Car | 30 |
| 🚛 Truck | 15 |
| 🚌 Bus | 40 |
| 🚑 Ambulance | 1 |
| **Total Vehicles** | **106** |

*The above numbers are illustrative examples.*

This feature helps identify traffic volume and understand which types of vehicles are frequently crossing the signal.

### 🚦 4. Intelligent Traffic Monitoring

The system monitors vehicle movement and traffic conditions.

- Detects different vehicle categories.
- Tracks vehicles.
- Counts vehicles crossing the signal.
- Monitors traffic density.
- Supports ambulance priority management.

### 📈 5. Interactive Dashboard

The project includes a Streamlit-based dashboard to present traffic monitoring information.

The dashboard can be used to display vehicle counts, traffic information, and monitoring statistics based on the implemented functionality.

---

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLOv8 | Vehicle detection |
| OpenCV | Image and video processing |
| Streamlit | Interactive dashboard |
| PyTorch | Deep learning framework |
| NumPy | Numerical operations |

---

## 🔄 System Workflow

The project follows the workflow below:

**Step 1: Traffic Input**

Traffic footage is provided to the system for monitoring.

**Step 2: Vehicle Detection**

YOLOv8 processes the traffic input and identifies different vehicle categories.

**Step 3: Vehicle Tracking**

The tracking module monitors detected vehicles and their movement.

**Step 4: Vehicle Counting**

The system counts vehicles crossing the designated signal area and maintains category-wise counts.

**Step 5: Ambulance Detection**

The system checks whether an ambulance is present in the monitored traffic.

**Step 6: Emergency Signal Control**

If an ambulance is detected, the traffic signal automatically switches to GREEN according to the ambulance priority logic.

**Step 7: Normal Signal Restoration**

After the ambulance passes and is no longer detected, the signal returns to its previous operating mode.

**Step 8: Dashboard Monitoring**

Vehicle counts and traffic monitoring information are presented through the dashboard.

---

## 📂 Project Structure

```text
Smart-Traffic-Monitoring/
│
├── model/
│   └── yolov8n.pt
│
├── tracker/
│   ├── __init__.py
│   └── tracker.py
│
├── main.py
├── dashboard.py
├── traffic_counter.py
├── traffic_logic.py
├── yolov8n.pt
├── .gitignore
└── README.md
```

---

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Janakiraman639/-Smart-Traffic-Monitoring.git
```

### 2. Navigate to the Project Directory

```bash
cd -Smart-Traffic-Monitoring
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install ultralytics opencv-python numpy torch torchvision streamlit
```

### 6. Run the Application

```bash
streamlit run main.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🎯 Main Objectives

- Develop an AI-based vehicle detection system.
- Automatically count different categories of vehicles.
- Monitor traffic movement and density.
- Detect ambulances using YOLOv8.
- Provide automatic GREEN signal priority for detected ambulances.
- Restore normal signal operation after the ambulance passes.
- Improve traffic monitoring and emergency vehicle management.

---

## 🔮 Future Enhancements

- Integration with real-world IoT-based traffic signals.
- GPS-based ambulance tracking.
- Automatic number plate recognition.
- Emergency vehicle route optimization.
- Cloud-based traffic monitoring.
- Multi-junction traffic signal coordination.
- Advanced traffic prediction using AI.

---

## 👨‍💻 Developer

**Janakiraman**

GitHub: https://github.com/Janakiraman639




---

⭐ If you find this project interesting, consider giving this repository a star!
