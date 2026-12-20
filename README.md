# Data Pipeline Toolkit

A modular Python ETL pipeline that extracts census data from a CSV file, cleans missing values using Pandas, stores processed data in SQLite, and generates statistical reports.

## Features

- CSV data extraction
- Missing-value detection and cleaning
- SQLite database integration
- SQL-based statistical reporting
- Automated ETL pipeline execution
- Unit testing using Pytest

## Tech Stack

- Python 3.11
- Pandas
- SQLite
- Pytest
- Git and GitHub

## Architecture

CSV → Data Extraction → Data Cleaning → SQLite → Statistical Report

## Project Structure

```text
data-pipeline-toolkit_P01/
├── data/
│   ├── raw/
│   │   └── adult.csv
│   └── adult.db
├── pipeline/
│   ├── __init__.py
│   ├── inspect.py
│   ├── clean.py
│   ├── load.py
│   └── report.py
├── tests/
│   ├── test_smoke.py
│   └── test_pipeline.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
git clone https://github.com/Pramod-135/data-pipeline-toolkit_P01.git
cd data-pipeline-toolkit_P01
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Dataset

This project uses the UCI Adult Census Income dataset.

Source: https://archive.ics.uci.edu/dataset/2/adult

Download the dataset, rename `adult.data` to `adult.csv`, and place it inside `data/raw/`.

## Usage

Run the complete pipeline:

```bash
python main.py
```

## Results

| Metric | Value |
|---|---:|
| Original records | 32,561 |
| Cleaned records | 30,162 |
| Removed records | 2,399 |
| Missing values after cleaning | 0 |
| Average age | 38.44 |
| Average weekly working hours | 40.93 |
| Income <=50K | 22,654 |
| Income >50K | 7,508 |

## Testing

```bash
python -m pytest -v
```

All three implemented tests passed.

## Limitations

- Records containing missing values are discarded.
- Input and database paths are fixed.
- The database table is replaced on each execution.
- The pipeline is designed for the Adult Census Income dataset.

## Author

S. Pramod Roy