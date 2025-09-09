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
- Here, i have merge the both files provided in the link in orede to have more done to compare. 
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
│── app.py                 # Entry point for Streamlit app
│── requirements.txt       # Python dependencies
│── setup.py               # Package setup file
│── README.md              # Project documentation
│
├── config/
│   └── config.py          # Centralized configuration (paths, settings)
│
├── data/
│   └── feature.csv        # Input dataset
│
├── logs/
│   └── app.log            # App logs
│
├── models/
│   └── best\_model.pkl     # Trained ML model
│
├── reports/
│   ├── metrics.json       # Model evaluation reports
│   ├── model\_comparison.csv
│   ├── HLD.md             # High-Level Design
│   ├── LLD.md             # Low-Level Design
│   └── Final\_Report.md
│
├── scripts/
│   └── train\_model.py     # Script to train and save the model
│
├── src/
│   ├── app\_streamlit.py   # Streamlit app logic
│   ├── feature\_engineering.py # Feature engineering functions
│   ├── preprocess.py      # Data preprocessing utilities
│   └── training\_models.py # Model training utilities
│
└── utils/
└── logger.py          # Logging utility

````

---

## Installation & Setup

### 1️ Clone Repository (or Download Zip)
```bash
git clone https://github.com/godfather-design/Crypto_Liquidity.git
cd Crypto-Liquidity
````

### 2️ Create Virtual Environment

```bash
python -m venv crypto_liquidity
```

### 3️ Activate Environment

* **Windows (PowerShell):**

  ```bash
  .\crypto_liquidity\Scripts\activate
  ```
* **Linux/Mac:**

  ```bash
  source crypto_liquidity/bin/activate
  ```

### 4️ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Train Model

```bash
python scripts/train_model.py
```

* Model will be saved to: `models/best_model.pkl`
* Evaluation metrics will be stored in: `reports/metrics.json`

### Run Streamlit App

```bash
streamlit run app.py
```

* Local URL: `http://localhost:8501`
* Network URL: `http://<your-ip>:8501`

---

## Model Performance

* Models tested: Linear Regression, Random Forest, XGBoost.
* Metrics: **R² Score**, **RMSE**.
* Best model saved in: `models/best_model.pkl`
* Model comparison results in: `reports/model_comparison.csv`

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

## Tech Stack

* **Python 3.8+**
* **Pandas, NumPy** (data handling)
* **Scikit-learn** (ML model training)
* **XGBoost, Random Forest**
* **Joblib** (model persistence)
* **Streamlit** (interactive UI)

---

## Logging

All app interactions and predictions are logged in:

```
logs/app.log
```

---

## Author

**Ritesh Kumar**
 \[[riteshr2140@gmail.com](mailto:riteshr2140@gmail.com)]

---

## License

This project is licensed under the MIT License.