# Feature Engineering Report

## 1. Input Data
- File Used: cleaned.csv  
- Rows: 1001 → reduced to ~970 after rolling features (due to NaN removal).  
- Columns: `price`, `pct_1h`, `pct_24h`, `pct_7d`, `volume`, `mkt_cap`

---

## 2. Features Created

### Rolling Features
- `MA_7` → 7-day moving average of price (short-term trend).  
- `MA_30` → 30-day moving average of price (long-term trend).  
- `Volatility_7` → 7-day rolling standard deviation of price (short-term volatility).

### Liquidity Indicator
- `Liquidity_Ratio` = `volume` ÷ 30-day average volume  
- Captures trading activity compared to historical norms.  
- Used as **target variable** in training.

---

## 3. Processing Steps
- Data sorted and index reset.  
- Rolling windows applied → dropped rows with NaN values.  
- Final file: `features.csv` with engineered columns.

---

## 4. Final Features for Model Training
- **Independent Variables (X):**  
  - `volume`  
  - `MA_7`  
  - `MA_30`  
  - `Volatility_7`  

- **Dependent Variable (y):**  
  - `Liquidity_Ratio`

---

## 5. Key Insights
- Rolling averages smoothen noise and highlight liquidity cycles.  
- Liquidity ratio is normalized, reducing effect of extreme spikes.  
- Features provide both trend (MA) and risk (volatility) signals.
