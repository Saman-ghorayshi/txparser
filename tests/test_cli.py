from txparser.cli import main
import sys
from unittest.mock import patch


def test_cli_basic(capsys):
    import tempfile, csv, os
    fd, path = tempfile.mkstemp(suffix=".csv")
    with os.fdopen(fd, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Description", "Amount"])
        writer.writerow(["2024-01-15", "Walmart", "45.00"])

    test_args = ["txparser", path]
    with patch.object(sys, "argv", test_args):
        main()
    captured = capsys.readouterr()
    assert "groceries" in captured.out
    os.unlink(path)


def test_cli_pretty(capsys):
    import tempfile, csv, os
    fd, path = tempfile.mkstemp(suffix=".csv")
    with os.fdopen(fd, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Description", "Amount"])
        writer.writerow(["2024-01-15", "Walmart", "45.00"])

    test_args = ["txparser", path, "--pretty"]
    with patch.object(sys, "argv", test_args):
        main()
    captured = capsys.readouterr()
    assert "  " in captured.out
    os.unlink(path)
