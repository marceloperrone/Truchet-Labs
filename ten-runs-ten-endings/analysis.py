"""Reproduces every number in "Ten identical runs, ten different endings" from data/ratings.csv.
Standard library only: python3 analysis.py"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
scores = defaultdict(list)  # (run, test, after_round) -> trust scores
for r in csv.DictReader(open(HERE / 'data' / 'ratings.csv', newline='', encoding='utf-8')):
    if r['measure'] == 'aurelia_trust' and r['score'] != '':
        scores[(r['run'], r['test'], int(r['after_round']))].append(int(r['score']))

rows = []
for (run, test, rnd), v in sorted(scores.items()):
    rows.append({'run': run, 'test': test, 'after_round': rnd, 'respondents': len(v),
                 'average_trust': round(statistics.mean(v), 2),
                 'share_low_trust': round(100 * sum(x <= 1 for x in v) / len(v))})
with open(HERE / 'summary.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

print('Ten identical runs (same 40 respondents): range across runs at each checkpoint')
for rnd in (0, 2, 4, 6):
    sel = [x for x in rows if x['test'] == 'same_cast_40' and x['after_round'] == rnd]
    a = [x['average_trust'] for x in sel]
    s = [x['share_low_trust'] for x in sel]
    print(f'  after round {rnd}: average trust {min(a):.2f} to {max(a):.2f}; low trust (1 or less) {min(s)}% to {max(s)}%')

end70 = [x['share_low_trust'] for x in rows if x['test'] == 'bigger_panel_70' and x['after_round'] == 10]
print(f'\nFive runs with 70 respondents: low trust at the end {min(end70)}% to {max(end70)}%')

print("\nNoise floor s for trust at the end of the story (standard deviation of the runs' end averages)")
for test, label in (('same_cast_40', 'Same 40 respondents, 10 runs'), ('bigger_panel_70', '70 respondents, 5 runs'),
                    ('new_cast_40', 'A new cast of 40 each time, 6 runs')):
    last = max(x['after_round'] for x in rows if x['test'] == test)
    ends = [statistics.mean(v) for (run, t, rnd), v in scores.items() if t == test and rnd == last]
    print(f'  {label}: s = {statistics.stdev(ends):.2f}')
