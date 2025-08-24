import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

# Load the prepared and forecasted data
try:
    df_wide = pd.read_csv("data/processed/kpi_clean_wide.csv", index_col=0, parse_dates=True)
    forecast_df = pd.read_csv("data/processed/forecast_results.csv")
    forecast_df["ds"] = pd.to_datetime(forecast_df["ds"])
    accuracy_df = pd.read_csv("data/processed/accuracy_results.csv")
except FileNotFoundError:
    st.error("Data files not found. Please ensure 'data_prep.py' and 'forecast_model.py' have been run.")
    st.stop()

# Function to find the actual column name based on a keyword
def find_kpi_column(df, keyword):
    """Finds the first column in the DataFrame that contains the keyword (case-insensitive)."""
    for col in df.columns:
        if keyword.lower() in col.lower():
            return col
    return None

# --- KPI Selection and Forecast Plot ---
st.title("🚗 Dealership KPI Forecast Dashboard")
st.markdown("### Powered by What-If Analysis")

# Get a list of all KPIs from the wide DataFrame
all_kpis = df_wide.columns.tolist()

# Selectbox for the forecast plot
st.subheader("Monthly KPI Forecast")
kpi = st.selectbox("Choose a KPI to view its forecast:", all_kpis)

# Get historical and forecasted data for the selected KPI
hist = df_wide[[kpi]].copy()
hist.columns = ["y"]
hist["ds"] = hist.index
pred = forecast_df[forecast_df["kpi"] == kpi].copy()

# Plot the forecast
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(hist["ds"], hist["y"], label="History", color='blue')
ax.plot(pred["ds"], pred["yhat"], linestyle="--", label="Forecast", color='red')
ax.fill_between(pred["ds"], pred["yhat_lower"], pred["yhat_upper"], color='red', alpha=0.3)
ax.set_title(f"Forecast for {kpi}")
ax.set_xlabel("Date")
ax.set_ylabel("Value")
ax.legend()
st.pyplot(fig)


# --- What-If Analysis Section ---
st.markdown("---")
st.header("🔮 What-If Scenario Analysis")
st.markdown("Change a 'driver' KPI to see how it affects a 'dependent' KPI.")

# Define the KPI relationships using keywords
# The code will find the actual column names from the data
kpi_relationships_keywords = {
    "Sales": "Profit",
    "Invoices": "Sales",
    "Invoices": "Profit",
}

# Add a selectbox for the driver KPI
driver_kpi_keyword = st.selectbox("Select the 'Driver' KPI (by keyword):", list(kpi_relationships_keywords.keys()))

# Dynamically find the full column names based on keywords
driver_kpi_full_name = find_kpi_column(df_wide, driver_kpi_keyword)
dependent_kpi_full_name = find_kpi_column(df_wide, kpi_relationships_keywords[driver_kpi_keyword])

if not driver_kpi_full_name or not dependent_kpi_full_name:
    st.error("Could not find the driver or dependent KPI in the dataset. Please check your data.")
else:
    st.info(f"The selected driver KPI is **{driver_kpi_full_name}**. "
            f"We will analyze its effect on **{dependent_kpi_full_name}**.")

    # Add a slider for the percentage change
    pct_change = st.slider(f"Percentage Change in '{driver_kpi_full_name}':", -20, 20, 0)

    # Function to perform the what-if analysis and plot
    def what_if_analysis(driver_kpi, dependent_kpi, pct_change):
        # Prepare the data for regression
        X = df_wide[[driver_kpi]].values.reshape(-1, 1)  # Driver KPI as the feature
        y = df_wide[dependent_kpi].values                # Dependent KPI as the target

        # Handle cases where data might be sparse
        if len(X) < 2 or len(y) < 2:
            st.warning("Not enough data to model this relationship.")
            return

        # Train a simple linear regression model
        model = LinearRegression()
        try:
            model.fit(X, y)
        except ValueError as e:
            st.error(f"Error fitting model: {e}. Please check your data.")
            return

        # Get the original historical data
        original_driver = df_wide[[driver_kpi]].copy()
        original_dependent = df_wide[[dependent_kpi]].copy()

        # Calculate the new, hypothetical driver values
        adjusted_driver_values = original_driver * (1 + pct_change / 100)

        # Use the model to predict the new dependent values
        predicted_dependent_values = model.predict(adjusted_driver_values.values.reshape(-1, 1))

        # Create a new DataFrame for the "what-if" scenario
        what_if_df = original_dependent.copy()
        what_if_df["adjusted_values"] = predicted_dependent_values

        # Plot the results
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(what_if_df.index, what_if_df[dependent_kpi], label=f"Original {dependent_kpi}", color='blue')
        ax.plot(what_if_df.index, what_if_df["adjusted_values"], linestyle="--", label=f"Adjusted (What-If) {dependent_kpi}", color='orange')
        ax.set_title(f"What-If Analysis: {driver_kpi} ({pct_change}%) vs. {dependent_kpi}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Value")
        ax.legend()
        st.pyplot(fig)

        # Show the change in numbers
        original_last_val = original_dependent.iloc[-1].values[0]
        adjusted_last_val = predicted_dependent_values[-1]
        
        st.markdown(f"### Results:")
        st.markdown(f"- Original '{dependent_kpi}' value (last month): **${original_last_val:,.2f}**")
        st.markdown(f"- Predicted '{dependent_kpi}' value after change: **${adjusted_last_val:,.2f}**")
        st.markdown(f"- Absolute Change: **${adjusted_last_val - original_last_val:,.2f}**")
        st.markdown(f"- Percentage Change: **{((adjusted_last_val - original_last_val) / original_last_val) * 100:,.2f}%**")

    # Call the analysis function when the user interacts
    what_if_analysis(driver_kpi_full_name, dependent_kpi_full_name, pct_change)

# --- Display Accuracy (New Section) ---
st.markdown("---")
st.header("📊 Model Accuracy")
st.markdown("The table below shows the **Root Mean Squared Error (RMSE)** for each KPI. Lower values indicate better accuracy.")

# Display the accuracy DataFrame
st.dataframe(accuracy_df.set_index("kpi"))