# Queue Monitoring System

## Overview

The Queue Monitoring System is an AI-based computer vision application developed to monitor queues and crowd activity using camera feeds. The system detects people, estimates crowd count, and monitors queue areas in real time.

The project was developed as a prototype for hospital and public service environments where queue management and crowd monitoring are important for operational efficiency.

---

## Features

* Person Detection using YOLO
* Real-Time Crowd Counting
* Queue Area Monitoring
* Live Camera Feed Processing
* Total Crowd Analytics
* Real-Time Visualization
* Support for Image, Video, and Webcam Inputs

---

## Technologies Used

* Python
* OpenCV
* YOLOv8
* NumPy
* Ultralytics

---

## Project Workflow

```text
Input Image / Video / Camera Feed
            ↓
      Person Detection
            ↓
      Crowd Counting
            ↓
    Queue Area Analysis
            ↓
     Analytics Display
```

---

## System Capabilities

### Person Detection

The system detects people present in the camera view using a deep learning model.

### Crowd Counting

The total number of people present in the scene is calculated and displayed.

### Queue Monitoring

People present inside the queue area can be monitored and analyzed separately from the surrounding crowd.

### Real-Time Processing

The system can process live camera feeds and display analytics continuously.

---

## Applications

* Hospitals
* Reception Areas
* Registration Counters
* Service Centers
* Public Waiting Areas
* Crowd Monitoring Environments

---

## Current Status

### Completed

* Person Detection
* Crowd Counting
* Queue Area Monitoring Prototype
* Live Camera Monitoring
* Real-Time Analytics Display

### Future Enhancements

* CCTV Integration
* Queue Length Estimation
* Queue Density Analysis
* Waiting Time Estimation
* Database Integration
* Dashboard Development

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Trpdi011/queue_monitoring.git
cd QueueMonitoring
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python main.py
```

---

## Output

The system provides:

* Total Crowd Count
* Queue Area Monitoring
* Live Detection Visualization
* Real-Time Analytics

---

## Conclusion

This project demonstrates the use of Artificial Intelligence and Computer Vision for queue monitoring and crowd analytics. It provides a foundation for developing advanced real-time monitoring solutions for hospitals and other public environments.
