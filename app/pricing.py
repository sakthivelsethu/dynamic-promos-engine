def price_competitiveness_score(our_price: float, competitor_prices: list[float]) -> float:
    if not competitor_prices:
        return 0.5

    avg_competitor_price = sum(competitor_prices) / len(competitor_prices)

    if our_price <= avg_competitor_price:
        return 0.7
        
    return max(0.2, avg_competitor_price / our_price)