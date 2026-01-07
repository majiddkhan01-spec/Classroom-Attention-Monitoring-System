# Classroom Attention Monitoring System 🎥

## 📘 Introduction
The Classroom Attention Monitoring System is a real-time computer vision application designed to analyze and estimate student attentiveness using a standard webcam. Built using **MediaPipe Face Mesh** and **OpenCV**, the system detects facial landmarks, eye openness, and head pose to classify whether a person is attentive or distracted during a session.

The application continuously tracks attention at the frame level, logs the data, and generates visual analytics that help understand attention trends over time. This system demonstrates how AI-powered vision techniques can be applied to smart classrooms, online learning environments, and behavioral analysis systems.

---

## 🎯 Objectives
- Monitor student attention in real time using facial cues
- Detect eye openness to identify blinks or closed eyes
- Estimate head pose (yaw and pitch) for focus analysis
- Classify attention states as **Attentive** or **Distracted**
- Log attention data for post-session analysis
- Visualize attention trends using graphs

---

## 🧰 Technologies Used

### Programming Language
- Python

### Libraries & Frameworks
- OpenCV – Webcam access and image processing
- MediaPipe Face Mesh – Facial landmark detection
- Pandas – Data logging and analysis
- Matplotlib – Graphical visualization of attention data

### Development Tools
- Visual Studio Code
- Git & GitHub

---

## 💡 Key Features

### 👁️ Real-Time Facial Analysis
- Detects facial landmarks using MediaPipe Face Mesh
- Tracks eye openness and head pose continuously

### 🧠 Attention Classification
- Determines attentiveness based on:
  - Eye openness
  - Head orientation (yaw & pitch)
- Classifies each frame as **Attentive** or **Distracted**

### 📊 Attention Analytics
- Logs frame-wise attention data to CSV
- Calculates attention percentage over time

### 📈 Visual Insights
- Line graph showing attention level over time
- Distribution graph of attentive vs distracted frames

---

## 🎯 Use Case Scenarios

### Scenario 1: Smart Classrooms
Educational institutions can use this system to analyze student engagement during lectures. Teachers can review attention trends to improve teaching strategies and classroom interaction.

### Scenario 2: Online Learning & Remote Monitoring
In online classes or recorded sessions, attention data can help evaluate learner engagement without manual supervision.

### Scenario 3: Behavioral & Human-Computer Interaction Research
Researchers can use the system to study attention patterns and behavioral responses during tasks or learning activities.

---

## 🏗️ Architecture Overview
The Classroom Attention Monitoring System follows a modular pipeline:

- Webcam video capture (OpenCV)
- Face landmark detection (MediaPipe Face Mesh)
- Eye openness & head pose estimation
- Attention classification logic
- CSV-based data logging
- Visualization module for analytics

This architecture ensures simplicity, real-time performance, and easy extensibility.

---

## 📂 Project Structure

├── app.py
├── plot_attention.py
├── attention_over_time.png
├── attention_distribution.png
├── requirements.txt
├── README.md
├── .gitignore

---


---

## 🧭 How to Use

### 1️⃣ Clone the repository
```bash
git clone https://github.com/majiddkhan01-spec/Classroom-Attention-Monitoring-System.git
cd Classroom-Attention-Monitoring-System

