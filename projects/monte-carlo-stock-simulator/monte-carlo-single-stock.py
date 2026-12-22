"""Simulate possible stock-price paths with Geometric Brownian Motion.

The model uses illustrative assumptions for the initial price, annual drift,
and annual volatility. It does not download or estimate historical market data.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# Model assumptions (annualized, except for the initial stock price).
INITIAL_PRICE = 100.0
ANNUAL_DRIFT = 0.08
ANNUAL_VOLATILITY = 0.20
YEARS = 1
TRADING_DAYS = 252
SIMULATIONS = 10_000
RANDOM_SEED = 42

# Convert the one-year horizon into daily time steps.
dt = YEARS / TRADING_DAYS

# A fixed seed makes the results reproducible when the script is rerun.
rng = np.random.default_rng(RANDOM_SEED)

# Generate one standard-normal random shock for every day and simulation.
# The array has 252 rows (days) and 10,000 columns (simulated paths).
random_shocks = rng.standard_normal(size=(TRADING_DAYS, SIMULATIONS))

# Exact GBM time-step formula:
# S(t + dt) = S(t) * exp((mu - sigma^2 / 2) * dt + sigma * sqrt(dt) * Z)
daily_growth = np.exp(
    (ANNUAL_DRIFT - 0.5 * ANNUAL_VOLATILITY**2) * dt
    + ANNUAL_VOLATILITY * np.sqrt(dt) * random_shocks
)

# Multiply the daily growth factors together to build each price path.
# The first row contains the common initial stock price.
price_paths = INITIAL_PRICE * np.vstack(
    [
        np.ones(SIMULATIONS),
        np.cumprod(daily_growth, axis=0),
    ]
)

# The last row contains the final simulated price for each path.
final_prices = price_paths[-1, :]

# Summarize the distribution of simulated final prices.
mean_price = np.mean(final_prices)
median_price = np.median(final_prices)
lower_percentile = np.percentile(final_prices, 2.5)
upper_percentile = np.percentile(final_prices, 97.5)

print(f"Mean final price:     ${mean_price:.2f}")
print(f"Median final price:   ${median_price:.2f}")
print(
    "95% simulation interval: "
    f"${lower_percentile:.2f} to ${upper_percentile:.2f}"
)

# Save figures in the results folder beside this Python file.
results_dir = Path(__file__).resolve().parent / "results"
results_dir.mkdir(exist_ok=True)

# Plot a sample of 100 paths so the chart remains readable.
plt.figure(figsize=(10, 6))
plt.plot(price_paths[:, :100], alpha=0.3, linewidth=0.8)
plt.xlabel("Trading Days")
plt.ylabel("Stock Price ($)")
plt.title("Monte Carlo Stock Price Simulation")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(results_dir / "paths.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# Plot the distribution of all simulated final prices.
plt.figure(figsize=(10, 6))
plt.hist(final_prices, bins=50, edgecolor="black", linewidth=0.4)
plt.xlabel("Final Stock Price ($)")
plt.ylabel("Frequency")
plt.title("Distribution of Simulated Final Prices")
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig(results_dir / "finalprices.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()
