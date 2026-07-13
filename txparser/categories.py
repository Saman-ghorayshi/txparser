CATEGORIES = {
    "groceries": ["grocery", "supermarket", "walmart", "costco", "aldi", "lidl", "kroger", "safeway"],
    "transport": ["uber", "lyft", "gas", "fuel", "shell", "chevron", "metro", "transit", "parking"],
    "dining": ["restaurant", "cafe", "coffee", "mcdonald", "starbucks", "doordash", "grubhub", "pizza"],
    "utilities": ["electric", "water", "gas bill", "internet", "comcast", "verizon", "wifi"],
    "entertainment": ["netflix", "spotify", "steam", "cinema", "movie", "hulu", "disney"],
    "salary": ["salary", "payroll", "wage", "direct deposit"],
    "transfer": ["transfer", "zelle", "venmo", "paypal", "wire"],
    "fees": ["fee", "overdraft", "atm", "service charge", "interest charge"],
    "other": [],
}


def categorize(description: str) -> str:
    desc = description.lower().strip()
    for category, keywords in CATEGORIES.items():
        if category == "other":
            continue
        for kw in keywords:
            if kw in desc:
                return category
    return "other"
