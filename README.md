# Coin Toss Risk: positive expected value is not low risk

A fair coin pays **+$10** on heads and **-$8** on tails. The expected value is **+$1 per toss**. How often would you still lose money?

![Distribution of final P&L and chance of being behind](coin_toss_risk.png)

## Method
- Expected value and standard deviation per toss, calculated analytically
- Monte Carlo simulation: 100,000 paths of 100 tosses (seed 42)
- Exact binomial probability of being behind
- Maximum drawdown for each path

## Results (100 tosses)
| Metric | Value |
|---|---|
| Expected value per toss | +$1.00 |
| Standard deviation per toss | $9.00 |
| Mean P&L (simulated) | $100.5 (theory $100) |
| 5th / 95th percentile | -$44 / +$244 |
| Probability of being behind | 13.33% simulated, 13.56% exact |
| Median maximum drawdown | $66 |

## Probability of being behind (exact)
| Tosses | 1 | 10 | 100 | 500 |
|---|---|---|---|---|
| Probability | 50.0% | 37.7% | 13.6% | 0.7% |

## Run it
```bash
pip install -r requirements.txt
python coin_toss_sim.py
```
This prints the metrics and saves `coin_toss_risk.png`.

## Assumptions and limits
Fair coin, independent tosses, fixed stake, no costs, and no limit on starting capital. Real markets have unknown and changing probabilities.

## Possible extensions
- Risk of ruin with limited starting capital
- Position sizing with the Kelly criterion
- A biased coin and transaction costs

*Part of the thequantalpha series. For learning purposes, not financial advice.*
