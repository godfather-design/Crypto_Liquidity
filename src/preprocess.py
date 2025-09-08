import pandas as pd
import os

def run(in_file="data/CRYPTO16_17.csv", out_file="data/cleaned.csv"):
    if not os.path.exists(in_file):
        print(f"❌ Error: Input file not found at {in_file}")
        print("Please make sure the file is uploaded to the current directory.")
        return False

    df = pd.read_csv(in_file)

    # rename columns
    rename_map = {
        "1h": "pct_1h",
        "24h": "pct_24h",
        "7d": "pct_7d",
        "24h_volume": "volume"
    }
    df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns}, inplace=True)

    # drop unused cols
    for c in ["coin", "symbol", "date"]:
        if c in df.columns:
            df.drop(columns=[c], inplace=True)

    # fill missing values
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    df.to_csv(out_file, index=False)
    print("✅ Saved cleaned data to", out_file)
    return True

def test_preprocess():
    print("✅ Preprocessing script ran successfully!")

if __name__ == "__main__":
    if run():  # Only run test if preprocessing succeeded
        test_preprocess()
