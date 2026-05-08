# Virtual Mouse using Computer Vision

A real-time Virtual Mouse system developed using Python, OpenCV, MediaPipe, and PyAutoGUI that allows users to control the computer cursor using hand gestures through a webcam.

---

## Features

- Real-time hand tracking using webcam
- Cursor movement using index finger
- Left click gesture
- Right click gesture
- Scrolling functionality
- Smooth cursor movement
- Gesture-based interaction without physical mouse

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## Libraries Used

| Library | Purpose |
|----------|----------|
| OpenCV | Capturing webcam video and image processing |
| MediaPipe | Hand detection and landmark tracking |
| PyAutoGUI | Controlling mouse cursor and clicks |
| NumPy | Mathematical calculations and array operations |

---

## How It Works

1. Webcam captures live video feed  
2. MediaPipe detects hand landmarks  
3. Finger positions are analyzed  
4. Specific gestures are mapped to mouse actions  
5. PyAutoGUI performs cursor movement and clicks  

---

## Hand Gestures

| Gesture | Action |
|----------|--------|
| Index Finger Up | Move Cursor |
| Index + Thumb Close | Left Click |
| Two Fingers Up | Right Click |
| Fingers Moving Up/Down | Scroll |

---

## Project Workflow

Camera Input → Hand Detection → Landmark Tracking → Gesture Recognition → Mouse Action Execution

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Virtual-Mouse-using-Computer-Vision.git
