from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


def evaluate_model(model, x_test, y_test):

    predictions = model.predict(x_test)

    print("=" * 40)
    print("Model Evaluation")
    print("=" * 40)

    print(f"Accuracy : {accuracy_score(y_test, predictions):.2f}")

    print("\nConfusion Matrix")
    print(confusion_matrix(y_test, predictions))

    print("\nClassification Report")
    print(classification_report(y_test, predictions))