class FeatureExtractor:
    def __init__(self):
        pass

    def to_vector(self, metrics: dict):
        return [
            metrics["neck_angle"],
            metrics["shoulder_tilt"],
            metrics["forward_head"],
            metrics["torso_angle"],
        ]

