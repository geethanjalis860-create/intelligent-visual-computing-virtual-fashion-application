import joblib
import os


MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model.pkl"
)


model = joblib.load(
    MODEL_PATH
)



def predict_size(
    height,
    weight,
    chest,
    waist
):

    result = model.predict(
        [[
            height,
            weight,
            chest,
            waist
        ]]
    )


    return result[0]