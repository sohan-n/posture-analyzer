import time


class AlertManager:
    def __init__(self, cooldown_sec=3):
        self.last_alert = 0
        self.cooldown = cooldown_sec

    def should_alert(self, label):
        if label == "good":
            return False

        now = time.time()
        if now - self.last_alert >= self.cooldown:
            self.last_alert = now
            return True

        return False

