# 🚗 Driver Drowsiness Detection System

An AI-powered Driver Drowsiness Detection System that monitors a driver's eye movements in real time to identify signs of drowsiness and trigger an alert using an ESP32 microcontroller.

## 📌 Overview

Driver fatigue and drowsiness can reduce attention and reaction time while driving. This project uses computer vision and facial landmark detection to monitor eye closure and identify prolonged eye closure.

When the system detects prolonged eye closure for 5 seconds, it sends a signal to the ESP32, which can activate a buzzer and relay-based alert mechanism.

## ✨ Features

- Real-time face and eye detection.
- Eye Aspect Ratio (EAR) calculation.
- Prolonged eye-closure monitoring.
- 5-second drowsiness detection threshold.
- Live EAR value display.
- Visual status indicators.
- ESP32 serial communication.
- Buzzer and relay control.
- Laptop-only mode when ESP32 is unavailable.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- PySerial
- ESP32

## ⚙️ How It Works

1. The webcam captures the driver's face.
2. MediaPipe Face Mesh detects facial landmarks.
3. Eye landmarks are extracted.
4. The Eye Aspect Ratio (EAR) is calculated.
5. The system monitors prolonged eye closure.
6. If the eyes remain closed for 5 seconds, drowsiness is detected.
7. A signal is sent to the ESP32 to activate the alert mechanism.
8. When the eyes reopen, the system resets the alert.

## 📐 Eye Aspect Ratio (EAR)

The Eye Aspect Ratio is used to estimate whether the eyes are open or closed.

\[
EAR = \frac{||P_2-P_6||+||P_3-P_5||}{2||P_1-P_4||}
\]

## 📦 Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Driver-Drowsiness-Detection
```

Install the required libraries:

```bash
pip install opencv-python mediapipe numpy pyserial
```

## ▶️ Run the Project

```bash
python main.py
```

Make sure your webcam is connected.

For ESP32 integration, configure the correct serial port and baud rate in the Python script.

## 🔌 Hardware Requirements

- ESP32 development board
- Webcam
- Buzzer
- Relay module
- Connecting wires
- Laptop or PC

## 🎯 Project Objective

To demonstrate how computer vision and embedded systems can work together to monitor driver alertness and generate timely warnings.

## ⚠️ Disclaimer

This is an educational prototype and should not be used as a replacement for certified automotive safety systems. It may produce false detections and cannot reliably determine driver alertness in every condition.

## 👨‍💻 Author

**Devansh Yadav**

- GitHub: https://github.com/devanyadav731-creator

---

⭐ If you find this project interesting, consider giving the repository a star!
