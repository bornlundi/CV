# Numerical ODE Solver: Euler vs. RK4

## Overview

A Python simulation of a damped harmonic oscillator comparing two numerical methods: Euler's Method and Fourth-Order Runge-Kutta (RK4).

Both methods are compared against the exact analytical solution to investigate accuracy and numerical error.

## Methods

- **Euler:** Estimates the next value using the current rate of change.
- **RK4:** Uses four slope estimates per time step to improve accuracy.

## Results

The simulation produces two plots:

1. Position over time, comparing both methods against the exact solution.
2. Maximum numerical error across different time step sizes.

RK4 produces smaller errors than Euler for the tested step sizes. Both methods generally become more accurate as the step size decreases.

## Technologies

- Python
- NumPy
- Matplotlib

## How to Run

```bash
pip install numpy matplotlib
python numerical_ode_solver.py
```

