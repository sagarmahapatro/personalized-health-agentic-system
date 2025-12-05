import joblib
import xgboost as xgb
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from pathlib import Path

# --- 1. Define Target Path ---
# Define the exact path where the model needs to be saved
MODEL_PATH = Path("model") / "diagnostic_agent" / "model" / "diagnostic_xgb.pkl"

# --- 2. Generate Dummy Data ---
# Create a small, random binary classification dataset (simulates patient data)
X, y = make_classification(
    n_samples=50,       # Very small sample size
    n_features=5,       # 5 generic features (e.g., Age, Vitals, Lab A, Lab B)
    n_classes=2,        # Binary diagnosis (e.g., Disease vs. No Disease)
    random_state=42
)

# Split for training (optional, but necessary for a proper fit)
X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, random_state=42)

# --- 3. Train Minimal XGBoost Model ---
# Initialize and train a minimal XGBoost classifier
# NOTE: We must use the Scikit-learn API wrapper (XGBClassifier) for joblib to work smoothly.
dummy_model = xgb.XGBClassifier(
    n_estimators=10,        # Very few trees for speed
    max_depth=2,
    use_label_encoder=False,
    eval_metric='logloss',
    random_state=42
)
print("Training minimal XGBoost model...")
dummy_model.fit(X_train, y_train)
print("Training complete.")

# --- 4. Serialize and Save with Joblib ---
try:
    # Ensure the model directory exists
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Save the trained model object using joblib
    joblib.dump(dummy_model, MODEL_PATH)
    
    print("-" * 50)
    print(f"✅ Success! Dummy model saved to: {MODEL_PATH.resolve()}")
    print("-" * 50)

except Exception as e:
    print(f"❌ Error during model saving: {e}")