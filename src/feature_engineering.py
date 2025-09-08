import pandas as pd

def run(in_file="data/cleaned.csv", out_file="data/features.csv"):
    df = pd.read_csv(in_file)

    # Ensure price column exists
    if "price" not in df.columns:
        raise ValueError("No 'price' column found in cleaned CSV")

    # Sort and reset index
    df = df.sort_index().reset_index(drop=True)

    # Moving averages & volatility
    df["MA_7"] = df["price"].rolling(window=7).mean()
    df["MA_30"] = df["price"].rolling(window=30).mean()
    df["Volatility_7"] = df["price"].rolling(window=7).std()

    # Liquidity ratio
    if "volume" in df.columns:
        df["Liquidity_Ratio"] = df["volume"] / (df["volume"].rolling(window=30).mean())
    else:
        df["Liquidity_Ratio"] = df["price"] / (df["price"].rolling(window=30).mean())

    # Drop rows with NaNs (from rolling)
    df = df.dropna().reset_index(drop=True)

    df.to_csv(out_file, index=False)
    print("✅ Saved features to", out_file)
    return True

def test_feature_engineering():
    print("✅ Feature Engineering script ran successfully!")

if __name__ == "__main__":
    if run():   # Only test if feature engineering succeeded
        test_feature_engineering()