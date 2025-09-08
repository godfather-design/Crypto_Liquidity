import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

try:
    from xgboost import XGBRegressor
    XGB_AVAILABLE = True
except Exception:
    XGB_AVAILABLE = False


def run(in_file="data/features.csv", out_model="models/best_model.pkl"):
    # Load dataset
    df = pd.read_csv(in_file)

    # ✅ Features (independent variables)
    feature_cols = [c for c in ["volume", "MA_7", "MA_30", "Volatility_7"] if c in df.columns]

    # ✅ Target (dependent variable → what we want to predict)
    y = df["Liquidity_Ratio"]

    X = df[feature_cols]

    # Train/Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, shuffle=True
    )

    # Models to compare
    models = {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(n_estimators=100, random_state=42)
    }
    if XGB_AVAILABLE:
        models["XGBoost"] = XGBRegressor(
            n_estimators=200, learning_rate=0.05, random_state=42, verbosity=0
        )

    best_r2 = -np.inf
    best_model = None
    best_name = None
    results = {}

    # Train and evaluate models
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

    # ✅ Save best model + feature list
    joblib.dump({"model": best_model, "features": feature_cols}, out_model)
    print(f"✅ Saved best model ({best_name}) to {out_model}")

    # Save comparison results
    pd.DataFrame(results).T.to_csv("reports/model_comparison.csv")
    print("📊 Saved comparison to reports/model_comparison.csv")


if __name__ == "__main__":
    run()
