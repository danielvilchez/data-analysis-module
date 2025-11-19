import os
import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# MAIN FUNCTION
# ===============================

def main():
    """
    Main function that loads the dataset, cleans it, analyzes sales,
    answers two business questions, and generates a monthly sales chart.
    """
    # Show files in current directory
    print("Files in the current folder:")
    print(os.listdir("."))

    filename = "Sample - Superstore.csv"
    print(f"\nAttempting to load: {filename}\n")

    # ===============================
    # LOADING THE DATASET
    # ===============================
    try:
        df = pd.read_csv(filename, encoding="latin1")
        print("Successful load. First rows:")
        print(df.head(), "\n")

    except Exception as e:
        print("Error loading the file:", e)
        return

    # ===============================
    # GENERAL INFORMATION ABOUT THE DATASET
    # ===============================
    print("General dataset information:")
    print(df.info(), "\n")

    print("General statistics:")
    print(df.describe(), "\n")

    print("Null values per column:")
    print(df.isna().sum(), "\n")

    # ===============================
    # CLEANING AND TRANSFORMATION
    # ===============================
    print("Converting date columns...")

    try:
        df["Order Date"] = pd.to_datetime(df["Order Date"])
        df["Ship Date"] = pd.to_datetime(df["Ship Date"])
        print("Successful conversion.\n")

    except Exception as e:
        print("Error converting dates:", e)

    # Check data types after conversion
    print("Data types after conversion:")
    print(df.dtypes)
    print("\n")

    # ===============================
    # QUESTION 1: BEST-SELLING PRODUCTS
    # ===============================
    print("====== Question 1: Best-selling products ======")

    top_products = (
        df.groupby("Product Name")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(top_products, "\n")

    # ===============================
    # QUESTION 2: MONTH WITH THE MOST SALES
    # ===============================
    print("====== Question 2: Month with the highest sales ======")

    df["Month"] = df["Order Date"].dt.to_period("M")
    monthly_sales = df.groupby("Month")["Sales"].sum()

    print(monthly_sales.sort_values(ascending=False).head(5), "\n")

    # ===============================
    # MONTHLY SALES CHART
    # ===============================
    print("Generating monthly sales chart...")

    plt.figure(figsize=(12, 6))

    # Create line chart
    monthly_sales.sort_index().plot(kind="line")

    plt.title("Sales per Month")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.tight_layout()

    # Save chart
    plt.savefig("ventas_por_mes.png")
    print("Chart saved as ventas_por_mes.png\n")

    # ===============================
    # FINAL MESSAGE
    # ===============================
    print("Analysis completed successfully.")

# Run the program
if __name__ == "__main__":
    main()

