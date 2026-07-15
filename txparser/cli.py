import argparse
import sys
from .parser import parse_csv, to_json


def main():
    parser = argparse.ArgumentParser(prog="txparser", description="parse bank statement CSVs into categorized JSON")
    parser.add_argument("input", help="path to the CSV file")
    parser.add_argument("-o", "--output", help="output file path (default: stdout)")
    parser.add_argument("-f", "--format", choices=["json"], default="json", help="output format")
    parser.add_argument("-p", "--pretty", action="store_true", help="pretty print json with indentation")
    parser.add_argument("-p", "--pretty", action="store_true", help="pretty print json with indentation")
    args = parser.parse_args()

    try:
        transactions = parse_csv(args.input)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    import json as _json
    result = _json.dumps(transactions, indent=2) if args.pretty else to_json(transactions, args.output)
    if not args.output:
        print(result)


if __name__ == "__main__":
    main()
