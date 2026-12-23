import os
import pickle

import pandas as pd
from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# History is saved only if MongoDB is reachable
client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
                     serverSelectionTimeoutMS=2000)
collection = client["cropDB"]["history"]

model = pickle.load(open("model.pkl", "rb"))
FIELDS = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = [float(request.form[name]) for name in FIELDS]
    except (KeyError, ValueError):
        return render_template("index.html", prediction="Invalid Input")

    row = pd.DataFrame([features], columns=FIELDS)
    prediction = str(model.predict(row)[0])

    try:
        collection.insert_one({"input": features, "prediction": prediction})
    except Exception as e:
        print("Could not save history:", e)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run()