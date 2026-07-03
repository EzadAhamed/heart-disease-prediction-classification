from predict import predict

patient = [
63,
1,
3,
145,
233,
1,
0,
150,
0,
2.3,
0,
0,
2
]

prediction, probability = predict(patient)

if prediction[0] == 1:
    print("Heart Disease Detected")
else:
    print("No Heart Disease")

print(f"Probability : {probability[0][1]*100:.2f}%")