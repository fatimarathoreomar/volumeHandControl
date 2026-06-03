# Hand Gesture Volume Control

Control your Mac's system volume using hand gestures and computer vision.

This project uses a webcam, OpenCV, and MediaPipe's Hand Landmarker model to detect a user's hand in real time. The distance between the thumb tip and index finger tip is measured and mapped to the system volume, allowing touchless volume control through simple hand movements.

## Features

* Real-time hand tracking using MediaPipe Tasks API
* Detection of 21 hand landmarks
* Hand skeleton visualization
* Thumb-to-index finger distance measurement
* Gesture-controlled system volume
* Live volume percentage display
* Dynamic volume bar animation
* FPS (Frames Per Second) counter
* Smoothed volume transitions for a better user experience
* Real-time webcam processing using OpenCV

## Demo

### Gesture Mapping

| Gesture                | Action          |
| ---------------------- | --------------- |
| Fingers close together | Lower volume    |
| Fingers farther apart  | Increase volume |

The application continuously tracks the distance between the thumb tip and index finger tip and converts that distance into a volume value between 0 and 100.

## Technologies Used

* Python
* OpenCV
* MediaPipe Tasks API
* NumPy
* macOS AppleScript
* Computer Vision

## Project Structure

```text
volumeHandControl/
│
├── models/
│   └── hand_landmarker.task
│
├── src/
│   └── HandTrackingMin.py
│
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd volumeHandControl
```

### 2. Create a Conda Environment

```bash
conda create -n handcontrol python=3.11
conda activate handcontrol
```

### 3. Install Dependencies

```bash
pip install opencv-python mediapipe matplotlib
```

### 4. Download the MediaPipe Hand Landmarker Model

Download:

hand_landmarker.task

and place it inside:

```text
volumeHandControl/models/
```

### 5. Run the Application

```bash
python src/HandTrackingMin.py
```

## How It Works

1. The webcam captures live video frames.
2. MediaPipe detects and tracks 21 hand landmarks.
3. The thumb tip and index finger tip positions are extracted.
4. The Euclidean distance between the fingertips is calculated.
5. The distance is normalized to a volume range between 0 and 100.
6. Volume smoothing is applied to reduce jitter.
7. macOS volume is updated using AppleScript.
8. Visual feedback is displayed through:

   * Hand landmarks
   * Hand skeleton
   * Distance line
   * Center measurement point
   * Volume bar
   * FPS counter

## Challenges Solved

* Migrated from the legacy MediaPipe Hands API to the newer MediaPipe Tasks API.
* Implemented real-time hand landmark detection.
* Added smoothing to reduce noisy volume changes.
* Integrated macOS system volume control.
* Built a live visualization interface using OpenCV.

## Future Improvements

* Multi-hand support
* Gesture-based mute/unmute
* Custom gesture controls
* Cross-platform audio control
* Improved UI animations
* Gesture calibration mode
* Threaded audio updates for better performance

## Learning Outcomes

This project demonstrates:

* Computer Vision fundamentals
* Real-Time Video Processing
* Human-Computer Interaction
* MediaPipe Tasks API usage
* OpenCV drawing and visualization
* Performance optimization techniques
* Python application development

## Author Fatima Rathore

Built as a computer vision and gesture recognition project to explore real-time human-computer interaction using Python, OpenCV, and MediaPipe.



to create this virtual environment
1. Create project folder
mkdir volumeHandControl
cd volumeHandControl
2. Create a new Conda environment
conda activate handcontrol
 3. Activate the environment
conda activate handcontrol
4. Verify Python path
which python
expected:/opt/homebrew/anaconda3/envs/handcontrol/bin/python
5. Install dependencies
pip install opencv-python mediapipe
6. Deactivate environment (when done)
conda deactivate
now open project in pychram and activate environemnt there
activate environmrnt
conda activate handcontrol
leave 
exit()