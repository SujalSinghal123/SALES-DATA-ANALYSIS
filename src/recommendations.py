def generate_recommendation(product, sales):
    if sales > 50000:
        priority = "HIGH"
        action = "Create an upsell/cross-sell campaign"
    elif sales > 20000:
        priority = "MEDIUM"
        action = "Recommend complementary products"
    else:
        priority = "LOW"
        action = "Test a targeted promotional offer"

    return {
        "product": product,
        "priority": priority,
        "action": action
    }
