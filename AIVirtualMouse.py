import cv2
import numpy as np
import HandDetector as htm
import time
import autopy
import pyautogui as py
import math
import tkinter as tk
from PIL import ImageTk, Image
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


class AIMouse:
    mode = 0

    def __init__(self):
        AIMouse.mode = 1

    def start(self):
        root.destroy()

        ptime = 0
        wCam, hCam = 700, 480
        frameR = 1
        smoothening = 8

        plocX, plocY = 0, 0
        clocX, clocY = 0, 0
        cap = cv2.VideoCapture(0)
        cap.set(3, wCam)
        cap.set(4, hCam)
        hmin = 50
        hmax = 200
        tipIds = [4, 8, 12, 16, 20]
        py.FAILSAFE = False

        detector = htm.HandDetector(maxHands=2, detectionCon=0.85, trackCon=0.8)
        wScr, hScr = py.size()

        minVol = -63
        maxVol = 0
        hmin = 50
        hmax = 200
        volBar = 400
        volPer = 0
        vol = 0
        color = (0, 215, 255)

        while True:
            success, img = cap.read()
            # img = cv2.flip(img, 1)
            img = detector.findHands(img)
            lmList, bbox = detector.findPosition(img)

            if len(lmList) != 0:
                x1, y1 = lmList[8][1], lmList[8][2]
                x2, y2 = lmList[12][1], lmList[12][2]

                fingers = detector.fingersUp()
                cv2.rectangle(img, (frameR, frameR),
                              (wCam - frameR, hCam - frameR),
                              (255, 0, 255), 2)

                # Move cursor (index + middle up)
                if fingers == [0, 1, 1, 0, 0]:
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening
                    # autopy.mouse.move(wScr - clocX, clocY)
                    py.moveTo(wScr - clocX, clocY)
                    # cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
                    plocX, plocY = clocX, clocY

                # Drag (all fingers down)
                if fingers == [0, 0, 0, 0, 0]:
                    py.mouseDown()
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening
                    py.moveTo(wScr - clocX, clocY, duration=0.1)
                    plocX, plocY = clocX, clocY

                # Left click (only middle finger up)
                if fingers == [0, 0, 1, 0, 0]:
                    py.click()

                # Right click (only index up)
                if fingers == [0, 1, 0, 0, 0]:
                    autopy.mouse.click(autopy.mouse.Button.RIGHT)

                # Scroll up (thumb + index + middle)
                if fingers == [1, 1, 1, 0, 0]:
                    py.scroll(300)

                # Scroll down (index + middle + ring)
                if fingers == [0, 1, 1, 1, 0]:
                    py.scroll(-300)

                # Double click (thumb only)
                if fingers == [1, 0, 0, 0, 0]:
                    py.doubleClick()

                # Volume control (thumb + index)
                if fingers == [1, 1, 0, 0, 0]:
                    length = detector.findDistance(4, 8, img)
                    vol = np.interp(length[0], [hmin, hmax], [minVol, maxVol])
                    volBar = np.interp(vol, [minVol, maxVol], [400, 150])
                    print(vol, volBar)
                    volPer = np.interp(vol, [minVol, maxVol], [0, 100])
                    volN = int(vol)
                    if volN % 4 != 0:
                        volN = volN - volN % 4
                        if volN >= 0:
                            volN = 0
                        elif volN <= -64:
                            volN = -64
                        elif vol >= -11:
                            volN = vol

                    # volume.SetMasterVolumeLevel(vol, None)

                    cv2.rectangle(img, (30, 150), (55, 400), (209, 206, 0), 3)
                    cv2.rectangle(img, (30, int(volBar)), (55, 400),
                                  (215, 255, 127), cv2.FILLED)
                    cv2.putText(img, f'{int(volPer)}%',
                                (25, 430),
                                cv2.FONT_HERSHEY_COMPLEX,
                                0.9, (209, 206, 0), 3)

            ctime = time.time()
            fps = 1 / (ctime - ptime)
            ptime = ctime
            cv2.putText(img, str(int(fps)), (28, 58),
                        cv2.FONT_HERSHEY_PLAIN, 3, (255, 8, 8), 3)
            cv2.imshow("Image", img)
            cv2.waitKey(1)


def runvirtualmouse():
    print('button')
    gc1 = AIMouse()
    gc1.start()


root = tk.Tk()
root.geometry("400x400")
label = tk.Label(root,
                 text="Welcome to Virtual Mouse",
                 fg="brown",
                 font='TkDefaultFont 16 bold')
label.grid(row=0, columnspan=5, pady=20, padx=20)

image = ImageTk.PhotoImage(Image.open("mouse.jpeg"))
img_label = tk.Label(image=image,
                     width=100,
                     height=100,
                     borderwidth=3,
                     relief="solid")
img_label.grid(row=1, columnspan=5, pady=10, padx=10)

start_button = tk.Button(root,
                         text=" Track Mouse",
                         fg="white",
                         bg='green',
                         font='Helvetica 12 bold italic ',
                         command=runvirtualmouse,
                         height="4",
                         width="16",
                         activebackground='lightblue')
start_button.grid(row=3, column=2, pady=10, padx=20)

root.mainloop()
