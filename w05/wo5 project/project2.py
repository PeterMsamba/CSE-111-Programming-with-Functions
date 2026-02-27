import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def exponential_decay(t, N0, decay_constant):
    """
    The mathematical model for radioactive decay.

    Parameters:
        t (array): Time elapsed.
        N0 (float): Initial number of nuclei at t=0.
        decay_constant (float): The decay constant (lambda, λ).

    Returns:
        array: The number of nuclei remaining at time t.
    """
    return N0 * np.exp(-decay_constant * t)

def analyze_decay_data(N0_true, lambda_true, time_max, noise_level=50):
    """
    Simulates radioactive decay data, fits an exponential curve to it,
    and reports the calculated half-life.
    """
    print("--- Radioactive Decay Analyzer ---")
    
    # --- 1. Define Known (True) Parameters ---
    # The half-life is the time it takes for N0 to drop to N0/2.
    # T_half = ln(2) / lambda
    T_half_true = np.log(2) / lambda_true
    print(f"True Decay Constant (λ): {lambda_true:.4f} s⁻¹")
    print(f"True Half-Life (T½): {T_half_true:.2f} s")
    print("-" * 40)


    # --- 2. Simulate the Data (The 'Experiment') ---
    
    # Generate time points (e.g., sample every half-second for time_max seconds)
    t_data = np.linspace(0, time_max, 100)
    
    # Generate ideal (noiseless) counts
    N_ideal = exponential_decay(t_data, N0_true, lambda_true)
    
    # Add random Gaussian noise to simulate experimental error and randomness
    N_data = N_ideal + np.random.normal(0, noise_level, N_ideal.shape)
    
    # Ensure no counts are negative (not physically possible)
    N_data[N_data < 0] = 0

    # --- 3. Perform Curve Fitting ---

    # Define initial guess for the fitting parameters:
    # N0_guess: Slightly less than the starting point of the noisy data
    # lambda_guess: A rough estimate (e.g., based on T_half = 10s -> lambda = ln(2)/10)
    N0_guess = N_data[0] * 0.95 
    lambda_guess = np.log(2) / (time_max / 5) # Simple heuristic guess
    
    initial_guess = [N0_guess, lambda_guess]

    # Use SciPy's curve_fit to find the best-fit parameters (popt) and covariance (pcov)
    try:
        popt, pcov = curve_fit(exponential_decay, t_data, N_data, p0=initial_guess,
                               bounds=([0, 0], [N0_true * 2, 1])) # Add bounds for stability
    except RuntimeError:
        print("Error: Curve fitting failed. Try adjusting initial parameters.")
        return

    # Extract the fitted parameters
    N0_fitted = popt[0]
    lambda_fitted = popt[1]
    
    # Calculate the fitted half-life
    T_half_fitted = np.log(2) / lambda_fitted
    
    print("--- Fitted Results ---")
    print(f"Fitted Initial Nuclei (N₀): {N0_fitted:.2f}")
    print(f"Fitted Decay Constant (λ): {lambda_fitted:.4f} s⁻¹")
    print(f"Calculated Half-Life (T½): {T_half_fitted:.2f} s")


    # --- 4. Visualization ---
    
    # Generate the smooth best-fit curve using the fitted parameters
    t_curve = np.linspace(0, time_max, 500)
    N_fit_curve = exponential_decay(t_curve, N0_fitted, lambda_fitted)

    plt.figure(figsize=(10, 6))
    
    # Plot the simulated experimental data (noisy points)
    plt.scatter(t_data, N_data, label='Simulated Data (N vs t)', color='orange', s=15)
    
    # Plot the best-fit curve
    plt.plot(t_curve, N_fit_curve, label=f'Best Fit Curve (T½ = {T_half_fitted:.2f} s)', color='blue', linewidth=2)
    
    # Add a marker for the true half-life on the best-fit curve
    N_at_half = N0_fitted / 2
    # Interpolate to find the time corresponding to N_at_half, this is just an estimate for plotting
    t_at_half = T_half_fitted 
    plt.plot([t_at_half, t_at_half], [0, N_at_half], 'k--', linewidth=1)
    plt.plot(t_at_half, N_at_half, 'ko', label=f'Fitted Half-Life Point')

    # Labels and Title
    plt.title("Simulated Radioactive Decay and Curve Fit")
    plt.xlabel("Time (s)")
    plt.ylabel("Number of Nuclei Remaining (N)")
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.ylim(bottom=0)
    plt.show()

# --- Main Execution ---

if __name__ == "__main__":
    # Parameters for the simulation:
    INITIAL_NUCLEI = 20000.0  # N0: Start with 20,000 nuclei
    TRUE_DECAY_CONSTANT = 0.05  # lambda (λ): True decay rate (e.g., 0.05 s⁻¹)
    MAX_TIME = 80.0  # Time in seconds for the simulation
    NOISE_MAGNITUDE = 500.0 # Standard deviation of the noise (higher value = more "experimental" noise)
    
    analyze_decay_data(
        N0_true=INITIAL_NUCLEI,
        lambda_true=TRUE_DECAY_CONSTANT,
        time_max=MAX_TIME,
        noise_level=NOISE_MAGNITUDE
    )