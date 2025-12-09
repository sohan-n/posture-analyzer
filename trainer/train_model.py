import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib


def main():
    df = pd.read_csv("posture_dataset.csv")

    X = df[["neck_angle", "shoulder_tilt", "forward_head", "torso_angle"]]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        random_state=42,
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(classification_report(y_test, preds))

    joblib.dump(model, "posture_model.joblib")
    print("Model saved → posture_model.joblib")


if __name__ == "__main__":
    main()

