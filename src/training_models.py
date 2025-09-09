import pandas as pd
import joblib
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

try:
    from xgboost import XGBRegressor
    XGB_AVAILABLE = True
except Exception:
    XGB_AVAILABLE = False

# Import project config
from config.config import DATA_PATH, MODEL_PATH, REPORTS_DIR


def train_model():
    """
    Train multiple ML models, evaluate them, and save the best one.
    """
    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Features
    feature_cols = [c for c in ["volume", "MA_7", "MA_30", "Volatility_7"] if c in df.columns]
    if not feature_cols:
        raise ValueError("No valid feature columns found in dataset!")

    # Target
    if "Liquidity_Ratio" not in df.columns:
        raise ValueError("Target column 'Liquidity_Ratio' not found in dataset!")
    y = df["Liquidity_Ratio"]
    X = df[feature_cols]

    # Train/Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, shuffle=True
    )

    # Models to compare
    models = {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(n_estimators=100, random_state=42),
    }
    if XGB_AVAILABLE:
        models["XGBoost"] = XGBRegressor(
            n_estimators=200, learning_rate=0.05, random_state=42, verbosity=0
        )

    best_r2 = -np.inf
    best_model = None
    best_name = None
    results = {}

    # Train and evaluate
    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        rmse = mean_squared_error(y_test, preds, squared=False)
        r2 = r2_score(y_test, preds)
        results[name] = {"r2": r2, "rmse": rmse}
        print(f"{name} -> R2: {r2:.4f}, RMSE: {rmse:.4f}")

        if r2 > best_r2:
            best_r2 = r2
            best_model = model
            best_name = name

    # Save best model
    joblib.dump({"model": best_model, "features": feature_cols}, MODEL_PATH)
    print(f" Saved best model ({best_name}) to {MODEL_PATH}")

    # Save results
    pd.DataFrame(results).T.to_csv(f"{REPORTS_DIR}/model_comparison.csv")
    print(f" Saved comparison to {REPORTS_DIR}/model_comparison.csv")

    return best_model, results


if __name__ == "__main__":
    train_model()
