# Random walks and Markov chains

**Course project in numerical methods, third year of the Bachelor in Physics.**
Mizaan Katchera and Djilani Tliba · CY Cergy Paris Université · October 2022
Teacher: Christophe Oguey

[Report (PDF, English)](report/report.pdf) · [Code](random_walks.py) · [Original files (French)](original-fr)

Flies move at random between five rooms arranged in a ring. The wider a door, the more likely a fly is to take it. How many flies end up in each room?

## What it does

* Builds the transition matrix of the Markov chain from the widths of the doors.
* Finds the steady state with the inverse power method, written by hand.

## Result

With 50 flies, the steady state is:

| Room | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Flies | 11.1 | 12.5 | 9.7 | 8.3 | 8.3 |

## Run it

```bash
pip install numpy matplotlib
python random_walks.py
```

The original French files are in [`original-fr/`](original-fr). The text and the code comments were translated in 2026 and the work itself is unchanged.
