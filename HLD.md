# High Level Design (HLD) – Cryptocurrency Liquidity Prediction

## Objective
The High Level Design describes the **overall system architecture**, the **data flow**, and the **major modules** of the Cryptocurrency Liquidity Prediction project.

---

##  System Architecture
The system is divided into the following layers:

1. **Data Layer**
   - Raw dataset (`CRYPTO16_17.csv`)
   - Processed datasets (`cleaned.csv`, `features.csv`)
   - Stored inside `/data` folder

2. **Processing Layer**
   - Preprocessing scripts (`preprocess.py`)
   - Feature Engineering scripts (`feature_engineering.py`)

3. **Model Layer**
   - Training script (`training_model.py`)
   - Trained models (`models/best_model.pkl`)

4. **Application Layer**
   - Streamlit app (`app_streamlit.py`)
   - Provides user-friendly interface for predictions

5. **Reports & Documentation Layer**
   - Reports (`reports/model_comparison.csv`, `final_report.md`)
   - Documentation (`README.md`, `HLD.md`, `LLD.md`)

---

## Workflow
1. **Data Collection**
   - Input: `CRYPTO16_17.csv`
   - Cleansed and stored as `cleaned.csv`

2. **Data Preprocessing**
   - Handling missing values
   - Renaming & formatting columns
   - Removing unnecessary fields

3. **Feature Engineering**
   - Adding moving averages (`MA_7`, `MA_30`)
   - Calculating volatility & liquidity ratio
   - Storing final dataset as `features.csv`

4. **Model Training**
   - Train multiple models (Linear Regression, Random Forest, XGBoost)
   - Evaluate using RMSE, R²
   - Save best model as `best_model.pkl`

5. **Deployment**
   - Streamlit app for real-time predictions
   - User inputs → Model predicts Liquidity Ratio

---

## High-Level Diagram (Conceptual)

```

+-----------------+       +-------------------+       +-------------------+
\|   Data Source   | --->  |  Preprocessing    | --->  | Feature Engineering|
\| CRYPTO16\_17.csv |       | clean, transform  |       |  MA, Volatility   |
+-----------------+       +-------------------+       +-------------------+
|
v
+-------------------+
\|   Model Training  |
\| Random Forest /   |
\| XGBoost           |
+-------------------+
|
v
+-------------------+
\|   Deployment      |
\| Streamlit App     |
+-------------------+

```

---

## Key Points
- **Separation of Concerns**: Each step (Preprocessing, Feature Engineering, Training, Deployment) is modular.  
- **Reusability**: Data pipelines can be reused with updated datasets.  
- **Scalability**: Can extend to more coins/datasets in future.  
- **Flexibility**: Any ML model can be plugged into the training stage.

------