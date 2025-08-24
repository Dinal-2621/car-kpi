import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

PROC_WIDE = "data/processed/kpi_clean_wide.csv"

def correlation():
    df = pd.read_csv(PROC_WIDE, index_col=0, parse_dates=True)
    corr = df.corr()

    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("KPI Correlation Heatmap")
    plt.savefig("reports/correlation_heatmap.png")
    print("✅ Heatmap saved")

if __name__=="__main__":
    correlation()
