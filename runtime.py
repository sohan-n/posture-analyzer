import base64
import threading
import time

import cv2

import api_server  # shared globals
from capture import Camera
from pose_engine import PoseEngine
from posture_analyzer import PostureAnalyzer
from feature_extractor import FeatureExtractor
from smoother import Smoother
from ml_classifier import MLClassifier


def encode_jpeg(frame):
    """Encode BGR frame to base64 JPEG."""
    ret, jpeg = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 70])
    if not ret:
        return None
    return base64.b64encode(jpeg).decode("utf-8")


def posture_loop():
    cam = Camera()
    pose = PoseEngine()
    analyzer = PostureAnalyzer()
    extractor = FeatureExtractor()
    smooth = Smoother()
    clf = MLClassifier()

    calibrator = api_server.calibrator
    alerter = api_server.alerter

    while True:
        if not api_server.server_running:
            time.sleep(0.05)
            continue

        frame = cam.read()
        if frame is None:
            continue

        kps = pose.infer(frame)
        if kps is None:
            continue

        metrics = analyzer.analyze(kps)
        metrics_adj = calibrator.apply(metrics)
        vec = extractor.to_vector(metrics_adj)
        smoothed = smooth.smooth(vec)
        label = clf.classify(smoothed)

        frame_b64 = encode_jpeg(frame)

        # update global posture state for WebSocket / REST
        api_server.posture_state = {
            "label": label,
            "metrics": metrics,
            "smoothed_features": smoothed,
            "frame": frame_b64,
        }

        if alerter.should_alert(label):
            print("ALERT:", label)

        # small sleep to reduce CPU usage
        time.sleep(0.01)


threading.Thread(target=posture_loop, daemon=True).start()

