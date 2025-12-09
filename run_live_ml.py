import cv2

from alert_manager import AlertManager
from calibration import Calibrator
from capture import Camera
from feature_extractor import FeatureExtractor
from ml_classifier import MLClassifier
from pose_engine import PoseEngine
from posture_analyzer import PostureAnalyzer
from session_logger import SessionLogger
from smoother import Smoother


def main():
    cam = Camera()
    pose = PoseEngine()
    analyzer = PostureAnalyzer()
    extractor = FeatureExtractor()
    smoother = Smoother()
    ml = MLClassifier()
    calibrator = Calibrator()
    logger = SessionLogger()
    alerter = AlertManager()

    try:
        while True:
            frame = cam.read()
            if frame is None:
                break

            kps = pose.infer(frame)
            if kps is None:
                cv2.imshow("Posture ML", frame)
                if cv2.waitKey(1) & 0xFF == 27:
                    break
                continue

            metrics = analyzer.analyze(kps)
            adjusted = calibrator.apply(metrics)
            vec = extractor.to_vector(adjusted)
            smoothed = smoother.smooth(vec)

            label = ml.classify(smoothed)
            logger.log(label)

            if alerter.should_alert(label):
                print("ALERT posture =", label)

            cv2.putText(
                frame,
                f"{label.upper()}",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                (0, 0, 255) if label == "bad" else (0, 255, 0),
                2,
            )
            cv2.putText(
                frame,
                "c:add calib  f:finalize  esc:quit",
                (10, 470),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                1,
            )

            cv2.imshow("Posture ML", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("c"):
                calibrator.add_sample(metrics)
                print("Calibration sample added")
            elif key == ord("f"):
                calibrator.finalize()
                print("Calibration finalized")
            elif key == 27:
                break
    finally:
        cam.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

