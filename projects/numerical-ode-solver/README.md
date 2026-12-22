# Numerical ODE Solver: Euler vs. RK4

## Overview

A Python project that solves a damped harmonic oscillator using two numerical methods: Euler's method and the fourth-order Runge-Kutta method (RK4).

Both numerical solutions are compared against the exact analytical solution. The project also measures how the maximum numerical error changes as the integration step size is reduced.

## The System

The damped harmonic oscillator is described by:

$$
m\frac{d^2x}{dt^2}+c\frac{dx}{dt}+kx=0
$$

The simulation uses the following parameters:

| Parameter | Value |
|---|---:|
| Mass | 1.0 kg |
| Damping coefficient | 0.4 kg/s |
| Spring constant | 4.0 N/m |
| Initial position | 1.0 m |
| Initial velocity | 0.0 m/s |
| Simulation time | 20 s |

## Numerical Methods

The second-order equation is rewritten as a system of two first-order equations:

$$
\frac{dx}{dt}=v
$$

$$
\frac{dv}{dt}=-\frac{c}{m}v-\frac{k}{m}x
$$

**Euler's method** uses the slope at the beginning of each time step:

$$
y_{n+1}=y_n+hf(t_n,y_n)
$$

**RK4** combines four slope estimates to update the solution:

$$
y_{n+1}=y_n+\frac{h}{6}(k_1+2k_2+2k_3+k_4)
$$

Euler has first-order global accuracy, while RK4 has fourth-order global accuracy for sufficiently smooth problems.

## Error Analysis

The exact analytical solution provides a reference for measuring numerical error.

The absolute position error at a time step is:

$$
E=|x_{\text{numerical}}-x_{\text{exact}}|
$$

For each method, the program records the maximum absolute error over the full simulation interval using these step sizes:

$$
h=0.2,\ 0.1,\ 0.05,\ 0.025,\ 0.0125
$$

The script prints an error table and plots maximum error against step size on logarithmic axes.

## Results

The left plot compares the numerical position estimates with the analytical solution. The right plot shows how the maximum absolute error changes with the step size.

RK4 is expected to track the analytical solution more closely than Euler for these step sizes. Reducing the step size decreases the numerical error for both methods, with RK4 generally showing a faster reduction.

![ODE Comparison and Error Comparison](results/ODE_solver.png)

## Technologies

- Python
- NumPy
- Matplotlib

## How to Run

From this project directory:

```bash
pip install numpy matplotlib
python numerical-ode-solver.py
```

The script prints the maximum-error comparison and saves the plot to `results/ODE_solver.png`.
