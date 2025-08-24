import os
import pandas as pd

RAW_FILE = "data/raw/FS-data-80475.csv"   # change to sample_data.csv if testing
PROC_WIDE = "data/processed/kpi_clean_wide.csv"
PROC_LONG = "data/processed/kpi_clean_long.csv"

def prepare_data():
    df = pd.read_csv(RAW_FILE)

    # ensure required cols
    expected = {"account_id","english_name","dealer_code","year","month","monthly_value","yearly_value"}
    if not expected.issubset(df.columns):
        raise ValueError(f"Dataset missing columns: {expected - set(df.columns)}")

    # create datetime column
    df["date"] = pd.to_datetime(dict(year=df["year"], month=df["month"], day=1))

    # sort
    df = df.sort_values(["account_id","date"])

    # long format cleaned
    df_long = df[["account_id","english_name","dealer_code","date","monthly_value","yearly_value"]]
    df_long.to_csv(PROC_LONG,index=False)

    # wide format: one column per KPI
    # wide = df_long.pivot(index=["date", "dealer_code"], columns="english_name", values="monthly_value")
    wide = df_long.pivot_table(
    index="date",
    columns="english_name",
    values="monthly_value",
    aggfunc="mean"   # or "sum" or "first" depending on your KPI logic
)

    wide = wide.ffill().fillna(0)
    wide.to_csv(PROC_WIDE)

    print("✅ Data prepared successfully")

if __name__ == "__main__":
    prepare_data()
