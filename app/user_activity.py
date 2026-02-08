def user_intenet_score(viewed_count: int, added_to_cart: bool) -> float:
    score = min(viewed_count / 5, 1.0)
    if added_to_cart:
        score += 0.3
    return min(score, 1.0)