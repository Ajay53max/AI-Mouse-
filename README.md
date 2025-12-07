# Virtual Hand-Gesture Based AI Mouse

## Project Title

**Virtual Hand-Gesture Based AI Mouse**

## Team Members

* AJAY KUMAR REDDY JAMBULA
* PREETHAM REDDY TEKULA
* BALCHARAN REDDY ADLA
* VARSHA POLICE

---

## 1. Overview

This project implements a **virtual hand-gesture controlled mouse** using webcam-based hand tracking and computer vision techniques. By utilizing **MediaPipe** and **OpenCV**, the system detects hand landmarks and maps finger gestures to mouse operations, enabling hands-free control of a computer interface.

The project demonstrates a real-time **Human–Computer Interaction (HCI)** system that offers a touchless input alternative to traditional hardware, improving accessibility and usability.

---

## 2. Features

* Real-time hand tracking
* Cursor movement using index finger
* Click, drag, and scroll gestures
* Gesture-based volume control
* Drawing mode for on-screen sketching
* GUI interface using Tkinter
* Runs on any standard webcam

---

## 3. Project Structure

```text
.
├── AIVirtualMouse.py      # Main application with Tkinter UI and gesture logic
├── HandDetector.py        # Hand detection and finger tracking module
├── mouse.jpeg             # Image used in the GUI welcome screen
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation (this file)
```

---

## 4. Setup Instructions

### Prerequisites

Ensure that **Python 3.9+** is installed.

### Install all dependencies

```bash
pip install -r requirements.txt
```

This installs:

* opencv-python
* mediapipe
* pyautogui
* numpy
* pillow
* autopy
* pycaw
* comtypes
* tkinter

No additional installation is required.

---

## 5. How to Run the Program

### Start the application

```bash
python AIVirtualMouse.py
```

The GUI window will launch and activate the webcam automatically.

---

## 6. System Workflow

1. Capture video from webcam
2. Extract hand landmarks through MediaPipe
3. Recognize gesture patterns
4. Convert gestures into:

   * Cursor motion
   * Left/right/double clicks
   * Scrolling
   * Volume adjustment
5. Display real-time feedback

---

## 7. Software Requirements

| Component        | Version                    |
| ---------------- | -------------------------- |
| Operating System | Windows 10 or later        |
| Python           | 3.9+                       |
| Libraries        | Listed in requirements.txt |
| Hardware         | Webcam required            |

---

## 8. Known Issues / Limitations

* Requires good lighting for higher accuracy
* Some gestures may be misinterpreted in cluttered backgrounds
* Performance depends on webcam FPS and CPU
* Volume gesture may not work on older audio drivers

---

## 9. Future Enhancements

* Support for Linux/Mac compatibility
* More complex multi-finger gestures
* Improved cursor smoothing and drag precision
* GPU acceleration option
* Multi-hand support

---

## 10. Demo Screenshot

![Demo](mouse.jpeg)

---

## 11. Acknowledgments

* OpenCV community
* Google MediaPipe library
* PyAutoGUI, Autopy, Pillow, Pycaw libraries

Special thanks to the course instructor for project support and academic guidance.

---

## 12. License

This project is intended for academic usage only. Redistribution without permission is not allowed.
