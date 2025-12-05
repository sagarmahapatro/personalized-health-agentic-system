from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from causal.ite_model import CausalITE
from causal.bandit import ThompsonBandit

app = FastAPI()
ite_model = CausalITE()
bandit = ThompsonBandit()

@app.post("/recommend")
def recommend(features: dict):
    x = np.array(list(features.values()))
    effect = ite_model.estimate(x)
    
    action = bandit.choose_action()
    actions = ["exercise", "diet", "walking"]
    
    return {
        "treatment": actions[action],
        "effect_estimate": float(effect)
    }
