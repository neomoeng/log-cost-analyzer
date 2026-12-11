import sys
import os
import json
import csv
from parsers import parse_log, parse_billing
from report import summarize_logs, summarize_billing, busiest_minute

def print_table(headers, rows):
    widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            widths[i] = max(widths[i], len(str(val)))
    def line():
        return "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    def fmt_row(row):
        return "| " + " | ".join(str(v).ljust(widths[i]) for i, v in enumerate(row)) + " |"
    print(line())
    print(fmt_row(headers))
    print(line())
    for row in rows:
        print(fmt_row(row))
    print(line())

def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_path = sys.argv[1]
    billing_path = sys.argv[2]

    if not os.path.exists(log_path):
        print(f"Error: Log file not found: {log_path}")
        sys.exit(1)
    if not os.path.exists(billing_path):
        print(f"Error: Billing file not found: {billing_path}")
        sys.exit(1)

    entries, malformed = parse_log(log_path)
    billing_rows = parse_billing(billing_path)

    log_summary = summarize_logs(entries)
    billing_summary = summarize_billing(billing_rows)
    minute, minute_count = busiest_minute(entries)

    log_table = [[s, v["ERROR"], v["WARNING"]] for s, v in sorted(log_summary.items())]
    print("Log Summary (ERROR / WARNING by Service)")
    print_table(["Service", "ERROR", "WARNING"], log_table)
    print()

    billing_table = [[t, f"{v['total_cost']:.2f}", f"{v['total_budget']:.2f}", "Yes" if v["over_budget"] else "No"] for t, v in sorted(billing_summary.items())]
    print("Billing Summary")
    print_table(["Team", "Total cost", "Total budget", "Over budget?"], billing_table)
    print()
    print(f"Malformed log lines skipped: {malformed}.")
    print(f"Busiest minute: {minute} ({minute_count} entries)")

    data = {
        "logs": [{"service": s, "error": v["ERROR"], "warning": v["WARNING"]} for s, v in sorted(log_summary.items())],
        "billing": [{"team": t, "total_cost": round(v["total_cost"], 2), "total_budget": round(v["total_budget"], 2), "over_budget": v["over_budget"]} for t, v in sorted(billing_summary.items())],
        "malformed_lines": malformed,
        "busiest_minute": {"minute": minute, "count": minute_count},
    }
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with open("report.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["type", "name", "error", "warning", "total_cost", "total_budget", "over_budget"])
        for s, v in sorted(log_summary.items()):
            w.writerow(["log", s, v["ERROR"], v["WARNING"], "", "", ""])
        for t, v in sorted(billing_summary.items()):
            w.writerow(["billing", t, "", "", f"{v['total_cost']:.2f}", f"{v['total_budget']:.2f}", "Yes" if v["over_budget"] else "No"])

    print("Wrote report.json and report.csv")

if __name__ == "__main__":
    main()