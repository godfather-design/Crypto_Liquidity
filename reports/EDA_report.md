# Exploratory Data Analysis (EDA) Report

## 1. Dataset Overview
- **File Used**: CRYPTO16_17.csv  
- **Rows**: 1001  
- **Columns**: 9  
- **Target Variable**: Liquidity_Ratio (derived later in Feature Engineering)

### Initial Columns
- `price` → Cryptocurrency price in USD  
- `1h` → % price change in last 1 hour  
- `24h` → % price change in last 24 hours  
- `7d` → % price change in last 7 days  
- `24h_volume` → Trading volume in 24 hours  
- `mkt_cap` → Market capitalization  
- `coin`, `symbol`, `date` → Dropped as identifiers/non-numeric  

### After Preprocessing
- Columns: `price`, `pct_1h`, `pct_24h`, `pct_7d`, `volume`, `mkt_cap`

---

## 2. Missing Values
- Missing values found in numerical columns.  
- Strategy: Filled with **median values** (robust against outliers).

---

## 3. Duplicates
- No duplicate rows detected.

---

## 4. Summary Statistics
- `price`: Ranges from very small (penny crypto) to large caps.  
- `volume`: Highly skewed with spikes (common in crypto).  
- `mkt_cap`: Strongly correlated with `price` and `volume`.

---

## 5. Correlations
- **Price vs Market Cap** → High positive correlation.  
- **Volume vs Liquidity** → Moderate positive correlation.  
- **Pct Changes (1h, 24h, 7d)** → Weak direct correlation, but useful for volatility.

---

## 6. Outliers
- Significant outliers in `volume` and `price` due to pump-and-dump spikes.  
- Left as-is since outliers are meaningful in crypto.

---

## 7. Key Insights
- Liquidity is influenced more by **volume** and **market capitalization**.  
- Volatility patterns (1h/24h/7d changes) give useful early warnings.  
- Median filling ensured stable input without biasing mean values.
