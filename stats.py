import pandas as pd


class Stats:
    def __init__(self, log_file="session_log.csv"):
        self.log_file = log_file

    def summary(self):
        df = pd.read_csv(self.log_file)
        df["time"] = pd.to_datetime(df["timestamp"], unit="s")
        df["hour"] = df["time"].dt.hour

        good = len(df[df["posture"] == "good"])
        bad = len(df[df["posture"] == "bad"])

        return {
            "total_samples": len(df),
            "good_posture": good,
            "bad_posture": bad,
            "bad_percentage": (bad / len(df)) * 100 if len(df) > 0 else 0,
        }

