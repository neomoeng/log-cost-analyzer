# Project 2 - Log and Billing Report

A Python CLI tool that reads an application log file and a billing CSV file, then prints summaries and writes report files.

## What it does
- Parses `app.log` and counts ERROR / WARNING by service
- Parses `billing.csv` and totals cost vs budget by team, flags teams over budget
- Skips malformed log lines and reports how many were skipped
- Finds the busiest minute in the log
- Prints pretty tables to the terminal
- Writes `report.json` and `report.csv`

## Files
- `main.py` - CLI entry point, checks files exist, prints tables, writes reports
- `parsers.py` - `parse_log()` and `parse_billing()` functions
- `report.py` - `summarize_logs()`, `summarize_billing()`, `busiest_minute()`
- `app.log` - sample log file
- `billing.csv` - sample billing data (team, service, month, cost, budget)

## How to run
```bash
python main.py app.log billing.csv