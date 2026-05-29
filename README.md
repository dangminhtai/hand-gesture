# Hand Gesture Recognition for Smart Home Control

This project implements a real-time hand gesture recognition system to control smart home devices using computer vision and machine learning. 

## Features

- **Real-time Hand Detection**: Uses MediaPipe Tasks Vision for robust hand tracking.
- **Image Processing**: Extracts and enhances skin mask to improve feature extraction accuracy.
- **Gesture Recognition**: Uses a pre-trained CNN+MLP model (TensorFlow Lite) to classify gestures into predefined actions.
- **Smart Home Integration**: Maps detected gestures to specific actions (e.g., turning on/off lights, adjusting fan speed).

## Project Structure

- `src/main.py`: Main entry point to run the webcam feed and the complete pipeline.
- `src/core/`: Contains core functional modules.
  - `hand_detector.py`: MediaPipe-based hand landmark detection.
  - `image_processor.py`: Computer vision techniques to process images (filtering, thresholding, morphological operations).
  - `gesture_recognizer_ml.py`: TensorFlow Lite model inference for gesture classification.
- `src/dataset/`: Stores the pre-trained `.tflite` model and dataset files.
- `docs/`: Project documentation and guidelines.

## Requirements

- Python 3.8+
- OpenCV (`cv2`)
- NumPy
- MediaPipe (`mediapipe`)
- TensorFlow (`tensorflow`)

## Getting Started

1. **Clone the repository** (if applicable):
   ```bash
   git clone <repository-url>
   cd hand-gesture
   ```

2. **Install dependencies**:
   ```bash
   pip install opencv-python numpy mediapipe tensorflow
   ```

3. **Run the Application**:
   ```bash
   python src/main.py
   ```

4. **Controls**:
   - Show specific gestures to the camera (e.g., *like*, *dislike*, *fist*, *one*, *peace*, *three*).
   - Press `q` to exit the application.

## Gestures and Actions Map

| Gesture | Action |
|---------|--------|
| `like` | Turn on light |
| `dislike`| Turn off light |
| `fist` | Turn off fan |
| `one` | Fan speed 1 |
| `peace` | Fan speed 2 |
| `three` | Fan speed 3 |
