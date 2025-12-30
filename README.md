# AI-Based Hand Gesture Controlled Temple Run Game

This project aims to build a real-time AI system for controlling the Temple Run game using hand gestures via webcam.

## Project Structure

- **main.py**: The main Python script that captures video from the webcam, detects a single hand using MediaPipe, displays the 21 hand landmarks on the screen in real-time, extracts meaningful features for gesture recognition, and classifies gestures into LEFT, RIGHT, JUMP, SLIDE, or IDLE. The code is simple, well-commented, and uses OpenCV for video capture and display.

## Feature Extraction and Gesture Recognition

The script extracts the following features from MediaPipe hand landmarks:

- **Hand Center Position**: Calculated as the average x and y coordinates of all 21 landmarks. This provides the overall position of the hand in the frame.

- **Direction of Movement**: Computed by tracking the change in hand center position between consecutive frames. This indicates the velocity and direction of hand motion.

- **Normalized Coordinates**: Landmarks are normalized relative to the wrist position (landmark 0) to make them invariant to hand size and absolute position in the frame.

These features are useful because:
- Hand center position helps identify the general location and movement of the hand.
- Direction of movement allows detection of dynamic gestures based on motion patterns.
- Normalized coordinates ensure consistency across different hand sizes and distances from the camera, improving gesture recognition reliability.

Gesture recognition uses simple rule-based logic:
- **LEFT/RIGHT**: Based on horizontal movement exceeding the threshold.
- **JUMP/SLIDE**: Based on vertical movement (up for JUMP, down for SLIDE).
- **IDLE**: When movement is below the threshold.

This approach is lightweight and suitable for real-time execution without requiring complex machine learning models.

## Temporal Smoothing and Keyboard Control

To reduce noisy gesture predictions, the system uses temporal smoothing with a sliding window of the last 10 gesture detections and majority voting to determine the most frequent gesture. This is important because hand movements can be jittery, and smoothing ensures more stable and reliable gesture recognition by filtering out brief, erroneous detections.

Recognized gestures are converted into keyboard events using the pynput library:
- LEFT → Left Arrow Key
- RIGHT → Right Arrow Key
- JUMP → Up Arrow Key
- SLIDE → Down Arrow Key

Cooldown logic prevents repeated actions by enforcing a 0.5-second delay between keyboard presses, avoiding spamming inputs that could disrupt gameplay.

## Running the AI System with Temple Run in BlueStacks

To use this hand gesture control system with Temple Run running in the BlueStacks Android emulator:

1. **Install Dependencies**: Run `pip install -r requirements.txt` to install OpenCV, MediaPipe, and pynput.

2. **Launch BlueStacks and Temple Run**:
   - Open BlueStacks and start the Temple Run game.
   - Ensure the game window is in focus and visible on your screen.

3. **Run the Python Program**:
   - Execute `python main.py` in your terminal.
   - Position yourself in front of the webcam so your hand is clearly visible.
   - The program will display the webcam feed with hand landmarks and the recognized gesture.

4. **Control the Game**:
   - Perform hand gestures to control the character:
     - Move hand left for LEFT (turns left).
     - Move hand right for RIGHT (turns right).
     - Move hand up for JUMP.
     - Move hand down for SLIDE.
   - The system will simulate keyboard presses to control the game.

5. **Exit the Program**:
   - Press 'q' in the program window to quit gracefully.

**Important Notes**:
- The BlueStacks window must remain in focus for keyboard inputs to register in the game.
- Ensure good lighting and clear hand visibility for accurate detection.
- Adjust movement thresholds in the code if gestures are too sensitive or insensitive.

**Common Issues and Fixes**:
- **No hand detected**: Check webcam connection and lighting. Ensure hand is in frame.
- **Gestures not registering**: Increase movement_threshold if too sensitive, or decrease if not detecting.
- **Keyboard not working**: Ensure BlueStacks is focused. Run the program as administrator if needed.
- **High latency**: Close other applications. The program is optimized for real-time performance with low latency.

- **requirements.txt**: A list of Python dependencies required to run the project, including OpenCV and MediaPipe.

- **README.md**: This file provides a brief overview and explanation of each file in the project.