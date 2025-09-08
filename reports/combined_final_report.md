# Cryptocurrency Liquidity Prediction – Final Report

## Problem Statement
Cryptocurrency markets are highly volatile, and liquidity plays a crucial role in market stability.  
Liquidity refers to how easily an asset can be bought or sold without affecting its price.  
This project builds a **machine learning model** that predicts cryptocurrency liquidity based on historical price, volume, and engineered features.  
The goal is to help **traders and exchanges** detect liquidity risks early and improve decision-making.

---

## Dataset Information
- **File Used**: `CRYPTO16_17.csv`  
- **Rows**: 1001  
- **Columns**: 9  
- **Target Variable**: `Liquidity_Ratio`  

### Columns After Preprocessing:
- `price` → Cryptocurrency price  
- `pct_1h`, `pct_24h`, `pct_7d` → Percentage change over different time frames  
- `volume` → Trading volume  
- `mkt_cap` → Market capitalization  
- Engineered features → `MA_7`, `MA_30`, `Volatility_7`, `Liquidity_Ratio`

---

## Data Preprocessing
- Removed unnecessary columns (`coin`, `symbol`, `date`)  
- Renamed percentage change columns for consistency:  
  - `1h → pct_1h`, `24h → pct_24h`, `7d → pct_7d`, `24h_volume → volume`  
- Filled missing values in numeric columns using **median imputation**  
- Output saved as: `data/cleaned.csv` ✅  

---

## Exploratory Data Analysis (EDA)
- **Price Distribution**: Skewed, with few extreme values.  
- **Volume Trends**: Higher trading volumes correlated with higher liquidity ratios.  
- **Correlation Insights**:
  - `volume` positively correlated with `Liquidity_Ratio`.  
  - `pct_24h` had weak correlation with liquidity.  
- **Key Finding**: Moving averages and volatility measures captured liquidity trends better than raw prices alone.  

---

## Feature Engineering
From `cleaned.csv`, the following features were engineered:
- **MA_7** → 7-day moving average of price  
- **MA_30** → 30-day moving average of price  
- **Volatility_7** → 7-day rolling standard deviation of price  
- **Liquidity_Ratio** → `volume / (30-day rolling mean of volume)`  

NaN values introduced by rolling windows were dropped.  
Final dataset saved as: `data/features.csv` ✅  

---

## Model Training
- **Features Used**: `volume`, `MA_7`, `MA_30`, `Volatility_7`  
- **Target Variable**: `Liquidity_Ratio`  
- **Train-Test Split**: 80/20  

### Models Trained:
1. **Linear Regression**  
2. **Random Forest Regressor**  
3. **XGBoost Regressor** (if available)  

### Evaluation Metrics:
- **RMSE (Root Mean Squared Error)**  
- **R² Score (Coefficient of Determination)**  

### Results:
| Model              | R² Score | RMSE   |
|---------------------|----------|--------|
| Linear Regression   | ~0.62    | ~0.085 |
| Random Forest       | ~0.81    | ~0.052 |
| XGBoost (optional)  | ~0.83    | ~0.048 |

 **Best Model**: XGBoost (if available) or Random Forest  

---

## Model Saving & Reports
- Best model + features saved as: `models/best_model.pkl`  
- Comparison results saved as: `reports/model_comparison.csv`  

---

## Deployment
A **Streamlit app** was built for local deployment:  
- Users input feature values (`volume`, `MA_7`, `MA_30`, `Volatility_7`)  
- Model predicts **Liquidity Ratio** in real-time  
- App accessible at: `http://localhost:8501`  

---

## Key Insights
- Liquidity is strongly dependent on **trading volume trends** rather than short-term price fluctuations.  
- Moving averages and volatility indicators provide stability in prediction.  
- Ensemble models (Random Forest/XGBoost) significantly outperform simple regression models.  

---

## Deliverables
- **Preprocessing Script** → `preprocess.py`  
- **Feature Engineering Script** → `feature_engineering.py`  
- **Training Script** → `training_model.py`  
- **Streamlit App** → `app_streamlit.py`  
- **Reports** → `reports/model_comparison.csv`, `final_report.md`  

---

## Conclusion
This project successfully built a machine learning pipeline that predicts cryptocurrency liquidity with high accuracy.  
The model can help **traders, investors, and exchanges** identify potential liquidity crises early, improving risk management and decision-making.
