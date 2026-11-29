import matplotlib.pyplot as plt

from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

import numpy as np
class LinearANN:

    def __init__(self):

        # Input layer
        self.input_size = 1

        #Weight and Biases
        self.weight = np.random.randn()
        self.bias = np.randome.randn()

    def forward(self, X):
        predictions = self.weight * X + self.bias
        return predictions

