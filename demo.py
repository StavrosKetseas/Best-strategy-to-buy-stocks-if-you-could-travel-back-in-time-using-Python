"""Exercise the published solver with two made-up trading days, offline."""
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts & files"))
from Libraries.Stock import readData
from Libraries.Transactions import becomeRicher

def main():
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "demo.txt").write_text(
            "Date,Open,High,Low,Close,Volume,OpenInt\n"
            "2021-01-04,1,2,1,1.5,500,0\n"
            "2021-01-05,2,4,2,3.5,500,0\n",
            encoding="ascii",
        )
        stocks, days = readData(folder, -1)
        trades, cash, _ = becomeRicher(stocks, days, 1)
    events = [(day, action, ticker, quantity)
              for day, ticker, action, _, _, quantity in trades]
    expected = [(day, action, "DEMO", 1) for day in days
                for action in ("buy-open", "sell-high")]
    if len(days) != 2 or events != expected or cash != 4:
        raise RuntimeError(f"Unexpected result: {events}, balance={cash}")
    for event in events:
        print(*event)
    print(f"Final balance: {cash:.2f}")


if __name__ == "__main__":
    main()
