import numpy as np
import pandas as pd

df = pd.read_csv(r"C:\Users\ShivanshAgrawal\OneDrive\Desktop\Projects\ML\Housing.csv")

parameters = np.zeros((13, 1))

features = df.drop('price', axis = 1).to_numpy().reshape(545, 13)
mean = features.mean(axis = 0)
std = features.std(axis = 0)

mean[0] = 0
std[0] = 1

features = (features - mean) / std

target = df['price'].to_numpy().reshape(545, 1)

target = (target - target.mean()) / target.std()

learning_rate = 0.2

count = 0

while(count < 1000):
    predicted_value = np.dot(features, parameters)
    cost = np.array(predicted_value - target)
    parameters = parameters - (learning_rate / 545) * np.dot(features.T, cost)
    count += 1
    if(count % 100 == 0):
        print(np.mean(cost ** 2))

