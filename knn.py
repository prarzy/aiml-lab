import numpy as np
from collections import Counter
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

def knn(X_train, y_train, point, k=3):
    distances = np.sqrt(np.sum((X_train - point) ** 2, axis=1))
    nearest = np.argsort(distances)[:k]
    return Counter(y_train[nearest]).most_common(1)[0][0]

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

predictions = [knn(X_train, y_train, p) for p in X_test]
print("Accuracy:", np.mean(predictions == y_test))

sl = float(input("Sepal length: "))
sw = float(input("Sepal width: "))
pl = float(input("Petal length: "))
pw = float(input("Petal width: "))

point = np.array([sl, sw, pl, pw])
pred = knn(X, y, point)

print("Predicted flower:", iris.target_names[pred])
