
# Numerical ODE Solver: Euler vs. Runge-Kutta (RK4)

## Overview

This project uses Python to simulate a damped harmonic oscillator and compare two numerical methods: Euler's Method and the Fourth-Order Runge-Kutta Method (RK4).

Both methods are compared against the exact mathematical solution to measure their accuracy and understand how numerical error changes with different time step sizes.

## Objectives

- Implement Euler's Method and RK4 in Python.
- Simulate the motion of a damped harmonic oscillator.
- Compare numerical solutions against the exact solution.
- Measure numerical error across different time step sizes.
- Visualize the results using Matplotlib.

## Numerical Methods

**Euler's Method:** Uses the current rate of change to estimate the next position and velocity.

**Runge-Kutta (RK4):** Uses four slope estimates during each time step to produce a more accurate approximation.

## Results

The simulation compares both numerical methods using two plots:

1. **Position vs. Time:** Shows how closely each method follows the exact solution.
2. **Error vs. Step Size:** Shows how numerical accuracy changes as the time step decreases.

RK4 is expected to produce smaller errors than Euler's Method. Both methods generally become more accurate when smaller time steps are used.

## Technologies

- Python
- NumPy
- Matplotlib

## How to Run

Install the required libraries:

```bash
pip install numpy matplotlib
```

Run the simulation:

```bash
python numerical_ode_solver.py
```

## Purpose

This project was developed to explore numerical integration, differential equations, and the application of computational methods to physical systems.

