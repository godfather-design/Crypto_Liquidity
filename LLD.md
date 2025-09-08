# Low Level Design (LLD) – Cryptocurrency Liquidity Prediction

## Objective
The Low Level Design provides **detailed implementation details** of each script, including function definitions, inputs, outputs, and workflow.

---

## 1. Preprocessing (`preprocess.py`)

### Functions
- **`run(in_file, out_file)`**
  - **Input:** Raw CSV file (`CRYPTO16_17.csv`)
  - **Output:** Cleaned CSV file (`cleaned.csv`)
  - **Logic:**
    1. Check if file exists
    2. Rename columns (`1h` → `pct_1h`, etc.)
    3. Drop unused columns (`coin`, `symbol`, `date`)
    4. Fill missing numeric values with median
    5. Save cleaned file

- **`test_preprocess()`**
  - Prints success message if preprocessing runs without error

---

## 2. Feature Engineering (`feature_engineering.py`)

### Functions
- **`run(in_file, out_file)`**
  - **Input:** Cleaned CSV (`cleaned.csv`)
  - **Output:** Features CSV (`features.csv`)
  - **Logic:**
    1. Check if `price` column exists
    2. Sort data and reset index
    3. Create features:
       - `MA_7`: 7-day moving average of price
       - `MA_30`: 30-day moving average of price
       - `Volatility_7`: 7-day rolling standard deviation
       - `Liquidity_Ratio`: `volume / avg(volume, 30d)`
    4. Drop rows with NaN values
    5. Save features file

- **`test_feature_engineering()`**
  - Prints success message if feature engineering runs without error

---

## 3. Model Training (`training_model.py`)

### Functions
- **`run(in_file, out_model)`**
  - **Input:** Features CSV (`features.csv`)
  - **Output:** Trained model (`best_model.pkl`) + model comparison report
  - **Logic:**
    1. Define **features** (`volume`, `MA_7`, `MA_30`, `Volatility_7`)
    2. Define **target** (`Liquidity_Ratio`)
    3. Split dataset into **train/test**
    4. Train multiple models:
       - Linear Regression
       - Random Forest
       - (Optional) XGBoost
    5. Evaluate models using:
       - RMSE
       - R²
    6. Save the best model + feature list using joblib
    7. Export results to `reports/model_comparison.csv`

---

## 4. Deployment (`app_streamlit.py`)

### Components
- Load trained model (`best_model.pkl`)
- Collect user input via `st.number_input`
- Convert input into DataFrame
- Predict liquidity using trained model
- Display prediction in Streamlit UI

---

## 5. Data Flow (Detailed)

```

\[Raw Data] --> preprocess.py --> cleaned.csv
\--> feature\_engineering.py --> features.csv
\--> training\_model.py --> best\_model.pkl
\--> app\_streamlit.py --> User Prediction

```

---

## Key Design Decisions
- **Median Imputation** chosen for missing values (robust against outliers).
- **Rolling Windows** used for capturing short/long-term price trends.
- **Random Forest** expected to perform better due to non-linear relationships.
- **Streamlit** chosen for quick deployment and interactivity.
