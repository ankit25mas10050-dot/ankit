import pandas as pd
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# Data load aur model train
iris = load_iris()
X, y = iris.data, iris.target
model = LogisticRegression(max_iter=200)
model.fit(X, y)

print("✅ Model Training Successful!")
print(f"Sample Prediction: {model.predict([X[0]])}")