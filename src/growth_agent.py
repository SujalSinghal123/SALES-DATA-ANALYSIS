import pandas as pd


def analyze_growth(df):
    """
    Analyze sales data and identify revenue growth opportunities.
    """

    # Calculate revenue after discount
    df["Total Sales"] = (
        df["Quantity"]
        * df["UnitPrice"]
        * (1 - df["Discount"])
    )

    # Product-wise revenue
    product_sales = (
        df.groupby("Description")["Total Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    # Top products
    top_products = product_sales.head(10)

    opportunities = []

    for product, sales in top_products.items():
        opportunities.append({
            "product": product,
            "sales": round(float(sales), 2),
            "recommendation": (
                f"Promote {product} with complementary products "
                "to increase average order value."
            )
        })

    return opportunities


if __name__ == "__main__":
    print("AI Commerce Growth Agent is ready.")
