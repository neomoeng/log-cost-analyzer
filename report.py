from collections import Counter, defaultdict

def summarize_logs(entries):
    counts = {}
    for e in entries:
        service = e["service"]
        if service not in counts:
            counts[service] = {"ERROR": 0, "WARNING": 0}
        if e["level"] in ("ERROR", "WARNING"):
            counts[service][e["level"]] += 1
    return counts

def summarize_billing(rows):
    totals = {}
    for r in rows:
        team = r["team"]
        if team not in totals:
            totals[team] = {"total_cost": 0.0, "total_budget": 0.0}
        totals[team]["total_cost"] += r["cost"]
        totals[team]["total_budget"] += r["budget"]
    for team in totals:
        totals[team]["over_budget"] = totals[team]["total_cost"] > totals[team]["total_budget"]
    return totals

def busiest_minute(entries):
    c = Counter(f"{e['date']} {e['time'][:5]}" for e in entries)
    if not c:
        return None, 0
    minute, count = c.most_common(1)[0]
    return minute, count