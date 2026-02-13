# Finger Counter App

A Python application that uses your MacBook camera and AI to detect and count how many fingers you're holding up in real-time.

## Features

- Live camera feed display
- Real-time hand detection using MediaPipe
- Accurate finger counting (0-5 fingers)
- Visual hand skeleton overlay
- Simple and intuitive interface

## Requirements

- Python 3.8 or higher
- macOS with camera access
- Webcam/built-in camera

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/skribe.git
cd skribe
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download the MediaPipe model file:
```bash
python download_model.py
```

This will download the `hand_landmarker.task` file (~7.5 MB) needed for hand detection.

## Usage

1. Run the application:
```bash
python main.py
```

2. Position your hand in front of the camera (1-3 feet away works best)

3. The app will display:
   - Live camera feed
   - Hand skeleton overlay
   - Number of fingers detected

4. Exit the application:
   - Press `q` or `ESC` key

## Camera Permissions (macOS)

On first run, macOS will ask for camera permissions. You must grant access to:
- Terminal (if running from terminal)
- Your IDE (if running from VS Code, PyCharm, etc.)

If the camera doesn't work:
1. Go to **System Preferences** > **Security & Privacy** > **Camera**
2. Make sure your Terminal/IDE is checked

## Tips for Best Results

- Ensure good lighting
- Keep hand 1-3 feet from camera
- Show your palm clearly to the camera
- Avoid cluttered backgrounds for better detection

## How It Works

- **OpenCV**: Captures video from your MacBook camera
- **MediaPipe**: Google's pre-trained hand tracking model detects 21 hand landmarks
- **Finger Counting Algorithm**: Compares landmark positions to determine which fingers are extended

## Project Structure

```
skribe/
├── main.py                 # Application entry point
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── hand_landmarker.task   # MediaPipe hand detection model (7.5 MB)
├── README.md              # This file
└── src/
    ├── camera.py          # Camera capture logic
    ├── hand_detector.py   # MediaPipe integration
    └── finger_counter.py  # Finger counting algorithm
```

**Note:** The `hand_landmarker.task` file is the pre-trained MediaPipe model required for hand detection. It's already included in the project.

## Troubleshooting

**Camera not working:**
- Check camera permissions in System Preferences
- Ensure camera isn't being used by another app
- Try restarting the application

**Poor detection accuracy:**
- Improve lighting conditions
- Adjust hand distance from camera
- Make sure palm is clearly visible
- Check camera lens isn't dirty or covered

**Application won't start:**
- Verify Python 3.8+ is installed: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`
