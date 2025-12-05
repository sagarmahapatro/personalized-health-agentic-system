import pandas as pd
from sklearn.ensemble import RandomForestRegressor

class CausalITE:
    def __init__(self):
        self.treated = RandomForestRegressor()
        self.control = RandomForestRegressor()

    def fit(self, X, T, Y):
        self.treated.fit(X[T==1], Y[T==1])
        self.control.fit(X[T==0], Y[T==0])

    def estimate(self, x):
        return self.treated.predict([x])[0] - self.control.predict([x])[0]
