
import pandas as pd

# Load CSV file
file_path = "sales_data.csv"
df = pd.read_csv(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Basic analysis
total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()
top_product = df.groupby("Product")["Revenue"].sum().idxmax()
best_month = df.groupby("Month")["Revenue"].sum().idxmax()

print("==== SALES REPORT ====")
print(f"Total Revenue: ${total_revenue}")
print(f"Average Revenue: ${average_revenue:.2f}")
print(f"Top Product: {top_product}")
print(f"Best Month: {best_month}")

# Save summary
summary = {
    "Total Revenue": [total_revenue],
    "Average Revenue": [average_revenue],
    "Top Product": [top_product],
    "Best Month": [best_month]
}

summary_df = pd.DataFrame(summary)
summary_df.to_csv("sales_summary.csv", index=False)

print("\nReport saved as sales_summary.csv")