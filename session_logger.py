import time
import csv


class SessionLogger:
    def __init__(self, filename="session_log.csv"):
        self.filename = filename
        with open(filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "posture"])

    def log(self, posture):
        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([time.time(), posture])

