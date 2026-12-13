import json
from datetime import date

LOG_FILE = 'log.json'

def load_log():
    try:
        with open(LOG_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_log(log):
    with open(LOG_FILE, 'w') as f:
        json.dump(log, f, indent=2)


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


def main():
    while True:
        print("\n1. Add study entry\n2. Show Totals\n3. Quit")
        choice = input("Choose an option: ")
        if choice == '1':
            subject = input("enter your subject: ")
            try:
                hours = float(input("Enter hours studied: "))
            except ValueError:
                print('Hours must be a number')
                continue
            add_entry(subject, hours)

        elif choice == '2':
            log = load_log()
            if not log:
                print('No study entries yet.')
                continue
            totals = total_by_subject(log)
            for subject, hours in totals.items():
                print(f"{subject}: {hours:.1f} hours")
            top = top_subject(log)
            print(f"Top subject: {top} with {totals[top]} hours")
    
        elif choice == '3':
            print('Bye!!')
            break

        else:
            print('Invalid option, Please choose again')


if __name__ == '__main__':
    main()