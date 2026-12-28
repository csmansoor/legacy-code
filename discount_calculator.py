cat << 'EOF' > discount_calculator.py
TAX_RATE = 0.17
VIP_BONUS_RATE = 0.05

BASE_DISCOUNT_RATES = {
    "student": 0.10,
    "senior": 0.15,
}


def calculate_subtotal(items):
    return sum(
        item.get("qty", 0) * item.get("price", 0)
        for item in items
        if item.get("qty", 0) > 0 and item.get("price", 0) > 0
    )


def get_discount_rate(customer_type, is_vip):
    rate = BASE_DISCOUNT_RATES.get(customer_type, 0.0)
    if is_vip:
        rate += VIP_BONUS_RATE
    return min(rate, 1.0)


def calculate_total(items, customer_type, is_vip):
    subtotal = calculate_subtotal(items)
    discounted = max(0.0, subtotal * (1 - get_discount_rate(customer_type, is_vip)))
    return round(discounted * (1 + TAX_RATE), 2)
EOF
git add discount_calculator.py && git commit -m "Refactored Code" && git push origin main