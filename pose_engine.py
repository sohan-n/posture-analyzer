import mediapipe as mp
import cv2
import numpy as np

class PoseEngine:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def infer(self, frame):
        # Convert BGR → RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.pose.process(rgb)

        if not result.pose_landmarks:
            return None
        
        landmarks = result.pose_landmarks.landmark
        keypoints = np.array([[lm.x, lm.y, lm.z, lm.visibility] for lm in landmarks])
        return keypoints

if __name__ == "__main__":
    from capture import Camera
    cam = Camera()
    engine = PoseEngine()
    
    while True:
        frame = cam.read()
        if frame is None:
            break
        
        kps = engine.infer(frame)
        if kps is not None:
            h, w, _ = frame.shape
            for x, y, z, v in kps:
                if v > 0.5:
                    cv2.circle(frame, (int(x*w), int(y*h)), 4, (0,255,0), -1)

        cv2.imshow("Pose Test", frame)
        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()