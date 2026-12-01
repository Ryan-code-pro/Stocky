import numpy as np
class LinearANN:

    def __init__(self):

        # Input layer
        self.input_size = 1

        #Weight and Biases
        self.weight = np.random.randn()
        self.bias = np.random.randn()
    #prediction layer
    def forward(self, X):
        predictions = self.weight * X + self.bias
        return predictions
    #loss calculation (MSE)
    def calculate_loss(self, predictions, actual):
        loss = np.mean((predictions-actual) ** 2)
        return loss
    def fit_scalers(self, X, y):

        self.X_mean = np.mean(X)
        self.X_std = np.std(X)

        self.y_mean = np.mean(y)
        self.y_std = np.std(y)
    def scale_data(self, X, y):

        X_scaled = (X - self.X_mean) / self.X_std
        y_scaled = (y - self.y_mean) / self.y_std

        return X_scaled, y_scaled
    def inverse_scale(self, predictions):
        return predictions * self.y_std + self.y_mean
    #self adjustment
    def train(self, X, y, learning_rate=0.0001, epochs=1000):
        self.fit_scalers(X,y)
        X, y = self.scale_data(X, y)
        
        for epoch in range(epochs):
            # Forward propagation
            predictions = self.forward(X)

            #Calculate error
            error = predictions - y

            #Calculate gradients
            weight_gradient = 2 * np.mean(error * X)
            bias_gradient = 2 * np.mean(error)

            #Update weigth and bias
            self.weight -= learning_rate * weight_gradient
            self.bias -= learning_rate * bias_gradient

            #Display training progress
            if epoch % 100 == 0:
                current_predictions = self.forward(X)
                loss = self.calculate_loss(current_predictions, y)
                print(f"Epoch: {epoch}, Loss: {loss:4f}")
    def predict(self, X):
        X = np.asarray(X, dtype = float)
        X_scaled = (X -self.X_mean) / self.X_std
        predictions_scaled = self.forward(X_scaled)
        predictions = self.inverse_scale(predictions_scaled)
        return predictions


