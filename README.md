# 🚗 Dealership KPI Forecast Dashboard

This project is a comprehensive solution for a car dealership to **forecast key performance indicators (KPIs)** and perform "what-if" scenario analysis. It's built as a **Data Science Internship task** to showcase skills in data handling, time-series forecasting, machine learning, and interactive dashboard creation.

<hr>

## ✨ Features

* **Time-Series Forecasting:** Uses the Prophet library to predict the next 3 months of values for various KPIs.
* **Interactive "What-If" Analysis:** Allows users to simulate percentage changes in a "driver" KPI (e.g., invoices) and instantly visualize the impact on a "dependent" KPI (e.g., profit).
* **Model Accuracy Metrics:** Calculates and displays the **Mean Absolute Percentage Error (MAPE)** and **Root Mean Squared Error (RMSE)** to evaluate the forecast model's performance.
* **Interactive Dashboard:** A user-friendly interface built with **Streamlit** for exploring forecasts and running custom scenarios.

<hr>

## ⚙️ Installation

### 1️⃣ Download the Repository
You can download the project files as a ZIP archive from the GitHub repository, or if you have Git installed, use the following command:
```bash
git clone [https://github.com/Dinal-2621/car-kpi.git](https://github.com/Dinal-2621/car-kpi.git)
cd car-kpi
```

<hr>

### 2️⃣ Create a Virtual Environment (Recommended)
This step ensures that the project's dependencies don't conflict with other Python projects on your machine.

```bash
# On Mac/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

<hr>

### 3️⃣ Install Dependencies
Install all the required Python libraries using the requirements.txt file.

```bash
pip install -r requirements.txt
```

<hr>

### 4️⃣ Generate Data Files
The Streamlit app relies on pre-processed data and forecast results. You must run these scripts in a specific order to generate the necessary CSV files in the data/processed folder.

```bash
python src/data_prep.py
python src/forecast_model.py
python src/evaluate.py
```
<hr>

🚀 Run the Streamlit App

```bash
streamlit run src/dashboard.py
```

Your web browser will automatically open, displaying the dashboard. You can now explore the KPI forecasts and play with the "what-if" analysis tool.

<hr>
