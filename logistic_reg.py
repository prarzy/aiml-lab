
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logistic_regression(X, y, lr=0.1, iterations=5000):
    weights = np.zeros(X.shape[1])

    for _ in range(iterations):
        h = sigmoid(X @ weights)
        weights -= lr * (X.T @ (h - y)) / len(y)

    return weights

iris = load_iris()
X = iris.data[:, :2]
y = (iris.target != 0).astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

weights = logistic_regression(X_train, y_train)

y_pred = (sigmoid(X_test @ weights) >= 0.5).astype(int)

print("Accuracy:", np.mean(y_pred == y_test))
print("Predicted values:", y_pred)
