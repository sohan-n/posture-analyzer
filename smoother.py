import numpy as np
from collections import deque


class Smoother:
    def __init__(self, buffer_size=5):
        self.buffer = deque(maxlen=buffer_size)

    def smooth(self, vector):
        self.buffer.append(vector)
        arr = np.array(self.buffer)
        return arr.mean(axis=0).tolist()

