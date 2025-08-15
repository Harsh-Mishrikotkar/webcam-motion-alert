import cv2
import time

video = cv2.capture(0)

while True:
    time.sleep(1)
    check, frame = video.read()
    cv2.imshow("My Video", frame)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

video.release()