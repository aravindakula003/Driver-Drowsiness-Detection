# 🚗 Driver Drowsiness Detection

## 👁️ Real-Time Driver Safety System

A Python-based computer vision project that detects driver drowsiness in real time by monitoring the driver's eyes through a webcam.

When prolonged eye closure is detected, the system displays a warning message and activates a continuous alarm. The alarm automatically stops when the eyes are opened again.

---

# 🌟 Project Overview

Driver Drowsiness Detection is designed to identify possible driver fatigue in real time.

The system uses a webcam to capture the driver's face and MediaPipe to detect facial landmarks and eye landmarks.

The **Eye Aspect Ratio (EAR)** is calculated to determine whether the eyes are open or closed.

If the eyes remain closed for approximately **3 seconds**, the system detects possible drowsiness and activates a continuous warning alarm.

When the eyes are opened again, the alarm automatically stops.

---

# ✨ Features

- 🎥 Real-time webcam monitoring
- 👤 Face landmark detection
- 👁️ Eye landmark tracking
- 📊 Eye Aspect Ratio (EAR) calculation
- 😴 Drowsiness detection
- ⏱️ Prolonged eye-closure detection
- 🚨 Drowsiness warning message
- 🔊 Continuous alarm sound
- 🔇 Automatic alarm stop when eyes open
- ⌨️ ESC key to exit
- ⚡ Real-time processing

---

# 🛠️ Technologies Used

| Technology | Version | Purpose |
|---|---:|---|
| 🐍 Python | 3.11 | Main programming language |
| 📷 OpenCV | 4.11.0 | Webcam and image processing |
| 👁️ MediaPipe | 0.10.21 | Face and eye landmark detection |
| 🔢 NumPy | 1.26.4 | Numerical calculations |
| 🔊 Pygame CE | 2.5.7 | Continuous alarm playback |
| 💻 VS Code | - | Development environment |

---

# 🚀 Installation & Execution

Follow the steps below in order.

## 1️⃣ Install Python

Install **Python 3.11** on Windows.

Check the installed version:

```bash
python --version
```

Expected:

```text
Python 3.11.7
```

---

## 2️⃣ Open the Project

Open the `Driver-Drowsiness-Detection` project folder in **VS Code**.

Open:

**Terminal → New Terminal**

Make sure the terminal is inside the project folder.

Example:

```text
C:\Users\Aravind\OneDrive\Desktop\Driver-Drowsiness-Detection>
```

---

## 3️⃣ Create the Virtual Environment

Run:

```bash
python -m venv venv
```

---

## 4️⃣ Activate the Virtual Environment

Run:

```bash
venv\Scripts\activate
```

After successful activation, you should see:

```text
(venv)
```

Example:

```text
(venv) C:\Users\Aravind\OneDrive\Desktop\Driver-Drowsiness-Detection>
```

---

## 5️⃣ Install the Required Libraries

### NumPy

```bash
pip install numpy==1.26.4
```

### MediaPipe

```bash
pip install mediapipe==0.10.21
```

### OpenCV

```bash
pip install opencv-python==4.11.0.86
```

### Pygame CE

```bash
pip install pygame-ce==2.5.7
```

### Why these versions?

These versions were used for the working project.

Using the specified versions helps avoid compatibility problems between MediaPipe, NumPy, and OpenCV.

---

## 6️⃣ Verify the Installation

Run:

```bash
python -c "import cv2, mediapipe as mp, numpy as np, pygame; print('OpenCV:', cv2.__version__); print('MediaPipe:', mp.__version__); print('NumPy:', np.__version__); print('Pygame:', pygame.version.ver)"
```

Expected:

```text
OpenCV: 4.11.0
MediaPipe: 0.10.21
NumPy: 1.26.4
Pygame: 2.5.7
```

---

## 7️⃣ Run the Project

Make sure the virtual environment is active:

```bash
venv\Scripts\activate
```

Then run:

```bash
python main.py
```

The webcam will open automatically.

Allow camera access if Windows asks for permission.

---

# 🔄 How the Project Works

```text
🎥 Webcam
     ↓
👤 Face Detection
     ↓
👁️ Eye Landmark Detection
     ↓
📍 Identify Eye Points
     ↓
📊 Calculate EAR
     ↓
👁️ Check Eye Condition
     ↓
 ┌───────────────┐
 │               │
 ▼               ▼
👁️ Eyes Open   😴 Eyes Closed
 │               │
 ▼               ▼
🔇 No Alarm    ⏱️ Start Timer
                 │
                 ▼
          Closed for 3 Seconds?
                 │
                 ▼
        🚨 Drowsiness Detected
                 │
                 ▼
             🔊 Alarm ON
                 │
                 ▼
            👁️ Eyes Open
                 │
                 ▼
             🔇 Alarm OFF
```

---

# 👁️ Eye Aspect Ratio (EAR)

The system uses **Eye Aspect Ratio (EAR)** to determine whether the driver's eyes are open or closed.

When the eyes are open, the EAR value is generally higher.

When the eyes are closed, the EAR value decreases.

The project uses:

```text
EAR Threshold = 0.22
```

If the EAR value falls below the threshold, the system considers the eyes to be closed.

---

# 😴 Drowsiness Detection

The system does not treat every normal blink as drowsiness.

Instead, it measures how long the eyes remain closed.

The current setting is:

```text
Drowsiness Time = 3 seconds
```

If the eyes remain closed for approximately 3 seconds or longer, the program displays:

```text
DROWSINESS DETECTED!
```

The warning alarm starts at the same time.

---

# 🔊 Alarm System

When drowsiness is detected:

```text
🚨 DROWSINESS DETECTED!
🔊 ALARM ON
```

The alarm continues while the eyes remain closed.

When the driver opens their eyes:

```text
👁️ EYES OPEN
🔇 ALARM OFF
```

The alarm automatically stops.

---

# 🧪 Testing

## 🟢 Eyes Open

Keep your eyes open.

Expected:

```text
EYES OPEN
```

The alarm should remain OFF.

---

## 🟡 Short Eye Closure

Close your eyes for less than 3 seconds.

Expected:

- Eye closure is detected.
- Drowsiness is not triggered.
- Alarm remains OFF.

---

## 🔴 Drowsiness Detection

Close your eyes and keep them closed for approximately 3 seconds.

Expected:

```text
DROWSINESS DETECTED!
```

The continuous alarm should start.

---

## 🟢 Open Eyes Again

Open your eyes after the alarm starts.

Expected:

```text
EYES OPEN
```

The alarm should stop automatically.

---

# 🖥️ Program Output

The camera window displays:

- 👤 Face mesh
- 🔴 Eye landmarks
- 📊 EAR value
- 👁️ Eye status
- ⏱️ Closed-eye timer
- 🚨 Drowsiness warning

Example:

```text
EAR: 0.28
EYES OPEN
```

When the eyes are closed:

```text
EAR: 0.15
EYES CLOSED
Closed: 3.1s
```

When drowsiness is detected:

```text
DROWSINESS DETECTED!
```

---

# ⌨️ Controls

| Key | Action |
|---|---|
| `ESC` | 🛑 Stop the camera and exit the program |

---

# 🛠️ Troubleshooting

## ❌ MediaPipe `solutions` Error

If you see:

```text
AttributeError: module 'mediapipe' has no attribute 'solutions'
```

Install the project-compatible version:

```bash
pip install mediapipe==0.10.21
```

Then install the compatible NumPy version:

```bash
pip install numpy==1.26.4
```

Verify:

```bash
python -c "import mediapipe as mp; print(mp.__version__)"
```

Expected:

```text
0.10.21
```

---

## ❌ OpenCV Version Problem

Check:

```bash
python -c "import cv2; print(cv2.__version__)"
```

Expected:

```text
4.11.0
```

If necessary:

```bash
pip install opencv-python==4.11.0.86
```

---

## ❌ Pygame Not Found

If you see:

```text
ModuleNotFoundError: No module named 'pygame'
```

Run:

```bash
pip install pygame-ce==2.5.7
```

Then:

```bash
python main.py
```

---

## ❌ Camera Does Not Open

Make sure another application is not using the webcam.

Close applications such as:

- Camera
- Zoom
- Microsoft Teams
- Google Meet

Then run:

```bash
python main.py
```

---

# 🚀 Future Improvements

- 😮 Yawning detection
- 👤 Head pose detection
- 🗣️ Voice warnings
- 📍 GPS location tracking
- 📱 Mobile application
- 🚨 Emergency contact notification
- 📊 Driver fatigue reports
- 🚘 Vehicle system integration
- 🌙 Improved low-light detection
- 🤖 Advanced driver fatigue analysis

---

# 📌 Project Status

## ✅ WORKING PROTOTYPE

🎥 Real-Time Webcam Monitoring  
👁️ Eye Tracking  
📊 EAR Calculation  
😴 Drowsiness Detection  
🔊 Continuous Warning Alarm  
🔇 Automatic Alarm Stop  

---

# 👨‍💻 Author

## Aravind Akula

🎓 B.Tech — Computer Science Engineering (IoT)

---

# ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star.

Thank you for checking out the project! 🚗👁️