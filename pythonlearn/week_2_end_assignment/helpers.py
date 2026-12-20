def clean_amount(a):
    try:
        return float(a)
    except:
        return None


def add_vat(amount, rate=0.13):
    try:
        return round(amount * (rate + 1), 2)
    except:
        return None


def format_lakh(n):
    try:
        return f"{n:,}"
    except:
        return None
