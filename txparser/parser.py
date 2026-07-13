import csv
import json
from pathlib import Path
from .categories import categorize


def detect_delimiter(sample: str) -> str:
    candidates = [",", "\t", "|"]
    counts = {d: sample.count(d) for d in candidates}
    best = max(counts, key=counts.get)
    if counts[best] == 0:
        return ","
    return best


def map_columns(header: list[str]) -> dict:
    mapping = {}
    lower_headers = [h.lower().strip() for h in header]

    date_aliases = ["date", "transaction date", "post date", "posted date"]
    desc_aliases = ["description", "details", "memo", "transaction", "narration"]
    amount_aliases = ["amount", "value", "debit", "credit", "transaction amount"]

    for alias_list, key in [(date_aliases, "date"), (desc_aliases, "description"), (amount_aliases, "amount")]:
        for i, h in enumerate(lower_headers):
            if h in alias_list:
                mapping[key] = i
                break

    return mapping


def parse_csv(filepath: str) -> list[dict]:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"file not found: {filepath}")

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        sample = f.read(2048)
        f.seek(0)

        delim = detect_delimiter(sample)
        reader = csv.reader(f, delimiter=delim)

        rows = list(reader)
        if len(rows) < 2:
            return []

        header = rows[0]
        col_map = map_columns(header)

        if "date" not in col_map or "amount" not in col_map:
            raise ValueError("could not find required columns (date and amount)")

        transactions = []
        for row in rows[1:]:
            if not row or all(c.strip() == "" for c in row):
                continue
            desc_idx = col_map.get("description")
            tx = {
                "date": row[col_map["date"]].strip(),
                "description": row[desc_idx].strip() if desc_idx is not None else "",
                "amount": row[col_map["amount"]].strip(),
                "category": categorize(row[desc_idx].strip()) if desc_idx is not None else "other",
            }
            transactions.append(tx)

        return transactions


def to_json(transactions: list[dict], filepath: str | None = None) -> str:
    result = json.dumps(transactions, indent=2, default=str)
    if filepath:
        Path(filepath).write_text(result, encoding="utf-8")
    return result
