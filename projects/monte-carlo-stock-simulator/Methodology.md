# Model Methodology

## Objective

The project uses Monte Carlo methods to generate many possible stock-price trajectories under a Geometric Brownian Motion (GBM) model. It is intended to illustrate stochastic modelling, random sampling, and the interpretation of simulated outcome distributions.

## Geometric Brownian Motion

The continuous-time GBM process is

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t.
$$

Here, $S_t$ denotes the stock price, $\mu$ the drift, $\sigma$ the volatility, and $W_t$ standard Brownian motion.

For a time step $\Delta t$, the exact GBM discretization is

$$
S_{t+\Delta t}
=
S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+\sigma\sqrt{\Delta t}Z_t
\right],
\qquad Z_t\sim N(0,1).
$$

Each simulated path is produced by drawing a sequence of independent standard-normal shocks and applying the update repeatedly.

## Monte Carlo procedure

1.  Obtain historical price observations for the selected asset.
2.  Calculate returns from the historical price series.
3.  Estimate the drift and volatility using the approach implemented in the Python script.
4.  Generate random shocks for each simulation and time step.
5.  Apply the GBM update to construct simulated paths.
6.  Summarize the simulated prices using averages, medians, and percentile intervals.

## Important implementation detail

The exact return definition, annualization convention, drift estimator, volatility estimator, and percentile calculation must match the code in `mc.py`. Document any changes here when the implementation is refined. In particular, distinguish a central 95% interval (2.5th to 97.5th percentiles) from a one-sided 5th-to-95th percentile range.

## Limitations

GBM is a simplifying model. It assumes constant drift and volatility and normally distributed increments in log prices. Actual financial markets can exhibit jumps, volatility clustering, fat tails, changing correlations, and structural breaks. Simulated paths should therefore be treated as conditional model scenarios rather than forecasts.
