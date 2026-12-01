from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def clean_orders(path):
    df = pd.read_csv(path)
    text_cols = ["Region","City","Category","Product","Payment_Method","Order_Status"]
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip().str.title()
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity","Unit_Price_PKR","Discount"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.drop_duplicates(subset="Order_ID", keep="first").copy()
    df["City"] = df["City"].fillna("Unknown")
    df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")
    df["Customer_ID"] = df["Customer_ID"].fillna("Unknown")
    df["Quantity"] = df["Quantity"].fillna(1).clip(lower=1)
    df["Discount"] = df["Discount"].fillna(0).clip(0, 0.8)
    df["Unit_Price_PKR"] = df["Unit_Price_PKR"].fillna(df["Unit_Price_PKR"].median())
    df["Order_Status"] = df["Order_Status"].fillna("Unknown")
    df["Gross_Sales_PKR"] = df["Quantity"] * df["Unit_Price_PKR"]
    df["Net_Sales_PKR"] = df["Gross_Sales_PKR"] * (1-df["Discount"])
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

def save_bar(series, title, xlabel, ylabel, filename):
    ax = series.plot(kind="bar", figsize=(9,5), rot=25)
    ax.set_title(title); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    plt.tight_layout(); plt.savefig(OUT/filename, dpi=160); plt.close()

def main():
    df = clean_orders(ROOT/"data"/"ecommerce_orders_raw.csv")
    done = df[df["Order_Status"].eq("Completed")].copy()
    revenue = done["Net_Sales_PKR"].sum()
    kpis = pd.DataFrame({"Metric":["Total Orders","Completed Orders","Completed Revenue (PKR)",
        "Average Order Value (PKR)","Unique Customers (Completed)"],
        "Value":[len(df),len(done),round(revenue,2),round(done["Net_Sales_PKR"].mean(),2),
                 done["Customer_ID"].nunique()]})
    kpis.to_csv(OUT/"business_kpis.csv",index=False)
    analyses = {
        "category_sales.csv":done.groupby("Category")["Net_Sales_PKR"].sum().sort_values(ascending=False),
        "region_sales.csv":done.groupby("Region")["Net_Sales_PKR"].sum().sort_values(ascending=False),
        "monthly_sales.csv":done.groupby("Month")["Net_Sales_PKR"].sum().sort_index(),
        "payment_method_orders.csv":done.groupby("Payment_Method")["Order_ID"].count().sort_values(ascending=False)
    }
    for filename,series in analyses.items():
        series.to_csv(OUT/filename,header=["Value"])
    df.to_csv(OUT/"cleaned_orders.csv",index=False)
    save_bar(analyses["category_sales.csv"],"Revenue by Product Category","Category","Revenue (PKR)","revenue_by_category.png")
    save_bar(analyses["region_sales.csv"],"Revenue by Region","Region","Revenue (PKR)","revenue_by_region.png")
    ax=analyses["monthly_sales.csv"].plot(kind="line",marker="o",figsize=(10,5))
    ax.set_title("Monthly Completed Revenue"); ax.set_xlabel("Month"); ax.set_ylabel("Revenue (PKR)")
    plt.tight_layout(); plt.savefig(OUT/"monthly_revenue.png",dpi=160); plt.close()
    save_bar(analyses["payment_method_orders.csv"],"Completed Orders by Payment Method","Payment Method","Orders","payment_methods.png")
    print("ANALYSIS COMPLETE")
    print(kpis.to_string(index=False))
    print("Output files saved in:",OUT)

if __name__ == "__main__":
    main()
