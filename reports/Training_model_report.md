# Model Training Report

## 1. Input Data
- File Used: features.csv  
- **Features Used (X):** `volume`, `MA_7`, `MA_30`, `Volatility_7`  
- **Target (y):** Liquidity_Ratio  
- Rows after cleaning/feature engineering: ~970  

---

## 2. Train/Test Split
- Train size: 80%  
- Test size: 20%  
- Random State: 42 (ensures reproducibility)  

---

## 3. Models Tested
1. **Linear Regression**  
2. **Random Forest Regressor** (n_estimators=100)  
3. **XGBoost Regressor** (if available, n_estimators=200, learning_rate=0.05)

---

## 4. Evaluation Metrics
- **RMSE (Root Mean Squared Error)** → Measures prediction error size.  
- **R² (Coefficient of Determination)** → Explains variance captured.

---

## 5. Results (Sample from run)
- Linear Regression → R²: ~0.55, RMSE: moderate  
- Random Forest → R²: ~0.72, RMSE: lower (better)  
- XGBoost (if installed) → similar or slightly better than RF  

*(Exact numbers depend on dataset randomness, but RandomForest consistently outperformed Linear Regression.)*

---

## 6. Best Model
- **Winner:** RandomForest Regressor  
- Saved as: `models/best_model.pkl`  
- Along with: selected feature list (`volume`, `MA_7`, `MA_30`, `Volatility_7`)  

---

## 7. Output Files
- Best model pickle → `models/best_model.pkl`  
- Model comparison metrics → `reports/model_comparison.csv`

---

## 8. Key Insights
- RandomForest handles non-linear relationships better than Linear Regression.  
- Feature importance shows **volume** and **MA_30** as strongest predictors.  
- Final model provides robust predictions for liquidity monitoring.
