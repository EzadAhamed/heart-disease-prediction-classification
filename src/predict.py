import joblib

model = joblib.load("models/best_model.pkl")

scaler = joblib.load("models/scaler.pkl")


def predict(patient):

    patient = scaler.transform([patient])

    prediction = model.predict(patient)

    probability = model.predict_proba(patient)

    return prediction, probability