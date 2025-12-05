import numpy as np
import random

class ThompsonBandit:
    def __init__(self, n_actions=3):
        self.alpha = np.ones(n_actions)
        self.beta = np.ones(n_actions)

    def choose_action(self):
        samples = np.random.beta(self.alpha, self.beta)
        return int(np.argmax(samples))

    def update(self, action, reward):
        self.alpha[action] += reward
        self.beta[action] += 1 - reward
