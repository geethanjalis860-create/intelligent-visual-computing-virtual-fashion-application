import joblib
from sklearn.ensemble import RandomForestClassifier


# Training data
# height, weight, chest, waist

X = [

    [150,45,30,25],
    [155,48,32,27],
    [160,55,34,29],

    [165,60,36,31],
    [170,65,38,32],
    [175,75,40,34],

    [180,85,42,36],
    [185,95,44,38],
    [190,105,48,42]

]


# Size labels

y = [

    "S",
    "S",
    "S",

    "M",
    "M",
    "L",

    "L",
    "XL",
    "XXL"

]



# Create model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)



# Train

model.fit(
    X,
    y
)



# Save model

joblib.dump(
    model,
    "model.pkl"
)



print(
    "model.pkl created successfully"
)