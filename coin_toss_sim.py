"""Coin game: +$10 on heads, -$8 on tails. Positive expected value is not low risk."""
import numpy as np
import matplotlib.pyplot as plt
from math import comb

WIN, LOSS, P = 10, -8, 0.5
TOSSES, PATHS, SEED = 100, 100_000, 42

rng = np.random.default_rng(SEED)
pnl = np.where(rng.random((PATHS, TOSSES)) < P, WIN, LOSS)
equity = pnl.cumsum(axis=1)
final = equity[:, -1]

# Maximum drawdown: largest fall from a running peak (starting wealth counts as a peak)
curve = np.hstack([np.zeros((PATHS, 1)), equity])
drawdown = (np.maximum.accumulate(curve, axis=1) - curve).max(axis=1)

def prob_behind(n):
    """Exact P(total < 0) after n fair tosses."""
    return sum(comb(n, h) for h in range(n + 1) if h * WIN + (n - h) * LOSS < 0) / 2**n

ev = P * WIN + (1 - P) * LOSS
sd = np.sqrt(P * (WIN - ev) ** 2 + (1 - P) * (LOSS - ev) ** 2)

print(f"Expected value per toss : ${ev:.2f}")
print(f"Std deviation per toss  : ${sd:.2f}")
print(f"Mean P&L, {TOSSES} tosses   : ${final.mean():.1f}  (theory ${ev * TOSSES:.0f})")
print(f"Std dev of final P&L    : ${final.std():.1f}  (theory ${sd * np.sqrt(TOSSES):.0f})")
print(f"P(behind), simulated    : {(final < 0).mean():.2%}")
print(f"P(behind), exact        : {prob_behind(TOSSES):.2%}")
print("5th / 50th / 95th pct   : ${:.0f} / ${:.0f} / ${:.0f}".format(*np.percentile(final, [5, 50, 95])))
print(f"Median max drawdown     : ${np.median(drawdown):.0f}")
for n in (1, 10, 100, 500):
    print(f"P(behind) after {n:>3}     : {prob_behind(n):.2%}")

BG, INK, MUTED, GAIN, LOSE = "#0B1220", "#F4F6FB", "#A9B6CF", "#199e70", "#d95926"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "text.color": INK,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.edgecolor": "#33415E", "axes.spines.top": False, "axes.spines.right": False, "font.size": 13})
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 10), dpi=135)
fig.suptitle("Positive expected value, real risk", fontsize=20, fontweight="bold")

# Totals move in steps of $18, so use one bar per possible outcome
values, counts = np.unique(final, return_counts=True)
share = counts / PATHS * 100
for mask, colour, label in ((values < 0, LOSE, "Behind"), (values >= 0, GAIN, "Not behind")):
    a.bar(values[mask], share[mask], width=15, color=colour, label=label)
a.axvline(final.mean(), color=INK, ls="--", lw=1.5)
a.text(final.mean() + 8, share.max() * 1.06, f"mean ${final.mean():.0f}", color=INK)
a.set(title=f"Final P&L after {TOSSES} tosses ({PATHS:,} simulations)", xlabel="P&L ($)",
      ylabel="Share of simulations (%)", xlim=(-250, 450), ylim=(0, share.max() * 1.15))
a.legend(frameon=False)

# Exact probabilities at four horizons
ns = [1, 10, 100, 500]
probs = [prob_behind(n) * 100 for n in ns]
bars = b.bar([str(n) for n in ns], probs, width=0.5, color=LOSE)
b.bar_label(bars, labels=[f"{y:.1f}%" for y in probs], padding=4, color=INK)
b.set(title="Chance of being behind (exact)", xlabel="Number of tosses", ylabel="Probability (%)", ylim=(0, 60))
fig.tight_layout()
fig.savefig("coin_toss_risk.png")
