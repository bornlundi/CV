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
# Methodology

## 1. Objective

Compare Euler's Method and Fourth-Order Runge-Kutta (RK4) by solving a damped harmonic oscillator and measuring their accuracy against an exact solution.

## 2. System

The oscillator is described by:

$$
m\frac{d^2x}{dt^2}+c\frac{dx}{dt}+kx=0
$$

The simulation uses:

| Parameter | Value |
|---|---:|
| Mass | 1.0 kg |
| Damping | 0.4 |
| Spring constant | 4.0 N/m |
| Initial position | 1.0 m |
| Initial velocity | 0.0 m/s |
| Simulation time | 20 s |

## 3. Numerical Methods

The second-order equation is rewritten as two first-order equations:

$$
\frac{dx}{dt}=v
$$

$$
\frac{dv}{dt}=-\frac{c}{m}v-\frac{k}{m}x
$$

**Euler's Method** estimates the next value using the current slope:

$$
y_{n+1}=y_n+hf(t_n,y_n)
$$

**RK4** uses four slope estimates to calculate a more accurate next value:

$$
y_{n+1}=y_n+\frac{h}{6}(k_1+2k_2+2k_3+k_4)
$$

## 4. Error Analysis

The exact analytical solution provides a reference for measuring numerical error.

Absolute error is calculated as:

$$
E=|x_{\text{numerical}}-x_{\text{exact}}|
$$

Maximum error is measured across five step sizes:

$$
h=0.2,\ 0.1,\ 0.05,\ 0.025,\ 0.0125
$$

## 5. Results

The simulation compares both methods using:

- Position vs. time.
- Maximum error vs. step size.

Euler has first-order global accuracy, while RK4 has fourth-order global accuracy.

For sufficiently small step sizes, their errors are expected to decrease approximately as $O(h)$ and $O(h^4)$, respectively.

## 6. Conclusion

RK4 provides greater accuracy than Euler for the tested step sizes. Reducing the step size improves both methods, demonstrating the relationship between numerical accuracy and computational step size.

## Results

### Numerical Solution Comparison and Numerical Error Comparison
It's found that RK4 follows the analytical solution more closely than Euler's Method, demonstrating the improved accuracy of fourth-order integration. Where both methods become more accurate as the step size decreases. RK4 demonstrates a faster reduction in global error compared to Euler's Method.

![ODE Comparison and Error Comparison](results/ODE_solver.png)
