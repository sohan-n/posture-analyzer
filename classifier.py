class RuleBasedClassifier:
    def __init__(self):
        self.THRESHOLDS = {
            "neck_angle": 25,
            "shoulder_tilt": 10,
            "forward_head": 12,
            "torso_angle": 15,
        }

    def classify(self, features):
        neck, tilt, forward, torso = features

        issues = []

        if neck > self.THRESHOLDS["neck_angle"]:
            issues.append("neck_bent")
        if tilt > self.THRESHOLDS["shoulder_tilt"]:
            issues.append("shoulder_tilt")
        if forward > self.THRESHOLDS["forward_head"]:
            issues.append("forward_head")
        if torso > self.THRESHOLDS["torso_angle"]:
            issues.append("torso_slouch")

        if not issues:
            return "good", issues

        return "bad", issues

