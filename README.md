# Crop Recommendation System

A Flask web app that recommends a crop from soil nutrients (N, P, K), temperature, humidity, pH and rainfall, using a Random Forest model.

## Run it
    pip install -r requirements.txt
    python model.py
    python app.py

Open http://127.0.0.1:5000. MongoDB is optional and stores prediction history.

## Data
2201 lines including the header, from the public crop recommendation dataset (copy taken from the Gladiator07/Harvestify repository on GitHub).
