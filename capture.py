import cv2

class Camera:
    def __init__(self, cam_index=0, width=640, height=480):
        self.cap = cv2.VideoCapture(cam_index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        frame = cv2.flip(frame, 1)  # mirrored
        return frame

    def release(self):
        self.cap.release()

if __name__ == "__main__":
    cam = Camera()
    while True:
        frame = cam.read()
        if frame is None:
            break
        cv2.imshow("Webcam Test", frame)
        if cv2.waitKey(1) == 27:  # ESC quits
            break
    cam.release()
    cv2.destroyAllWindows()