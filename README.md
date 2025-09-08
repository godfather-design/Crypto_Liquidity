# Cryptocurrency Liquidity Prediction for Market Stability

## Problem Statement
Cryptocurrency markets are highly volatile, and liquidity plays a crucial role in market stability.  
Liquidity refers to the ease with which assets can be bought or sold without significantly impacting the price.  
A lack of liquidity can lead to increased price fluctuations and market instability.

This project builds a **machine learning model** to predict cryptocurrency liquidity levels based on market factors such as trading volume, volatility, and moving averages.  
The goal is to detect liquidity crises early so that traders and exchanges can manage risks effectively.

---

## Dataset
- Historical cryptocurrency price and trading volume data (2016–2017).  
- Source: [Google Drive Dataset](https://drive.google.com/drive/folders/10BRgPip2Zj_56is3DilJCowjfyT6E9AM)  

---

## Project Workflow
1. **Data Collection** – Gathered historical price & volume data.  
2. **Data Preprocessing** – Cleaned dataset, handled missing values, normalized features.  
3. **Exploratory Data Analysis (EDA)** – Trends, correlations, and patterns.  
4. **Feature Engineering** – Created new features:
   - `MA_7` (7-day moving average)  
   - `MA_30` (30-day moving average)  
   - `Volatility_7`  
   - `Liquidity_Ratio`  
5. **Model Training** – Linear Regression, Random Forest, and XGBoost.  
6. **Model Evaluation** – Compared models using **RMSE** and **R² Score**.  
7. **Deployment** – Interactive prediction app built using **Streamlit**.  

---

## Project Structure
```

Crypto-Liquidity/
│── data/                  # Dataset
│── models/                # Trained models
│── reports/               # EDA, HLD, LLD, Final Report
│── src/                   # Python source code
│    ├── preprocess.py
│    ├── feature\_engineering.py
│    ├── training\_models.py
│    ├── app\_streamlit.py
│── requirements.txt       # Dependencies
│── README.md              # Project documentation

````

---

## Installation & Setup

### 1. Clone Repository (or Download Zip)
```bash
git clone https://github.com/godfather-design/Crypto_Liquidity.git
cd crypto-liquidity
````

### 2. Create Virtual Environment

```bash
python -m venv crypto_liquidity
```

### 3. Activate Environment

* **Windows (PowerShell):**

  ```bash
  .\crypto_liquidity\Scripts\activate
  ```
* **Linux/Mac:**

  ```bash
  source crypto_liquidity/bin/activate
  ```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Project

### Train Model

```bash
python src/training_models.py
```

### Run Streamlit App

```bash
streamlit run src/app_streamlit.py
```

---

## Model Performance

* Models tested: Linear Regression, Random Forest, XGBoost.
* Metrics: **R² Score**, **RMSE**.
* Best model saved in `models/best_model.pkl`.
* Comparison available in `reports/model_comparison.csv`.

---

## Deliverables

* Cleaned & processed dataset
* Feature-engineered data
* Trained ML model (`best_model.pkl`)
* EDA Report
* HLD & LLD Documents
* Final Report with key insights
* Streamlit app for local deployment

---

## Author

**Ritesh Kumar**
[riteshr2140@gmail.com]