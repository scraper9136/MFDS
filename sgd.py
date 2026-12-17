from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score


X, y = make_classification(
    n_samples=200, n_features=4, n_informative=2, n_redundant=0, random_state=42
)


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

sgd = SGDClassifier(loss="log_loss", learning_rate="optimal", max_iter=1000, random_state=42)
sgd.fit(X_train, y_train)
predictions = sgd.predict(X_test)
print("SGD Accuracy:", accuracy_score(y_test, predictions))
print("Model Weights (Coefficients):", sgd.coef_)
print("Model Bias (Intercept):", sgd.intercept_)