# txparser

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776ab">
  <img alt="Input" src="https://img.shields.io/badge/input-Bank%20CSV-2b6cb0">
  <img alt="Output" src="https://img.shields.io/badge/output-Categorized%20JSON-2ea44f">
</p>

Deterministic bank-statement CSV parser and rule-based transaction categorizer outputting structured JSON with automatic delimiter detection (comma, tab, pipe).

## Installation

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
