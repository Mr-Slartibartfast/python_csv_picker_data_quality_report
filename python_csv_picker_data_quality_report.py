import pandas as pd
import tkinter as tk
from tkinter import filedialog


# Step 1: Open file picker
root = tk.Tk()
root.withdraw()  # Hide the main window

file_path = filedialog.askopenfilename(
    title="Select a CSV file",
    filetypes=[("CSV files", "*.csv")]
)

if not file_path:
    print("No file selected.")
    exit()

# Step 2: Load CSV into DataFrame
df = pd.read_csv(file_path)
# df = pd.read_csv("input.csv")

# Standard cleanup
df.columns = df.columns.str.strip().str.lower()
df = df.drop_duplicates()
df = df.dropna()

# Type enforcement
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

df.to_csv("cleaned.csv", index=False)

# data quality report
def data_quality_report(df):
    report = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes,
        "nulls": df.isnull().sum(),
        "null_pct": df.isnull().mean() * 100,
        "unique_values": df.nunique()
    })
    return report

report = data_quality_report(df)
print(report)

# def apply_rules(df):
#     df = df[df['amount'] <= 0]           # no negatives
#     # df = df[df['status'] == 'ACTIVE']    # only active
#     return df

# df_rules = apply_rules(df)
# print(df_rules)
