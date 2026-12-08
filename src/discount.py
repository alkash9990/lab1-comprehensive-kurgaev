LARGE_ORDER_THRESHOLD = 15000
LARGE_ORDER_DISCOUNT = 0.85
SUMMER_PROMO_DISCOUNT = 500
VIP_PROMO_DISCOUNT = 0.90
TIER_1_DISCOUNT = 0.97
TIER_2_DISCOUNT = 0.93
MAX_DISCOUNT_FLOOR = 0.70


def calculate_cart_total(cart_sum, tier, promos):
    price = cart_sum
    if cart_sum > LARGE_ORDER_THRESHOLD:
        price = cart_sum * LARGE_ORDER_DISCOUNT
    for promo in promos:
        if promo == "SUMMER":
            price = price - SUMMER_PROMO_DISCOUNT
        elif promo == "VIP":
            price = price * VIP_PROMO_DISCOUNT
    if tier == 1:
        price = price * TIER_1_DISCOUNT
    elif tier == 2:
        price = price * TIER_2_DISCOUNT
    min_allowed_price = cart_sum * MAX_DISCOUNT_FLOOR
    if price < min_allowed_price:
        price = min_allowed_price
    return price
