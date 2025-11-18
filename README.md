#  Virtual Keyboard - Hand Gesture Control

An interactive virtual keyboard controlled entirely by hand gestures using computer vision and MediaPipe. Type without touching your keyboard!

##  Features

- **Hand Gesture Recognition**: Uses MediaPipe for accurate hand tracking
- **Dual Hand Support**: Both hands can type simultaneously
- **Pinch to Type**: Simple pinch gesture (thumb + index finger) to press keys
- **Semi-Transparent UI**: Beautiful overlay design that doesn't block the camera view
- **Show/Hide Toggle**: Control keyboard visibility with hand gestures
- **Full Keyboard Layout**: 
  - Numbers row (1-9, 0)
  - QWERTY layout
  - ASDFGH row
  - ZXCVBNM row
  - Space bar, Backspace, and Clear button
- **Real-time Text Display**: See what you're typing in the text box above the keyboard
- **Visual Feedback**: 
  - Keys highlight when hovered
  - Pink hand landmarks
  - Color-coded pinch indicators
- **FPS Counter**: Monitor performance in real-time

##  Demo

Control the entire keyboard using just your hands:
- **Show/Hide keyboard**: Hover over the button and pinch
- **Type**: Hover over any key and pinch
- **Exit**: Hover over exit button and pinch

##  Requirements

- Python 3.7+
- Webcam

##  Installation

1. Clone the repository:
```bash
git clone https://github.com/nimra-maqbool/Virtual-Keyboard.git
cd Virtual-Keyboard
```

2. Install required packages:
```bash
pip install mediapipe opencv-python numpy pynput
```

Or use requirements.txt:
```bash
pip install -r requirements.txt
```

##  How to Use

1. Run the virtual keyboard:
```bash
python virtualKeyboard.py
```

2. **Show the Keyboard**:
   - Point your index finger at the "Show" button (top right)
   - Pinch (bring thumb and index finger together)
   - The keyboard will appear

3. **Type**:
   - Point your index finger at any key
   - Pinch to press the key
   - The character will appear in the text box above

4. **Special Keys**:
   - **Space**: Adds a space
   - **clr**: Clears all text
   - **<--**: Backspace (delete last character)

5. **Hide the Keyboard**:
   - Pinch on the "Hide" button

6. **Exit**:
   - Pinch on the "Exit" button (top left)
   - Or press 'q' on your keyboard

##  Project Structure

```
Virtual-Keyboard/
│
├── virtualKeyboard.py    # Main application
├── keys.py              # Key class with drawing functionality
├── handTracker.py       # Hand tracking using MediaPipe
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
```

## Customization

### Change Hand Landmark Colors
Edit `handTracker.py` to change the pink color to your preference (BGR format):
```python
color=(147, 112, 219)  # Current: Dark pink
```

### Adjust Key Sizes
Modify in `virtualKeyboard.py`:
```python
w, h = 80, 60  # Width and height of keys
```

### Change Pinch Sensitivity
Adjust the distance threshold in `virtualKeyboard.py`:
```python
if calculateIntDistance((signTipX, signTipY), (thumbTipX, thumbTipY)) < 50:
```

##  Technical Details

- **Hand Tracking**: MediaPipe Hands solution
- **Computer Vision**: OpenCV
- **Keyboard Simulation**: pynput library
- **UI**: Semi-transparent overlay using cv2.addWeighted()
- **Gesture Detection**: Pinch gesture calculated using Euclidean distance between thumb and index finger tips

##  Controls Summary

| Action | Gesture |
|--------|---------|
| Show Keyboard | Point at "Show" button → Pinch |
| Hide Keyboard | Point at "Hide" button → Pinch |
| Type | Point at key → Pinch |
| Space | Point at "Space" bar → Pinch |
| Backspace | Point at "<--" button → Pinch |
| Clear All | Point at "clr" button → Pinch |
| Exit | Point at "Exit" button → Pinch or press 'q' |

## Features Highlights

-  Works with both hands simultaneously
-  Real-time typing simulation
-  Beautiful semi-transparent design
-  Visual feedback for all interactions
-  No physical contact needed
-  Adjustable sensitivity and cooldown

##  Future Improvements

- [ ] Add more keyboard layouts (symbols, special characters)
- [ ] Voice commands for additional control
- [ ] Multi-language support
- [ ] Gesture shortcuts
- [ ] Save typed text to file
- [ ] Emoji support

##  Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

##  License

This project is open source and available for educational purposes.

##  Author

**Nimra Maqbool**
- GitHub: [@nimra-maqbool](https://github.com/nimra-maqbool)

##  Acknowledgments

- MediaPipe by Google for hand tracking technology
- OpenCV for computer vision capabilities

---

