# CAN Log Analyzer

A Python command-line tool for reading, validating and analyzing CSV-formatted CAN logs.

## Features

- Reads CSV-formatted `.csv` and `.txt` logs
- Supports reordered columns
- Detects missing or duplicate column headers
- Validates timestamps, CAN IDs and hexadecimal payloads
- Reports message counts by CAN ID
- Calculates message intervals by channel and CAN ID
- Displays minimum, maximum and average timing intervals
- Includes automated unit tests

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Runs the application |
| `reader.py` | Reads CSV-formatted logs |
| `validator.py` | Validates and normalises messages |
| `analyzer.py` | Calculates frequencies and timing statistics |
| `report.py` | Displays analysis results |
| `test_reader.py` | Tests log reading |
| `test_validator.py` | Tests message validation |
| `test_analyzer.py` | Tests analysis calculations |

## Requirements

- Python 3
- No external Python packages required

## Example Log Format

```csv
timestamp,channel,can_id,data
0.10,CAN1,123,ABCD
0.20,CAN1,123,1122
0.35,CAN1,123,3344
0.55,CAN1,123,5566
```

Timestamps are expected in seconds. CAN IDs and payloads use hexadecimal notation.

## How to Run

Open a terminal in the project folder and run

```powershell
python main.py
```

Enter the path to your log file when prompted.

## Example Results

For the sample log above, the analysis includes

- Total messages: 4
- Unique CAN IDs: 1
- CAN ID 123 count: 4
- Minimum interval: 0.100 seconds
- Maximum interval: 0.200 seconds
- Average interval: 0.150 seconds

## Run Unit Tests

```powershell
python -m unittest discover -v
```

## Supported Formats

The reader supports CSV-formatted `.csv` and `.txt` files with the required columns.

Native ASC and BLF log formats are currently unsupported.

## Technologies

- Python
- CSV
- Decimal
- Regular expressions
- unittest