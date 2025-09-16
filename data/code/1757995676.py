import cv2
import numpy as np

img = np.ones((400, 400, 3), dtype=np.uint8) * 255

cv2.circle(img, (200, 150), 80, (0, 100, 200), -1)
cv2.circle(img, (170, 130), 15, (0, 0, 0), -1)
cv2.circle(img, (230, 130), 15, (0, 0, 0), -1)
cv2.ellipse(img, (200, 170), (30, 15), 0, 0, 180, (0, 0, 0), 2)
cv2.ellipse(img, (200, 150), (10, 5), 0, 0, 180, (0, 0, 0), 2)
cv2.ellipse(img, (150, 200), (20, 40), 30, 0, 180, (0, 100, 200), -1)
cv2.ellipse(img, (250, 200), (20, 40), -30, 0, 180, (0, 100, 200), -1)
cv2.rectangle(img, (180, 250), (220, 300), (0, 100, 200), -1)
cv2.line(img, (180, 250), (160, 280), (0, 100, 200), 3)
cv2.line(img, (220, 250), (240, 280), (0, 100, 200), 3)
cv2.line(img, (180, 300), (160, 330), (0, 100, 200), 3)
cv2.line(img, (220, 300), (240, 330), (0, 100, 200), 3)

cv2.imshow('Tiger', img)
cv2.waitKey(0)
cv2.destroyAllWindows()