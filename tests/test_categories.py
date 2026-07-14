from txparser.categories import categorize, CATEGORIES


def test_groceries():
    assert categorize("WALMART supercenter") == "groceries"
    assert categorize("ALDI purchase") == "groceries"


def test_transport():
    assert categorize("Uber trip") == "transport"
    assert categorize("Shell gasoline") == "transport"


def test_dining():
    assert categorize("Starbucks coffee") == "dining"
    assert categorize("doordash order") == "dining"


def test_salary():
    assert categorize("Payroll salary deposit") == "salary"


def test_fees():
    assert categorize("ATM withdrawal fee") == "fees"
    assert categorize("overdraft fee") == "fees"


def test_other():
    assert categorize("random thing") == "other"


def test_all_categories_have_keywords():
    for cat, keywords in CATEGORIES.items():
        if cat == "other":
            continue
        assert len(keywords) > 0, f"category {cat} has no keywords"
