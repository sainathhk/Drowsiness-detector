# Drowsiness-detector

# 🚨 AI-Powered Driver Safety & Silent Emergency Alert System

> “Not every emergency gives you time to speak.”  
> This system watches, understands, reacts, and alerts — in real time.

# 📌 Overview

This project is not just a normal **Driver Drowsiness Detector**.

It is a **real-time AI-powered driver monitoring and emergency response system** designed to detect:

- Driver drowsiness
- Eye closure patterns
- Fatigue symptoms
- Dangerous inattentiveness
- Silent emergency hand gestures
- Potential hijacking / threat situations
- Medical distress scenarios
- Unsafe driving behavior

using only a webcam and intelligent computer vision pipelines.

The system continuously analyzes facial landmarks, eye activity, head movement, and specific emergency gestures in real-time to improve road safety and provide instant alerts during critical situations.


#  The Real Problem

Every year, thousands of accidents happen because:

- Drivers fall asleep for just a few seconds
- Victims cannot call for help during dangerous situations
- Hijacking or theft victims are unable to communicate safely
- Drivers experience sudden medical emergencies
- Fatigue goes unnoticed until it is too late

Traditional systems only react after disaster happens.

This project attempts to react **before** the disaster.

---

#  Core Features

## Real-Time Drowsiness Detection

The system continuously tracks:

- Eye Aspect Ratio (EAR)
- Blink duration
- Continuous eye closure
- Facial landmark movement
- Attention consistency

If prolonged eye closure is detected:

✅ Visual warning triggers  
✅ Alarm activates instantly  
✅ Driver attention alert begins

---

## ✋ Silent Emergency Gesture Detection

One of the most important parts of this project.

A predefined emergency hand gesture can silently trigger an alert system without requiring the user to speak or interact physically with a phone.

This feature is useful during:

- Hijacking situations
- Kidnapping attempts
- Vehicle theft
- Threat situations
- Medical emergencies
- Unsafe environments

The system monitors gesture patterns continuously in real time.

---

## 🎥 Live Computer Vision Pipeline

The project performs:

- Continuous frame acquisition
- Landmark extraction
- Real-time facial analysis
- Eye tracking
- Hand gesture recognition
- State monitoring
- Alert decision making

with extremely low latency.

---

# 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- CVZone
- Facial Landmark Detection
- Real-Time Video Processing

---

# ⚙️ How It Works

## Step 1 — Webcam Input
The system captures live video frames continuously.

## Step 2 — Face & Eye Detection
Facial landmarks are extracted using MediaPipe.

## Step 3 — Drowsiness Analysis
Eye Aspect Ratio and blink timing are monitored frame-by-frame.

## Step 4 — Emergency Gesture Recognition
Specific hand gestures are tracked and validated over time.

## Step 5 — Decision Engine
The system determines whether:
- the driver is drowsy
- the driver is inattentive
- an emergency gesture is detected

## Step 6 — Alert Activation
Warnings and alerts are triggered immediately.

---

# 🔥 Key Highlights

- Fully real-time processing
- AI-based monitoring logic
- Multi-condition safety system
- Gesture-based emergency activation
- Low-cost implementation
- Runs using standard webcam
- Lightweight and efficient
- Expandable architecture

---

# 🚀 Future Improvements

Future versions can include:

- GPS-based emergency location sharing
- SMS / email alert integration
- Cloud connectivity
- Mobile app integration
- Night vision optimization
- Driver identity tracking
- Voice interaction system
- Accident prediction models

---

# 📊 Potential Real-World Applications

- Smart vehicle safety systems
- Public transportation monitoring
- Logistics & trucking industry
- Women's safety systems
- Fleet management
- Driver assistance platforms
- AI surveillance systems
- Emergency response systems

---

# 💡 What Makes This Different?

Most drowsiness detection projects stop at:

❌ “Eyes closed = alarm”

This project goes beyond that.

It combines:

✅ Behavioral analysis  
✅ Real-time monitoring  
✅ Emergency signaling  
✅ Silent distress communication  
✅ Human safety-focused AI

into a single intelligent system.

---

# 🧪 Project Status

Currently under active experimentation and optimization.

Focused on improving:

- Detection accuracy
- Gesture reliability
- False positive reduction
- Processing efficiency
- Real-world robustness

---

# 📷 Demo

(Add screenshots / demo GIFs here)

---

# 📁 Installation

```bash
git clone https://github.com/sainathhk/Drowsiness-detector.git
cd Drowsiness-detector
pip install -r requirements.txt
python main.py
```

---

# 🤝 Contribution

Contributions, ideas, and improvements are welcome.

---

# 👨‍💻 Author

## Sainath K

AI / Computer Vision Enthusiast  
Focused on building intelligent real-world systems using AI, automation, and computer vision.

GitHub: https://github.com/sainathhk

---

# ⭐ Final Note

This project started as a drowsiness detector.

It evolved into something much bigger:

A system designed to understand when a human being may be in danger — even when they cannot ask for help.
