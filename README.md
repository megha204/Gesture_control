# Explainable Gesture Control System

The **Explainable Gesture Control System** is a **real-time hand gesture-based interface** that allows users to interact with their computer using **intuitive hand gestures**. Leveraging **MediaPipe Hands**, **OpenCV**, and **PyAutoGUI**, the system recognizes gestures and executes corresponding actions such as media control, volume adjustment, scrolling, and taking desktop screenshots.  

This project is **explainable**, meaning it provides on-screen feedback about which gesture was recognized and why, making it suitable for research demonstrations and applications like **IIT Hyderabad SURE 2026**.

---

## Table of Contents

- [Project Overview](#project-overview)  
- [Features](#features)  
- [Supported Gestures](#supported-gestures)  
- [Gesture Visualization](#gesture-visualization)  
- [Installation](#installation)  
- [Usage](#usage)  
- [Applications](#applications)  
- [Contributing](#contributing)  

---

## Project Overview

The system uses **MediaPipe Hands** for hand landmark detection and tracks a single hand in real-time. Each gesture is recognized based on **landmark positions, finger states, and distances**.  

The project is designed to be **explainable**, showing a text description of the gesture recognition process directly on the webcam feed. This makes it easier to understand the decision-making process of the system and improves transparency.

---

## Features

- **Real-time Hand Tracking:** Tracks one hand accurately using MediaPipe.  
- **Explainable Gestures:** Provides reasoning for gesture recognition on-screen.  
- **System Control Integration:** Supports media controls, volume, scrolling, and desktop screenshots.  
- **Gesture Smoothing:** Uses historical gesture analysis to reduce flickering and misclassification.  
- **Cross-platform Compatibility:** Works on Windows, Linux, and macOS.  
- **Desktop Screenshot Capture:** Allows capturing the entire screen using a specific gesture.

---

## Supported Gestures

| Gesture      | Description                  | Action |
|-------------|------------------------------|--------|
| FIST        | All fingers folded           | Play/Pause media |
| THUMBS UP   | Thumb pointing up            | Increase volume |
| THUMBS DOWN | Thumb pointing down          | Decrease volume |
| PEACE       | Index + Middle extended      | Mute volume |
| POINT       | Only Index extended          | Next track |
| PINCH       | Thumb + Index close together | Scroll up |
| OK SIGN     | Thumb + Index forming a circle | Take desktop screenshot |

---

## Gesture Visualization

- The webcam feed provides:
  - **Hand landmarks and connections**  
  - **Detected gesture name**  
  - **Reasoning for gesture recognition**  
  - **Notification for screenshot capture**  

This visualization ensures the system is **transparent and explainable**, useful for research and educational purposes.

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/<your-username>/gesture-control-iith.git
cd gesture-control-iith
```



2. **Install required Python packages**
```bash
pip install -r requirements.txt
```

3. **Run the main script**
```bash
python gesture_control.py
```

## Usage

Use predefined hand gestures to perform actions such as:

- Play/Pause media  
- Volume control  
- Scroll  
- Take screenshots  

The system provides on-screen feedback showing which gesture is detected.


### Troubleshooting

- **Webcam issues:** Ensure no other application is using your webcam.  
- **MediaPipe errors:** Make sure your Python version is compatible.


## Applications

- Hands-free navigation of media and desktop applications.

- Assistive technology for users with motor disabilities.

- Gesture-based control of smart home devices.

- Interactive presentations and virtual classrooms.

- Control of AR/VR environments and games.

- Monitoring and rehabilitation in healthcare settings.

- Research and explainable AI studies in gesture recognition.


## Contributing

Contributions are welcome! You can:

- Add new gestures or improve gesture recognition accuracy  
- Optimize the code for better performance  
- Enhance the visualization and explanation of gestures  

Please submit issues or pull requests for any improvements or feature requests.
