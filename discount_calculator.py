cat << 'EOF' > discount_calculator.py
# Legacy Code: Order discount & total calculation
def calc(items, ctype, vip):
    t = 0
    for i in items:
        if i["qty"] > 0 and i["price"] > 0:
            t = t + i["qty"] * i["price"]
    if ctype == "student":
        if vip == True:
            t = t - (t * 0.20)
        else:
            t = t - (t * 0.10)
    else:
        if ctype == "senior":
            if vip == True:
                t = t - (t * 0.25)
            else:
                t = t - (t * 0.15)
        else:
            if vip == True:
                t = t - (t * 0.05)
    if t < 0:
        t = 0
    tax = t * 0.17
    return round(t + tax, 2)
EOF