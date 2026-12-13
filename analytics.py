import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = 'sample_log.json'

df = pd.read_json(DATA_FILE)
df['date'] = pd.to_datetime(df['date'])
print(df.head())

by_subject = df.groupby('subject')['hours'].sum().sort_values(ascending=False)
by_day = df.groupby('date')['hours'].sum()
print(by_day)

plt.figure(figsize=(6, 4))
by_subject.plot(kind='bar', title='Study hours by Subject')
plt.ylabel('Hours')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('hours_by_subject.png')


plt.figure(figsize=(6, 4))
by_day.plot(kind='line', marker='o', title='Study hours by Day')
plt.ylabel('Hours')
plt.tight_layout()
plt.savefig('hours_by_day.png')
plt.show()