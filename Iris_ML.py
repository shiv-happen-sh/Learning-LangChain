from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn import metrics

iris = load_iris()

X = iris.data
y = iris.target

feature_names = iris.feature_names
target_names = iris.target_names

print("Feature names:", feature_names) 
print("Target names:", target_names) 

print("\nType of X is:", type(X)) 

print("\nFirst 5 rows of X:\n", X[:5])
print("\nFirst 5 columns of y:\n", y[:5])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.4, random_state = 1)

print("X_train Shape:",  X_train.shape)
print("X_test Shape:", X_test.shape)
print("Y_train Shape:", y_train.shape)
print("Y_test Shape:", y_test.shape)

log_reg = LogisticRegression(max_iter = 200)
log_reg.fit(X_train, y_train)

y_pred = log_reg.predict(X_test)

print("Logistic Regression model accuracy:", metrics.accuracy_score(y_test, y_pred))

X_test_custom = [[1.4, 2. , 3. , 6.7]]

y_pred_custom = log_reg.predict(X_test_custom)
print(y_pred_custom)
