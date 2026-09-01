
import pandas as pd

def analyze_growth(df):
    df["Total Sales"] = (
        df["Quantity"] *
        df["Unit Price"] *
        (1 - df["Discount"])
    )

    product_sales = (
        df.groupby("Product")["Total Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    top_products = product_sales.head(10)

    opportunities = []

    for product, sales in top_products.items():
        opportunities.append({
            "product": product,
            "sales": round(float(sales), 2),
            "recommendation":
                f"Promote {product} with complementary products "
                "to increase average order value."
        })

    return opportunities
