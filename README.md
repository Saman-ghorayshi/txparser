# txparser

parse bank statement CSVs into categorized JSON output.

## install

```bash
pip install -e .
```

## usage

```bash
# parse a CSV, print JSON to stdout
txparser statement.csv

# write to a file
txparser statement.csv -o output.json
```

## how it works

1. auto-detects the delimiter (comma, tab, pipe)
2. maps columns by header name (date, description, amount)
3. categorizes each transaction using keyword matching
4. outputs categorized transactions as JSON

## categories

groceries, transport, dining, utilities, entertainment, salary, transfer, fees, other

## run tests

```bash
pytest tests/ -v
```
