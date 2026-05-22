from fastapi import FastAPI
import pandas as pd
import pickle

app = FastAPI()

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.get("/")
def home():
    return {"message": "Welcome to my Assignment"}

@app.post("/pred")
def predict(
    age: int,
    workclass: str,
    fnlwgt: int,
    education: str,
    educational_num: int,
    marital_status: str,
    occupation: str,
    relationship: str,
    race: str,
    gender: str,
    capital_gain: int,
    capital_loss: int,
    hours_per_week: int,
    native_country: str
):

    data = pd.DataFrame({
        "age": [age],
        "workclass": [workclass],
        "fnlwgt": [fnlwgt],
        "education": [education],
        "educational-num": [educational_num],
        "marital_status": [marital_status],
        "occupation": [occupation],
        "relationship": [relationship],
        "race": [race],
        "gender": [gender],
        "capital_gain": [capital_gain],
        "capital_loss": [capital_loss],
        "hours_per_week": [hours_per_week],
        "native_country": [native_country]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Income > 50K"
    else:
        result = "Income <= 50K"

    return {"prediction": result}
  