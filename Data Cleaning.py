import pandas as pd

file_path = r"C:\Users\Koushik\Desktop\Sales and Retail Python Project\sales_dataset.csv"

try:
    df = pd.read_csv(file_path)
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)
    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
        df = df[df["Order Date"].notna()]
    if "Profit" in df.columns and "Sales" in df.columns:
        df["Profit Margin"] = (df["Profit"] / df["Sales"]).round(2)
    if "Discount" in df.columns and "Sales" in df.columns:
        df["Discounted Sales"] = df["Sales"] * (1 - df["Discount"])
    output_file = "Cleaned_Data2.csv"
    df.to_csv(output_file, index=False)
    print(f"Data cleaned and saved as {output_file} (null rows deleted)")

except FileNotFoundError:
    print("File not found. Make sure the path is correct.")
except PermissionError:
    print("Permission denied. Close the file if it is open in another program.")
except Exception as e:
    print(f"An error occurred: {e}")
