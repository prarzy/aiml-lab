
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=1
)

classes = np.unique(y_train)

mean = np.array([X_train[y_train == c].mean(axis=0) for c in classes])
var = np.array([X_train[y_train == c].var(axis=0) for c in classes])
prior = np.array([np.mean(y_train == c) for c in classes])

def predict(x):
    scores = [
        np.log(prior[i]) - 0.5 * np.sum(
            np.log(2 * np.pi * var[i]) + (x - mean[i])**2 / var[i]
        )
        for i in range(len(classes))
    ]

    return classes[np.argmax(scores)]

y_pred = np.array([predict(x) for x in X_test])

print("Accuracy:", np.mean(y_pred == y_test))
print("Predictions:", iris.target_names[y_pred])
