"""Experiment 12: Exploratory Data Analysis on a sample customer churn dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).with_name("customer_churn.csv")


def main():
    df = pd.read_csv(DATA_FILE)

    print("First five rows:")
    print(df.head())

    print("\nDataset information:")
    print(df.info())

    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    # Fill missing numeric values with their column median.
    numeric_columns = df.select_dtypes(include="number").columns
    for column in numeric_columns:
        df[column] = df[column].fillna(df[column].median())

    # Fill missing text values with the most frequent value.
    text_columns = df.select_dtypes(exclude="number").columns
    for column in text_columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna(df[column].mode().iloc[0])

    print("\nDescriptive statistics:")
    print(df.describe(include="all"))

    print("\nChurn counts:")
    print(df["Churn"].value_counts())

    # Simple outlier treatment using the IQR method for MonthlyCharges.
    q1 = df["MonthlyCharges"].quantile(0.25)
    q3 = df["MonthlyCharges"].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    df["MonthlyCharges"] = df["MonthlyCharges"].clip(lower, upper)

    print("\nAverage monthly charges by churn status:")
    print(df.groupby("Churn")["MonthlyCharges"].mean())

    df["Churn"].value_counts().plot(kind="bar", title="Customer Churn Counts")
    plt.xlabel("Churn")
    plt.ylabel("Number of Customers")
    plt.tight_layout()
    plt.savefig(Path(__file__).with_name("churn_counts.png"))
    print("\nChart saved as churn_counts.png")
    plt.show()


if __name__ == "__main__":
    main()
