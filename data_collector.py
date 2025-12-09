import csv
import os


class DataCollector:
    def __init__(self, filename="posture_dataset.csv"):
        self.filename = filename

        # create file with header if missing
        if not os.path.exists(filename):
            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(
                    [
                        "neck_angle",
                        "shoulder_tilt",
                        "forward_head",
                        "torso_angle",
                        "label",
                    ]
                )

    def add_sample(self, feature_vector, label):
        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([*feature_vector, label])

