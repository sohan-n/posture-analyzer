import numpy as np
from collections import deque


class Calibrator:
    def __init__(self):
        self.samples = deque(maxlen=30)
        self.calibrated = False
        self.baseline = None

    def add_sample(self, metrics):
        self.samples.append(list(metrics.values()))

    def finalize(self):
        arr = np.array(self.samples)
        self.baseline = arr.mean(axis=0)
        self.calibrated = True

    def apply(self, metrics):
        if not self.calibrated:
            return metrics  # untouched

        adjusted = {}
        for i, key in enumerate(metrics.keys()):
            adjusted[key] = metrics[key] - self.baseline[i]
        return adjusted

