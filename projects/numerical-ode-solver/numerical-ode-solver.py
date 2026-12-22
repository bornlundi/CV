"""Compare Euler's method and RK4 on a damped harmonic oscillator.

Both numerical solutions are compared with the exact analytical solution.
The script also measures maximum absolute position error for several step sizes.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# Physical parameters for the damped harmonic oscillator.
MASS = 1.0
DAMPING = 0.4
SPRING_CONSTANT = 4.0

# Initial conditions and simulation horizon.
INITIAL_POSITION = 1.0
INITIAL_VELOCITY = 0.0
FINAL_TIME = 20.0

# Step sizes used to compare numerical accuracy.
STEP_SIZES = [0.2, 0.1, 0.05, 0.025, 0.0125]


# Constants used in the analytical solution.
damping_rate = DAMPING / (2 * MASS)
natural_frequency = np.sqrt(SPRING_CONSTANT / MASS)
damped_frequency = np.sqrt(natural_frequency**2 - damping_rate**2)


def exact(time):
    """Return the analytical position of the underdamped oscillator."""
    coefficient_a = INITIAL_POSITION
    coefficient_b = (
        INITIAL_VELOCITY + damping_rate * INITIAL_POSITION
    ) / damped_frequency

    return np.exp(-damping_rate * time) * (
        coefficient_a * np.cos(damped_frequency * time)
        + coefficient_b * np.sin(damped_frequency * time)
    )


def derivatives(position, velocity):
    """Return dx/dt and dv/dt for the first-order system."""
    dx_dt = velocity
    dv_dt = (
        -(DAMPING / MASS) * velocity
        -(SPRING_CONSTANT / MASS) * position
    )
    return dx_dt, dv_dt


def solve(step_size, method):
    """Solve the oscillator with Euler's method or fourth-order RK4."""
    if step_size <= 0:
        raise ValueError("step_size must be positive.")

    if method not in ("Euler", "RK4"):
        raise ValueError("method must be either 'Euler' or 'RK4'.")

    number_of_steps = round(FINAL_TIME / step_size)

    # Require an exact number of equal steps to reach FINAL_TIME.
    if not np.isclose(number_of_steps * step_size, FINAL_TIME):
        raise ValueError("step_size must divide FINAL_TIME evenly.")

    times = np.linspace(0, FINAL_TIME, number_of_steps + 1)
    position = INITIAL_POSITION
    velocity = INITIAL_VELOCITY
    positions = [position]

    for _ in range(number_of_steps):
        if method == "Euler":
            # Euler uses the slope at the beginning of the time step.
            dx, dv = derivatives(position, velocity)
            position += step_size * dx
            velocity += step_size * dv

        else:
            # RK4 combines four slope estimates for a more accurate update.
            k1_x, k1_v = derivatives(position, velocity)

            k2_x, k2_v = derivatives(
                position + step_size * k1_x / 2,
                velocity + step_size * k1_v / 2,
            )

            k3_x, k3_v = derivatives(
                position + step_size * k2_x / 2,
                velocity + step_size * k2_v / 2,
            )

            k4_x, k4_v = derivatives(
                position + step_size * k3_x,
                velocity + step_size * k3_v,
            )

            position += step_size * (
                k1_x + 2 * k2_x + 2 * k3_x + k4_x
            ) / 6

            velocity += step_size * (
                k1_v + 2 * k2_v + 2 * k3_v + k4_v
            ) / 6

        positions.append(position)

    return times, np.array(positions)


def main():
    """Run both methods, compare errors, print results, and save the plot."""
    # Compare the methods at a representative step size.
    comparison_step = 0.1
    times, euler_positions = solve(comparison_step, "Euler")
    _, rk4_positions = solve(comparison_step, "RK4")
    exact_positions = exact(times)

    # Calculate the maximum absolute error for each tested step size.
    euler_errors = []
    rk4_errors = []

    for step_size in STEP_SIZES:
        step_times, euler_result = solve(step_size, "Euler")
        _, rk4_result = solve(step_size, "RK4")
        exact_result = exact(step_times)

        euler_error = np.max(np.abs(euler_result - exact_result))
        rk4_error = np.max(np.abs(rk4_result - exact_result))

        euler_errors.append(euler_error)
        rk4_errors.append(rk4_error)

    print("Maximum absolute position error")
    print(f"{'Step size':>12} {'Euler':>15} {'RK4':>15}")
    for step_size, euler_error, rk4_error in zip(
        STEP_SIZES, euler_errors, rk4_errors
    ):
        print(f"{step_size:12.5f} {euler_error:15.8e} {rk4_error:15.8e}")

    # Create a side-by-side comparison of position and numerical error.
    figure, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].plot(times, exact_positions, label="Exact", linewidth=2)
    axes[0].plot(times, euler_positions, "--", label="Euler")
    axes[0].plot(times, rk4_positions, ":", label="RK4")
    axes[0].set_title("Damped Harmonic Oscillator")
    axes[0].set_xlabel("Time (seconds)")
    axes[0].set_ylabel("Position (metres)")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    axes[1].loglog(STEP_SIZES, euler_errors, "o-", label="Euler")
    axes[1].loglog(STEP_SIZES, rk4_errors, "o-", label="RK4")
    axes[1].set_title("Numerical Error vs. Step Size")
    axes[1].set_xlabel("Step Size (seconds)")
    axes[1].set_ylabel("Maximum Absolute Error")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    figure.tight_layout()

    # Save the plot in the results folder beside this Python file.
    results_dir = Path(__file__).resolve().parent / "results"
    results_dir.mkdir(exist_ok=True)
    figure.savefig(
        results_dir / "ODE_solver.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()


if __name__ == "__main__":
    main()
