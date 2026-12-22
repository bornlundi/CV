# Monte Carlo Stock Price Simulator

## Overview
A simple Python project that uses the Monte Carlo method to simulate possible future stock prices.

The program generates 10,000 possible stock price paths over 252 trading days using random daily price movements.

## Features
- Simulates future stock prices.
- Uses random sampling to model market movements.
- Calculates average and median final prices.
- Estimates a 95% range of possible outcomes.
- Visualizes simulations using Matplotlib.

## Libraries
- NumPy
- Matplotlib

## Purpose
To explore how probability, randomness and statistical modelling can be applied to financial markets.
# Model Methodology

## Objective

This project uses Monte Carlo simulation to generate possible future stock prices using Geometric Brownian Motion (GBM).

The goal is to explore different possible price movements by running multiple simulations and analyzing their results.

## Geometric Brownian Motion

GBM is a mathematical model used to represent how stock prices change over time.

The continuous-time equation is:

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
$$

Where:

- $S_t$ = Stock price
- $\mu$ = Expected return (drift)
- $\sigma$ = Volatility
- $dt$ = Change in time
- $dW_t$ = Random movement (Brownian motion)

For the simulations, I use the discrete-time version of GBM:

$$
S_{t+\Delta t} =
S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+\sigma\sqrt{\Delta t}Z_t
\right]
$$

Where $Z_t$ is a random value drawn from a standard normal distribution.

This equation is applied repeatedly to generate different possible stock price paths.

## Monte Carlo Simulation

The simulation follows these steps:

1. Collect historical stock price data.
2. Calculate historical returns.
3. Estimate expected returns and volatility.
4. Generate random values for each simulation.
5. Apply the GBM equation to generate possible future prices.
6. Repeat the process and analyze the results.

## Analyzing Results

After running the simulations, I look at:

- **Mean:** Average simulated stock price.
- **Median:** Middle simulated stock price.
- **95% Interval:** Range containing the middle 95% of simulated outcomes (2.5th to 97.5th percentiles).

These measurements help show the range of possible outcomes rather than relying on a single predicted price.

## Limitations

GBM is a simplified model of how stock prices behave. It assumes that expected returns and volatility remain constant over time.

In reality, markets are more complicated. Unexpected events, market crashes and changing volatility can all affect stock prices.

For this reason, the simulations should be treated as possible scenarios rather than accurate predictions of future prices.

## Results

### Simulated Stock Price Paths
Multiple stock price trajectories are generated using Geometric Brownian Motion, illustrating the range of possible future price movements.

![Stock Simulations](results/paths.png)

### Distribution of Final Stock Prices
The histogram shows the distribution of simulated final stock prices, illustrating the range and likelihood of different outcomes under the model.

![Price Distribution](results/finalprices.png)

