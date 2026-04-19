from sklearn.linear_model import LinearRegression
import numpy as np

def train_model(monthly_data):
    X = np.arange(len(monthly_data)).reshape(-1,1)
    y = monthly_data.values

    model = LinearRegression()
    model.fit(X, y)

    return model

def predict(model, monthly_data, steps=3):
    X_future = np.arange(len(monthly_data), len(monthly_data)+steps).reshape(-1,1)
    return model.predict(X_future)