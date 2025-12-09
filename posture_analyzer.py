import numpy as np

class PostureAnalyzer:
    def __init__(self):
        pass

    def angle(self, a, b, c):
        """Return angle ABC in degrees."""
        a, b, c = np.array(a), np.array(b), np.array(c)
        ba = a - b
        bc = c - b
        cos_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
        return np.degrees(np.arccos(np.clip(cos_angle, -1.0, 1.0)))

    def forward_head_distance(self, nose, shoulder_center):
        """Horizontal displacement of head relative to shoulders (normalized)."""
        return abs(nose[0] - shoulder_center[0]) * 100

    def torso_angle(self, shoulder_center, hip_center):
        """
        Angle between vertical axis and torso vector (shoulder->hip).
        Screen coords have y increasing downward.
        """
        vertical = np.array([0, -1])
        vector = np.array(
            [shoulder_center[0] - hip_center[0], shoulder_center[1] - hip_center[1]]
        )
        cos_angle = np.dot(vertical, vector) / (
            np.linalg.norm(vertical) * np.linalg.norm(vector)
        )
        angle = np.degrees(np.arccos(np.clip(cos_angle, -1, 1)))
        return float(angle)

    def analyze(self, keypoints):
        """
        Expected keypoints from MediaPipe (33 landmarks).
        """

        # Indices from MediaPipe keypoints
        nose = keypoints[0]
        left_shoulder = keypoints[11]
        right_shoulder = keypoints[12]
        left_hip = keypoints[23]
        right_hip = keypoints[24]

        # Compute important points
        shoulder_center = (left_shoulder[:3] + right_shoulder[:3]) / 2
        hip_center = (left_hip[:3] + right_hip[:3]) / 2
        neck_base = shoulder_center  # approximate neck

        # Neck angle relative to torso
        neck_angle = self.angle(shoulder_center, nose[:3], hip_center)

        # Shoulder tilt (difference in y-coords)
        shoulder_tilt = abs(left_shoulder[1] - right_shoulder[1]) * 100  # normalized %

        # Additional metrics
        forward_head = self.forward_head_distance(nose[:3], shoulder_center)
        torso = self.torso_angle(shoulder_center, hip_center)

        return {
            "neck_angle": float(neck_angle),
            "shoulder_tilt": float(shoulder_tilt),
            "forward_head": float(forward_head),
            "torso_angle": float(torso),
        }

if __name__ == "__main__":
    from capture import Camera
    from pose_engine import PoseEngine
    import cv2
    
    analyzer = PostureAnalyzer()
    cam = Camera()
    engine = PoseEngine()

    while True:
        frame = cam.read()
        if frame is None:
            break

        kps = engine.infer(frame)
        if kps is not None:
            metrics = analyzer.analyze(kps)
            text = (
                f"Neck: {metrics['neck_angle']:.1f}° | "
                f"Tilt: {metrics['shoulder_tilt']:.1f} | "
                f"FwdHead: {metrics['forward_head']:.1f} | "
                f"Torso: {metrics['torso_angle']:.1f}°"
            )
            cv2.putText(frame, text, (10,30), cv2.FONT_HERSHEY_SIMPLEX, 
                        0.8, (0,255,0), 2)

        cv2.imshow("Posture Metrics Test", frame)
        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()