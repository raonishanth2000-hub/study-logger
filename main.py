import json
from datetime import date

LOG_FILE = 'log.json'

def load_log():
    try:
        with open(LOG_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# print(load_log())

def save_log(log):
    with open(LOG_FILE, 'w') as f:
        json.dump(log, f, indent=2)

# save_log([{'date': '2026-12-13', 'subject': 'Python', 'hours': 1.5}])

# print(load_log())

def add_entry(subject, hours):
    subject = subject.strip().title()
    log = load_log()
    entry = {
        'date': str(date.today()),
        'subject': subject,
        'hours': hours
    }
    log.append(entry)
    save_log(log)

def total_by_subject(log):
    totals = {}
    for entry in log:
        subject = entry['subject']
        hours = entry['hours']
        totals[subject] = totals.get(subject, 0) + hours
    return totals

def top_subject(log):
    totals = total_by_subject(log)
    if not totals:
        return None
    return max(totals, key=totals.get)