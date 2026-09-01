def generate_recommendation(product, sales):
    """
    Generate an actionable commerce growth recommendation.
    """

    sales = float(sales)

    if sales > 50000:
        priority = "HIGH"
        action = "Launch an upsell and cross-sell campaign"
        reason = "This product has strong revenue performance and high growth potential."
        potential_revenue = sales * 0.15

    elif sales > 20000:
        priority = "MEDIUM"
        action = "Create a complementary product bundle"
        reason = "This product has consistent sales and can benefit from cross-selling."
        potential_revenue = sales * 0.10

    else:
        priority = "LOW"
        action = "Test a targeted promotional offer"
        reason = "A targeted promotion can help improve product demand."
        potential_revenue = sales * 0.05

    return {
        "product": product,
        "sales": round(sales, 2),
        "priority": priority,
        "action": action,
        "reason": reason,
        "potential_revenue": round(potential_revenue, 2)
    }


def generate_growth_strategy(opportunities):
    """
    Convert growth opportunities into actionable merchant strategies.
    """

    strategy = []

    for item in opportunities:
        recommendation = generate_recommendation(
            item["product"],
            item["sales"]
        )

        strategy.append(recommendation)

    return strategy
