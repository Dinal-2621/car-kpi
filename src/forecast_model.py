import pandas as pd
from prophet import Prophet
import os

PROC_WIDE = "data/processed/kpi_clean_wide.csv"
RESULTS = "data/processed/forecast_results.csv"

def forecast_all():
    df = pd.read_csv(PROC_WIDE, index_col=0, parse_dates=True)
    forecasts = []

    for kpi in df.columns:
        kpi_df = df[[kpi]].reset_index()
        kpi_df.columns = ["ds","y"]

        model = Prophet()
        model.fit(kpi_df)

        future = model.make_future_dataframe(periods=3, freq="M")
        forecast = model.predict(future)
        forecast["kpi"] = kpi

        forecasts.append(forecast[["ds","yhat","yhat_lower","yhat_upper","kpi"]])

    result = pd.concat(forecasts)
    os.makedirs("data/processed", exist_ok=True)
    result.to_csv(RESULTS,index=False)
    print("✅ Forecasts saved")

if __name__=="__main__":
    forecast_all()
