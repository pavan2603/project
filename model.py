import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("house_data.csv")

# Features and target
X = data[['area', 'rooms']]
y = data['price']

# Train model
model = LinearRegression()
model.fit(X, y)

def predict_price(area, rooms):
    prediction = model.predict([[area, rooms]])
    return round(prediction[0], 2)
