import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier


data = pd.read_csv("dataset.csv")


X = data[
    [
        "height",
        "weight",
        "chest",
        "waist"
    ]
]


y = data["size"]


model = RandomForestClassifier()


model.fit(X,y)


joblib.dump(
    model,
    "model.pkl"
)


print("Size model trained")