import cv2
import numpy as np 
import time
from keys import *
from handTracker import *
from pynput.keyboard import Controller

def getMousPos(event, x, y, flags, param):
    global clickedX, clickedY
    global mouseX, mouseY
    if event == cv2.EVENT_LBUTTONUP:
        clickedX, clickedY = x, y
    if event == cv2.EVENT_MOUSEMOVE:
        mouseX, mouseY = x, y

def calculateIntDistance(pt1, pt2):
    return int(((pt1[0]-pt2[0])**2 + (pt1[1]-pt2[1])**2)**0.5)

# Creating keys
w, h = 80, 60
startX, startY = 40, 200

keys = []
letters = list("1234567890QWERTYUIOPASDFGHJKLZXCVBNM")

for i, l in enumerate(letters):
    if i < 10:  # Numbers row
        keys.append(Key(startX + i*w + i*5, startY, w, h, l))
    elif i < 20:  # QWERTY row
        keys.append(Key(startX + (i-10)*w + (i-10)*5, startY + h + 5, w, h, l))
    elif i < 29:  # ASDFGH row
        keys.append(Key(startX + (i-20)*w + (i-20)*5, startY + 2*h + 10, w, h, l))  
    else:  # ZXCVBN row
        keys.append(Key(startX + (i-29)*w + (i-29)*5, startY + 3*h + 15, w, h, l)) 

keys.append(Key(startX+25, startY+4*h+20, 5*w, h, "Space"))
keys.append(Key(startX+8*w + 50, startY+3*h+15, w, h, "clr"))
keys.append(Key(startX+5*w+30, startY+4*h+20, 5*w, h, "<--"))

cap = cv2.VideoCapture(0)
ptime = 0

# Initiating the hand tracker
tracker = HandTracker(detectionCon=0.8)

# Getting frame's height and width
frameHeight, frameWidth, _ = cap.read()[1].shape

showKey = Key(int(frameWidth*1.5) - 85, 5, 80, 50, 'Show')
exitKey = Key(5, 5, 80, 50, 'Exit')  # Left top corner
textBox = Key(startX, startY-h-5, 10*w+9*5, h, '')

clickedX, clickedY = 0, 0
mouseX, mouseY = 0, 0
show = False

cv2.namedWindow('video')
counter = 0
previousClick = 0
keyboard = Controller()

while True:
    if counter > 0:
        counter -= 1
        
    signTipX = 0
    signTipY = 0
    thumbTipX = 0
    thumbTipY = 0

    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (int(frameWidth*1.5), int(frameHeight*1.5)))
    frame = cv2.flip(frame, 1)

    # Find hands
    frame = tracker.findHands(frame)
    
    # Get positions for both hands
    lmList1 = tracker.getPostion(frame, handNo=0, draw=False)  # First hand
    lmList2 = tracker.getPostion(frame, handNo=1, draw=False) if tracker.results.multi_hand_landmarks and len(tracker.results.multi_hand_landmarks) > 1 else []  # Second hand
    
    # Variables for first hand
    signTipX1, signTipY1, thumbTipX1, thumbTipY1 = 0, 0, 0, 0
    if lmList1:
        signTipX1, signTipY1 = lmList1[8][1], lmList1[8][2]
        thumbTipX1, thumbTipY1 = lmList1[4][1], lmList1[4][2]
        
        if calculateIntDistance((signTipX1, signTipY1), (thumbTipX1, thumbTipY1)) < 50:
            centerX = int((signTipX1 + thumbTipX1)/2)
            centerY = int((signTipY1 + thumbTipY1)/2)
            cv2.line(frame, (signTipX1, signTipY1), (thumbTipX1, thumbTipY1), (0,255,0), 2)
            cv2.circle(frame, (centerX, centerY), 5, (0,255,0), cv2.FILLED)
    
    # Variables for second hand
    signTipX2, signTipY2, thumbTipX2, thumbTipY2 = 0, 0, 0, 0
    if lmList2:
        signTipX2, signTipY2 = lmList2[8][1], lmList2[8][2]
        thumbTipX2, thumbTipY2 = lmList2[4][1], lmList2[4][2]
        
        if calculateIntDistance((signTipX2, signTipY2), (thumbTipX2, thumbTipY2)) < 50:
            centerX = int((signTipX2 + thumbTipX2)/2)
            centerY = int((signTipY2 + thumbTipY2)/2)
            cv2.line(frame, (signTipX2, signTipY2), (thumbTipX2, thumbTipY2), (0,255,0), 2)
            cv2.circle(frame, (centerX, centerY), 5, (0,255,0), cv2.FILLED)
    
    # Combine hand data for easier checking
    lmList = lmList1  # For backward compatibility with existing code
    signTipX, signTipY = signTipX1, signTipY1
    thumbTipX, thumbTipY = thumbTipX1, thumbTipY1

    ctime = time.time()
    fps = int(1/(ctime-ptime))
    cv2.putText(frame, str(fps) + " FPS", (10,20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,0), 2)

    # Draw Show/Hide button with hover effect (check both hands)
    if (lmList1 and showKey.isOver(signTipX1, signTipY1)) or (lmList2 and showKey.isOver(signTipX2, signTipY2)):
        showKey.drawKey(frame, (255,255,255), (100,200,255), 0.2, fontScale=0.5)  # Light blue when hovered
    else:
        showKey.drawKey(frame, (255,255,255), (0,0,0), 0.1, fontScale=0.5)
    
    # Draw Exit button with hover effect (check both hands)
    if (lmList1 and exitKey.isOver(signTipX1, signTipY1)) or (lmList2 and exitKey.isOver(signTipX2, signTipY2)):
        exitKey.drawKey(frame, (255,255,255), (255,100,100), 0.2, fontScale=0.5)  # Light red when hovered
    else:
        exitKey.drawKey(frame, (255,255,255), (0,0,0), 0.1, fontScale=0.5)

    cv2.setMouseCallback('video', getMousPos)

    # Check Show/Hide button with mouse or pinch
    if showKey.isOver(clickedX, clickedY):
        show = not show
        showKey.text = "Hide" if show else "Show"
        clickedX, clickedY = 0, 0
    
    # Check Show/Hide button with pinch gesture (First hand)
    if lmList1 and showKey.isOver(signTipX1, signTipY1):
        pinchDist = calculateIntDistance((signTipX1, signTipY1), (thumbTipX1, thumbTipY1))
        if pinchDist < 50:
            # Draw pinch line to show activation
            cv2.line(frame, (signTipX1, signTipY1), (thumbTipX1, thumbTipY1), (100,200,255), 3)
            cv2.circle(frame, (int((signTipX1+thumbTipX1)/2), int((signTipY1+thumbTipY1)/2)), 8, (100,200,255), cv2.FILLED)
            
            clickTime = time.time()
            if clickTime - previousClick > 0.8:  # Longer cooldown for show/hide
                show = not show
                showKey.text = "Hide" if show else "Show"
                previousClick = clickTime
    
    # Check Show/Hide button with pinch gesture (Second hand)
    if lmList2 and showKey.isOver(signTipX2, signTipY2):
        pinchDist = calculateIntDistance((signTipX2, signTipY2), (thumbTipX2, thumbTipY2))
        if pinchDist < 50:
            # Draw pinch line to show activation
            cv2.line(frame, (signTipX2, signTipY2), (thumbTipX2, thumbTipY2), (100,200,255), 3)
            cv2.circle(frame, (int((signTipX2+thumbTipX2)/2), int((signTipY2+thumbTipY2)/2)), 8, (100,200,255), cv2.FILLED)
            
            clickTime = time.time()
            if clickTime - previousClick > 0.8:  # Longer cooldown for show/hide
                show = not show
                showKey.text = "Hide" if show else "Show"
                previousClick = clickTime

    # Check Exit button with mouse or pinch
    if exitKey.isOver(clickedX, clickedY):
        exit()
    
    # Check Exit button with pinch gesture (First hand)
    if lmList1 and exitKey.isOver(signTipX1, signTipY1):
        pinchDist = calculateIntDistance((signTipX1, signTipY1), (thumbTipX1, thumbTipY1))
        if pinchDist < 50:
            # Draw pinch line to show activation
            cv2.line(frame, (signTipX1, signTipY1), (thumbTipX1, thumbTipY1), (255,100,100), 3)
            cv2.circle(frame, (int((signTipX1+thumbTipX1)/2), int((signTipY1+thumbTipY1)/2)), 8, (255,100,100), cv2.FILLED)
            
            clickTime = time.time()
            if clickTime - previousClick > 0.8:  # Longer cooldown for exit
                exit()
    
    # Check Exit button with pinch gesture (Second hand)
    if lmList2 and exitKey.isOver(signTipX2, signTipY2):
        pinchDist = calculateIntDistance((signTipX2, signTipY2), (thumbTipX2, thumbTipY2))
        if pinchDist < 50:
            # Draw pinch line to show activation
            cv2.line(frame, (signTipX2, signTipY2), (thumbTipX2, thumbTipY2), (255,100,100), 3)
            cv2.circle(frame, (int((signTipX2+thumbTipX2)/2), int((signTipY2+thumbTipY2)/2)), 8, (255,100,100), cv2.FILLED)
            
            clickTime = time.time()
            if clickTime - previousClick > 0.8:  # Longer cooldown for exit
                exit()

    # Checking if sign finger is over a key and if click happens
    alpha = 0.5
    if show:
        textBox.drawKey(frame, (0,0,0), (255,255,255), 0.3)
        
        for k in keys:
            # Check if either hand is hovering over this key
            hovering = (k.isOver(mouseX, mouseY) or 
                       (lmList1 and k.isOver(signTipX1, signTipY1)) or 
                       (lmList2 and k.isOver(signTipX2, signTipY2)))
            
            if hovering:
                alpha = 0.1
                
                # Writing using mouse right click
                if k.isOver(clickedX, clickedY):                              
                    if k.text == '<--':
                        textBox.text = textBox.text[:-1]
                    elif k.text == 'clr':
                        textBox.text = ''
                    elif len(textBox.text) < 30:
                        if k.text == 'Space':
                            textBox.text += " "
                        else:
                            textBox.text += k.text
                            
                # Writing using fingers - First hand (pinch gesture)
                if lmList1 and k.isOver(thumbTipX1, thumbTipY1):
                    clickTime = time.time()
                    if clickTime - previousClick > 0.4:                               
                        if k.text == '<--':
                            textBox.text = textBox.text[:-1]
                        elif k.text == 'clr':
                            textBox.text = ''
                        elif len(textBox.text) < 30:
                            if k.text == 'Space':
                                textBox.text += " "
                            else:
                                textBox.text += k.text
                                # Simulating the press of actual keyboard
                                keyboard.press(k.text)
                        previousClick = clickTime
                
                # Writing using fingers - Second hand (pinch gesture)
                if lmList2 and k.isOver(thumbTipX2, thumbTipY2):
                    clickTime = time.time()
                    if clickTime - previousClick > 0.4:                               
                        if k.text == '<--':
                            textBox.text = textBox.text[:-1]
                        elif k.text == 'clr':
                            textBox.text = ''
                        elif len(textBox.text) < 30:
                            if k.text == 'Space':
                                textBox.text += " "
                            else:
                                textBox.text += k.text
                                # Simulating the press of actual keyboard
                                keyboard.press(k.text)
                        previousClick = clickTime
                        
            k.drawKey(frame, (0,0,0), (255,255,255), alpha=alpha)
            alpha = 0.5
            
        clickedX, clickedY = 0, 0        

    ptime = ctime
    cv2.imshow('video', frame)
    
    # Stop the video when 'q' is pressed
    pressedKey = cv2.waitKey(1)
    if pressedKey == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

