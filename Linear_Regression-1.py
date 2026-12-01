import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Generating synthetic dataset (replace with actual A and B values if available)
n = 100
A = np.random.rand(n, 1) * 100  # Random values between 0 and 100
B = 3 * A + 10 + np.random.randn(n, 1) * 10  # Linear relation with noise

# Splitting data into training and testing sets
A_train, A_test, B_train, B_test = train_test_split(A, B, test_size=0.2, random_state=42)

# Creating and training the model
model = LinearRegression()
model.fit(A_train, B_train)

# Making predictions
B_pred = model.predict(A_test)

# Model parameters
print(f"Intercept: {model.intercept_[0]}")
print(f"Slope: {model.coef_[0][0]}")

# Plotting the results
plt.scatter(A, B, color='blue', label='Actual data')
plt.plot(A_test, B_pred, color='red', linewidth=2, label='Regression line')
plt.xlabel('A values')
plt.ylabel('B values')
plt.title('Linear Regression on A vs B')
plt.legend()
plt.show()
