# evaluate.py
import pandas as pd
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
import numpy as np
import os

PROC_WIDE = "data/processed/kpi_clean_wide.csv"
RESULTS = "data/processed/forecast_results.csv"
ACCURACY_RESULTS = "data/processed/accuracy_results.csv"

def calculate_accuracy():
    """
    Calculates the Root Mean Squared Error (RMSE) and Mean Absolute Percentage Error (MAPE)
    for each KPI and saves the results.
    """
    # Load the data
    try:
        df_wide = pd.read_csv(PROC_WIDE, index_col=0, parse_dates=True)
        forecasts_df = pd.read_csv(RESULTS)
        forecasts_df["ds"] = pd.to_datetime(forecasts_df["ds"])
    except FileNotFoundError:
        print("❌ Error: Missing data files. Please run data_prep.py and forecast_model.py first.")
        return

    accuracy_results = []
    
    # Iterate through each unique KPI in the forecasts
    for kpi in forecasts_df["kpi"].unique():
        # Filter historical and forecast data for the current KPI
        historical = df_wide[[kpi]].reset_index()
        historical.columns = ["ds", "y"]
        forecast = forecasts_df[forecasts_df["kpi"] == kpi].copy()
        
        # Merge on the date column to align predictions with actuals
        comparison_df = pd.merge(historical, forecast, on="ds")
        
        # Calculate RMSE.
        try:
            mse = mean_squared_error(comparison_df["y"], comparison_df["yhat"])
            rmse = np.sqrt(mse)
        except ValueError:
            rmse = np.nan

        # Calculate MAPE.
        # Handle division by zero for actual values of 0.
        try:
            comparison_df['y_for_mape'] = np.where(comparison_df['y'] == 0, np.nan, comparison_df['y'])
            mape = mean_absolute_percentage_error(comparison_df["y_for_mape"].dropna(), comparison_df["yhat"].loc[comparison_df["y_for_mape"].dropna().index]) * 100
        except ValueError:
            mape = np.nan

        accuracy_results.append({"kpi": kpi, "rmse": rmse, "mape_pct": mape})
    
    accuracy_df = pd.DataFrame(accuracy_results)
    
    # Ensure the directory exists and save the results
    os.makedirs("data/processed", exist_ok=True)
    accuracy_df.to_csv(ACCURACY_RESULTS, index=False)
    print("✅ Accuracy results saved successfully.")

if __name__ == "__main__":
    calculate_accuracy()
