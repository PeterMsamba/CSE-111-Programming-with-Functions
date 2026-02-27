import numpy as np
import matplotlib.pyplot as plt

def projectile_simulator(initial_velocity, launch_angle_deg, g=9.81):
    """
    Simulates the trajectory of a projectile launched from the origin
    and plots its path.

    Parameters:
        initial_velocity (float): The speed at which the projectile is launched (m/s).
        launch_angle_deg (float): The angle above the horizontal (degrees).
        g (float): Acceleration due to gravity (m/s^2).
    """
    # Convert angle from degrees to radians for trigonometric functions
    launch_angle_rad = np.deg2rad(launch_angle_deg)

    # 1. Decompose initial velocity into horizontal (vx) and vertical (vy0) components
    v_x = initial_velocity * np.cos(launch_angle_rad)
    v_y0 = initial_velocity * np.sin(launch_angle_rad)

    # 2. Calculate Time of Flight (T)
    # The total time of flight is when the projectile returns to y = 0.
    # T = 2 * v_y0 / g
    time_of_flight = 2 * v_y0 / g
    
    # Check for invalid angle (must be greater than 0 for a parabolic path)
    if time_of_flight <= 0:
        print("Error: Launch angle must be greater than 0 degrees for a flight path.")
        return

    # 3. Create a time array (t)
    # Use 1000 steps for a smooth plot
    num_steps = 1000
    t = np.linspace(0, time_of_flight, num_steps)

    # 4. Calculate position arrays (x and y) for all time steps
    # x(t) = v_x * t
    x = v_x * t
    
    # y(t) = v_y0 * t - 0.5 * g * t^2
    y = v_y0 * t - 0.5 * g * t**2

    # 5. Calculate Key Metrics
    max_height = (v_y0**2) / (2 * g)
    max_range = v_x * time_of_flight # Or x[-1], which is the last element
    
    # 6. Plotting the Trajectory
    plt.figure(figsize=(10, 6))
    
    # Plot the path
    plt.plot(x, y, label='Projectile Trajectory', color='blue')
    
    # Mark the start and end points
    plt.plot(x[0], y[0], 'go', label='Start (0, 0)')
    plt.plot(max_range, 0, 'ro', label=f'Impact ({max_range:.2f} m, 0)')

    # Mark the maximum height point
    # The time to reach max height is T/2 or v_y0 / g
    t_peak = time_of_flight / 2
    x_peak = v_x * t_peak
    plt.plot(x_peak, max_height, 'k^', markersize=8, label=f'Max Height ({max_height:.2f} m)')

    # Add labels and title
    title_text = (
        f"Projectile Motion Simulation: "
        f"$v_0={initial_velocity:.2f}\\,m/s$, "
        f"$\\theta={launch_angle_deg:.1f}^\\circ$\n"
        f"Range: {max_range:.2f} m | Max Height: {max_height:.2f} m"
    )
    plt.title(title_text)
    plt.xlabel("Horizontal Distance (x) in meters")
    plt.ylabel("Vertical Height (y) in meters")
    
    # Set axis to start at 0
    plt.ylim(bottom=0)
    plt.xlim(left=0)

    # Add a grid and legend
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.gca().set_aspect('equal', adjustable='box') # To make the perspective more accurate
    
    plt.show()

# --- Example Usage ---
print("--- Simple Projectile Motion Simulator ---")

# Example 1: Long range shot
v0_1 = 45.0  # m/s
angle_1 = 45.0 # degrees
print(f"Simulating: v0 = {v0_1} m/s, Angle = {angle_1}°")
projectile_simulator(v0_1, angle_1)

# Example 2: High shot
v0_2 = 30.0  # m/s
angle_2 = 75.0 # degrees
print(f"\nSimulating: v0 = {v0_2} m/s, Angle = {angle_2}°")
projectile_simulator(v0_2, angle_2)