def generate_recommendation(product, sales):
    """
    Generate a growth recommendation based on product sales.
    """

    if sales > 50000:
        priority = "HIGH"
        action = "Create an upsell and cross-sell campaign"
    elif sales > 20000:
        priority = "MEDIUM"
        action = "Recommend complementary products"
    else:
        priority = "LOW"
        action = "Test a targeted promotional offer"

    return {
        "product": product,
        "sales": round(float(sales), 2),
        "priority": priority,
        "action": action
    }


def generate_growth_strategy(opportunities):
    """
    Generate a complete growth strategy from identified opportunities.
    """

    strategy = []

    for item in opportunities:
        recommendation = generate_recommendation(
            item["product"],
            item["sales"]
        )
        strategy.append(recommendation)

    return strategy
