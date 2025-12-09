import pandas as pd
import joblib
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("posture_dataset.csv")
    X = df[["neck_angle", "shoulder_tilt", "forward_head", "torso_angle"]]
    y = df["label"]

    model = joblib.load("posture_model.joblib")
    preds = model.predict(X)

    print(classification_report(y, preds))

    cm = confusion_matrix(y, preds)
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.show()


if __name__ == "__main__":
    main()

