# Time-travel stock trading in Python

If you could see the high and closing price before trading at the opening bell, which trades would you choose with just one dollar? This coursework explores a retrospective strategy under the rules of the time-travel problem.

[Assignment](./Problem.pdf) · [Solution in Greek](./Stavros_Ketseas_solution.pdf) · [Portfolio](https://stavrosketseas.com/#works)

## Run the two-day example

From the repository root, with Python 3.10+:

```sh
python demo.py
```

The demo creates two fictional trading days in a temporary directory, calls the original file reader and strategy, and checks all four trades and the final balance. It needs only the Python standard library. The historical data, charts and network are optional for this example.

```text
2021-01-04 buy-open DEMO 1
2021-01-04 sell-high DEMO 1
2021-01-05 buy-open DEMO 1
2021-01-05 sell-high DEMO 1
Final balance: 4.00
```

On day one the available dollar buys one share at the open. Selling at the day's known high leaves two dollars. On day two the same sequence turns two into four. Knowing the high in advance is the defining assumption of this exercise.

## Explore the original submission

| File | Purpose |
| --- | --- |
| [Stock.py](./scripts%20%26%20files/Libraries/Stock.py) | Loads historical daily prices and volumes |
| [Transactions.py](./scripts%20%26%20files/Libraries/Transactions.py) | Compares same-day trades and longer holdings |
| [small.txt](./scripts%20%26%20files/small.txt) | 1,000 recorded transactions |
| [large.txt](./scripts%20%26%20files/large.txt) | 28,166 recorded transactions |

Each output starts with a count. Subsequent lines contain the trading date, action, ticker and integer quantity. These files record trades. They do not contain the input quotes needed to calculate profits independently.

## Historical run

Supply your own copy of the historical files described in the assignment under `scripts & files/Stocks/`. Put one text file per ticker in this directory, in ascending date order. The expected header is `Date,Open,High,Low,Close,Volume,OpenInt`. The ticker comes from the filename before its first dot. Use a fresh working copy because the original entry point writes a results file.

```sh
python -m pip install matplotlib
cd "scripts & files"
python stockSonder.py
```

The script reads paths relative to its working directory and opens a Matplotlib chart. The larger search can take time. The original prices are absent, so the two-day check verifies the program path independently of the historical figures.

## Ελληνικά

Το πρόγραμμα επιλέγει συναλλαγές γνωρίζοντας εκ των προτέρων τις τιμές της ημέρας. Εκτελέστε το `python demo.py` για να ακολουθήσετε τις τέσσερις συναλλαγές του παραδείγματος. Στην αναφορά εξηγώ πώς επεκτείνεται η ίδια ιδέα σε μεγαλύτερα χρονικά διαστήματα.
