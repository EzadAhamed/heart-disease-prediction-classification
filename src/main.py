from preprocess import load_data, preprocess_data
from train import train_model
from evaluate import evaluate_model

import joblib



df = load_data("data/heart.csv")



x_train, x_test, y_train, y_test, scaler = preprocess_data(df)



model = train_model(x_train, y_train)



evaluate_model(model, x_test, y_test)



joblib.dump(model, "models/best_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("\nModel Saved Successfully!")