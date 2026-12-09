# Crypto Transaction Analyzer

A beginner Python project that validates and analyzes cryptocurrency transactions using JSON data.

## Features

- Load cryptocurrency transactions from a JSON file.
- Validate transaction data.
- Reject invalid transactions.
- Count valid and invalid transactions.
- Calculate total BUY and SELL amounts for each cryptocurrency.
- Calculate net amounts (BUY − SELL).
- Generate a readable transaction report.

## Technologies

- Python 3
- JSON
- Git and GitHub

## Project Structure

```text
crypto-transaction-analyzer/
├── main.py
├── transactions.json
├── report.txt
└── README.md
```

`report.txt` is generated automatically when the program runs and is not committed to the repository.

## Validation Rules

A transaction is valid when:

1. It is a dictionary.
2. It contains `type`, `coin`, and `amount`.
3. Its type is `BUY` or `SELL`.
4. Its coin name is a non-empty string.
5. Its amount is a positive integer or float (not a Boolean).

## How to Run

1. Install Python 3.
2. Clone this repository:

```bash
git clone https://github.com/MineMe0812/crypto-transaction-analyzer.git
```

3. Open the project directory:

```bash
cd crypto-transaction-analyzer
```

4. Run the application:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

## Example Report

```text
CRYPTO TRANSACTION REPORT
Valid transactions count: 5
Invalid transactions count: 2
=========================

BTC
 Total Bought: 0.5
 Total Sold: 0.1
 Net Amount: 0.4

ETH
 Total Bought: 2
 Total Sold: 0.5
 Net Amount: 1.5

SOL
 Total Bought: 10
 Total Sold: 0
 Net Amount: 10
```

## Learning Objectives

This project demonstrates practical Python fundamentals:

- Variables and data types
- Lists and dictionaries
- Loops and conditional statements
- Functions and return values
- Error handling and data validation
- File handling
- JSON processing

## Author

MineMe0812

GitHub: https://github.com/MineMe0812