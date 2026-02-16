import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


df = pd.read_csv("Stress-Lysis.csv")


X = df[["Humidity", "Temperature", "Step count"]]
y = df["Stress Level"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LinearRegression()
model.fit(X_train, y_train)


y_pred = model.predict(X_test)


print("\nR2 Score:", r2_score(y_test, y_pred))
print("Weights:", model.coef_)
print("Bias:", model.intercept_)


plt.figure(figsize=(6,6))
plt.scatter(y_test, y_pred)
plt.plot([0, 2], [0, 2])
plt.xlabel("Actual Stress Level")
plt.ylabel("Predicted Stress Level")
plt.title("Actual vs Predicted Stress Level")
plt.show()


features = ["Humidity", "Temperature", "Step count"]
importance = model.coef_

plt.figure(figsize=(6,4))
sns.barplot(x=features, y=importance)
plt.title("Feature Importance")
plt.show()


residuals = y_test - y_pred

plt.figure(figsize=(6,4))
plt.scatter(y_pred, residuals)
plt.axhline(y=0)
plt.xlabel("Predicted Values")
plt.ylabel("Residuals")
plt.title("Residual Analysis")
plt.show()


print("\n------ Custom Stress Prediction ------")

humidity = float(input("Enter Humidity: "))
temperature = float(input("Enter Temperature: "))
steps = float(input("Enter Step Count: "))

custom_data = [[humidity, temperature, steps]]

prediction = model.predict(custom_data)

print("\nPredicted Stress Level (raw):", prediction[0])
print("Predicted Stress Level (rounded):", round(prediction[0]))
