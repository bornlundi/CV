
# Import Libs
import numpy as np
import matplotlib.pyplot as plt

# Assumptions
S0 = 100 # stocks at $100 
mu = 0.08 # assume 8% annual return , not gauranteed however
sigma = 0.20 # 20% standard stock fluctation/ volatility
T = 1 # just 1 year in the future stock price we look for
days = 252 # only 252 trading days in a year
simulations = 10000 # iterate 10k possible stock price paths
dt = T / days # our daily times steps of 1/252

# Random markets

Z = np.random.normal(
    0, 1,
    size=(days, simulations)
) # 0 mean, 1 stdev, in matrix size of 252*10¨5 to be our random market shock

# daily stock price growth using Brownian motion

daily_growth = np.exp(
    (mu - 0.5 * sigma**2) * dt
    + sigma * np.sqrt(dt) * Z
) #  e raiseed to the deterministic + random compoenent.



# calculate all possible stock price paths across size row, down simulations column for next price

price_paths = S0 * np.vstack([
    np.ones(simulations),
    np.cumprod(daily_growth, axis=0)
])

# get final stock prices. 

final_prices = price_paths[-1, :] # get last entry from each col


# stats and percentiles

expected_price = np.mean(final_prices) # average price of all finals


median_price = np.percentile(final_prices, 50) # middle price of all finals


lower = np.percentile(final_prices, 2.5) # bottom 2.5%


upper = np.percentile(final_prices, 97.5) # bottom 97.5%


# 8. DISPLAY OUR RESULTS

print("Expected final price:", expected_price) # mean prices
print("Median final price:", median_price) # median price
print(f"2.5th percentile: {lower}") #95% confidence interval
print(f"97.5th percentile: {upper}")

# 9. GRAPH OUR SIMULATED STOCK PRICE PATHS

plt.plot(price_paths[:, :100], alpha=0.3) # alpha to get transparent lines
plt.xlabel("Trading Days")
plt.ylabel("Stock Price ($)")
plt.title("Monte Carlo Stock Price Simulation")
plt.show()

# 10. GRAPH THE DISTRIBUTION OF FINAL STOCK PRICES

plt.hist(final_prices, bins=50)
plt.xlabel("Final Stock Price ($)")
plt.ylabel("Frequency")
plt.title("Distribution of Simulated Final Prices")
plt.show()
