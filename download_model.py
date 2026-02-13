"""
Downloads the MediaPipe hand landmarker model file.
Run this script after cloning the repository.
"""
import urllib.request
import os
import sys


def download_model():
    """Download the hand landmarker model from Google's storage."""
    model_url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
    model_path = "hand_landmarker.task"

    # Check if model already exists
    if os.path.exists(model_path):
        print(f"✓ Model file already exists at {model_path}")
        return True

    print("Downloading MediaPipe hand landmarker model...")
    print(f"URL: {model_url}")
    print(f"Destination: {model_path}")

    try:
        # Download with progress
        def report_progress(block_num, block_size, total_size):
            downloaded = block_num * block_size
            percent = min(downloaded * 100 / total_size, 100)
            sys.stdout.write(f"\rProgress: {percent:.1f}% ({downloaded / 1024 / 1024:.1f} MB / {total_size / 1024 / 1024:.1f} MB)")
            sys.stdout.flush()

        urllib.request.urlretrieve(model_url, model_path, reporthook=report_progress)
        print("\n✓ Model downloaded successfully!")
        return True

    except Exception as e:
        print(f"\n✗ Error downloading model: {e}")
        return False


if __name__ == "__main__":
    success = download_model()
    sys.exit(0 if success else 1)
