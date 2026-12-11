import csv

def parse_log(path):
    entries = []
    malformed = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
            except ValueError:
                malformed += 1
                continue
            entries.append({
                "date": date,
                "time": time,
                "level": level,
                "service": service,
                "message": message,
            })
    return entries, malformed

def parse_billing(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({
                "team": row["team"],
                "service": row["service"],
                "month": row["month"],
                "cost": float(row["cost"]),
                "budget": float(row["budget"]),
            })
    return rows