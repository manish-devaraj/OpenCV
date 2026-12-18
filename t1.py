import cv2 as cv

# img=cv.imread("./Photos/cat.jpg")

# cv.imshow("cat",img)

# cv.waitKey(0)

# -----------reading videaos--------

capture=cv.VideoCapture("./Vidieos/dog (1).mp4")

while True:
    is_true, frame = capture.read()

    if not is_true:
        break

    cv.imshow('video', frame)
    
    if cv.waitKey(1) == ord('q'):
        break
    
capture.release()
cv.destroyAllWindows()    