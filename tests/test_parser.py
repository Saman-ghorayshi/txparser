import csv
import tempfile
import os
from txparser.parser import parse_csv, detect_delimiter, map_columns, to_json
from txparser.categories import categorize


def _write_csv(rows, delim=","):
    fd, path = tempfile.mkstemp(suffix=".csv")
    with os.fdopen(fd, "w", newline="") as f:
        writer = csv.writer(f, delimiter=delim)
        writer.writerows(rows)
    return path


def test_detect_delimiter_comma():
    assert detect_delimiter("a,b,c") == ","


def test_detect_delimiter_tab():
    assert detect_delimiter("a\tb\tc") == "\t"


def test_detect_delimiter_pipe():
    assert detect_delimiter("a|b|c") == "|"


def test_detect_delimiter_empty():
    assert detect_delimiter("abc") == ","


def test_map_columns_standard():
    mapping = map_columns(["Date", "Description", "Amount"])
    assert mapping["date"] == 0
    assert mapping["description"] == 1
    assert mapping["amount"] == 2


def test_map_columns_messy_headers():
    mapping = map_columns(["Transaction Date", "Details", "Value"])
    assert mapping["date"] == 0
    assert mapping["description"] == 1
    assert mapping["amount"] == 2


def test_parse_basic_csv():
    path = _write_csv([
        ["Date", "Description", "Amount"],
        ["2024-01-15", "Walmart grocery run", "45.20"],
        ["2024-01-16", "Shell gas station", "52.00"],
        ["2024-01-17", "Netflix subscription", "15.99"],
    ])
    txs = parse_csv(path)
    os.unlink(path)

    assert len(txs) == 3
    assert txs[0]["date"] == "2024-01-15"
    assert txs[0]["category"] == "groceries"
    assert txs[1]["category"] == "transport"
    assert txs[2]["category"] == "entertainment"


def test_parse_skips_empty_rows():
    path = _write_csv([
        ["Date", "Description", "Amount"],
        ["2024-01-15", "Salary deposit", "3000.00"],
        ["", "", ""],
        ["2024-01-16", "Uber ride", "12.50"],
    ])
    txs = parse_csv(path)
    os.unlink(path)

    assert len(txs) == 2
    assert txs[0]["category"] == "salary"
    assert txs[1]["category"] == "transport"


def test_parse_file_not_found():
    try:
        parse_csv("/nonexistent/file.csv")
        assert False
    except FileNotFoundError:
        pass


def test_parse_missing_required_columns():
    path = _write_csv([
        ["Date", "Notes"],
        ["2024-01-15", "something"],
    ])
    try:
        parse_csv(path)
        assert False
    except ValueError:
        pass
    finally:
        os.unlink(path)


def test_categorize_unknown():
    assert categorize("random store we never heard of") == "other"


def test_categorize_case_insensitive():
    assert categorize("UBER RIDE") == "transport"
    assert categorize("WALMART") == "groceries"


def test_to_json_stdout():
    txs = [{"date": "2024-01-15", "description": "test", "amount": "10.00", "category": "other"}]
    result = to_json(txs)
    assert '"date": "2024-01-15"' in result
    assert '"category": "other"' in result


def test_to_json_file():
    txs = [{"date": "2024-01-15", "description": "test", "amount": "10.00", "category": "other"}]
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    to_json(txs, path)
    with open(path) as f:
        content = f.read()
    assert '"date": "2024-01-15"' in content
    os.unlink(path)
