import numpy as np
import matplotlib.pyplot as plt

# let's get our system
m = 1.0                       # mass (kg)
c = 0.4                       # damp coeff
k = 4.0                       # k value (N/m)

x0 = 1.0                      # start pos (metres)
v0 = 0.0                      # start pos/t (metres/second)
T = 20                         # simtime (seconds)

# first the exact solution
# notice this system is underdamped c < k

gamma = c / (2 * m)           # damping
w0 = np.sqrt(k / m)           # natural ang f
wd = np.sqrt(w0**2 - gamma**2)  # damped ang f

def exact(t): # get theoretical position to compare methods against, using expnential becasue oscillations decrease
    A = x0
    B = (v0 + gamma * x0) / wd
    return np.exp(-gamma*t) * (
        A*np.cos(wd*t) + B*np.sin(wd*t)
    )

# we define our differential equations

def derivatives(x, v):
    dx = v # how fast position changes
    dv = -(c/m)*v - (k/m)*x # a rearrange of of F = ma = forces and dividing m across to set up ode
    return dx, dv # Return both rates of change.

# Numerical Solver 

def solve(dt, method): # dt is timestep size, method is Euler or RK4

    steps = int(T / dt)       # Number of calculations
    x, v = x0, v0             # Reset starting conditions
    times = np.linspace(0, T, steps + 1) # our times we will graph against
    positions = [x] # store intitial pos before timesteps. 
    for i in range(steps): # complete until reaching T 

        if method == "Euler":
            dx, dv = derivatives(x, v) # current slope to estimate the next value.
            x += dt * dx # update pos and v using one estimate
            v += dt * dv

        else:
            # RK4 uses four slope estimates instead of just one.

            a1, b1 = derivatives(x, v) # first est: slope at beginning
            a2, b2 = derivatives(x + dt*a1/2, v + dt*b1/2) # second est: slope halfway through
            a3, b3 = derivatives(x + dt*a2/2, v + dt*b2/2) # third est: slope halfway again
            a4, b4 = derivatives(x + dt*a3, v + dt*b3) # slope at the end of step. 
            x += dt*(a1 + 2*a2 + 2*a3 + a4)/6 # weighted average combination of slopes gotten. 
            v += dt*(b1 + 2*b2 + 2*b3 + b4)/6
        positions.append(x) # save position for later use

    
    return times, np.array(positions) # return times and positions. 

# compare methods
   
dt = 0.1  # arbitrary choice
times, euler = solve(dt, "Euler") # run sim for both methods
_, rk4 = solve(dt, "RK4")
actual = exact(times) # calculate theoretical exact for both methods. 

# Get Error 
step_sizes = [0.2, 0.1, 0.05, 0.025, 0.0125] # try out different sizes of course. 
euler_errors = [] # our error list. 
rk4_errors = []

for step in step_sizes:
    t, e = solve(step, "Euler") # get euler
    _, r = solve(step, "RK4") # get RK4
    actual_step = exact(t) # get exact to compare

    euler_errors.append(np.max(np.abs(e - actual_step))) # get real difference. 
    rk4_errors.append(np.max(np.abs(r - actual_step)))

# Display Results

fig, axes = plt.subplots(1, 2, figsize=(13, 5)) # two side by side graphs

axes[0].plot(times, actual, label="Exact", linewidth=2) # 1 compares calcd pos over time
axes[0].plot(times, euler, "--", label="Euler")
axes[0].plot(times, rk4, ":", label="RK4")

axes[0].set_title("Damped Harmonic Oscillator")
axes[0].set_xlabel("Time (seconds)")
axes[0].set_ylabel("Position (metres)")
axes[0].legend()
axes[0].grid()

axes[1].loglog(step_sizes, euler_errors, "o-", label="Euler") # 2 compares error as step size decreases, use log scale to see 
axes[1].loglog(step_sizes, rk4_errors, "o-", label="RK4")

axes[1].set_title("Numerical Error vs. Step Size")
axes[1].set_xlabel("Step Size (seconds)")
axes[1].set_ylabel("Maximum Absolute Error")
axes[1].legend()
axes[1].grid()

plt.tight_layout()
plt.show()

