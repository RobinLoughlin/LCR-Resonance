import json                                  # reads the data file
from pathlib import Path                     # builds file paths that work on any OS
import matplotlib.pyplot as plt              # plotting
import numpy as np                           # arrays and maths
from scipy.optimize import least_squares     # non-linear least-squares fitting

ROOT = Path(__file__).parent                 # the folder containing this script


def load_data():
    """Return frequency (Hz) and complex impedance (ohm), sorted by frequency."""
    with open(ROOT / "data" / "rlc_circuit.json") as file:
        raw = json.load(file)      
    f = np.array(raw["f"])
    z = np.array(raw["z_real"]) + 1j * np.array(raw["z_imag"])
    order = np.argsort(f)                    # indices that put f in increasing order
    return f[order], z[order]


def explore(f, z):
    """Plot |Z| against f, phase against f, and Im Z against Re Z."""

    # Plots
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12, 4))
    ax1.loglog(f, np.abs(z), 'o')
    ax1.set_title('|Z| against f')
    ax1.set_xlabel('Frequency /Hz')
    ax1.set_ylabel(r'Magnitude of impedance /$\Omega$')
    ax2.semilogx(f, np.angle(z), 'o')
    ax2.set_title('Phase against f')
    ax2.set_xlabel('Frequency /Hz')
    ax2.set_ylabel('Phase /rad')
    ax3.plot(np.real(z), np.imag(z), 'o')
    ax3.set_aspect('equal', adjustable='datalim')
    ax3.set_title('Nyquist plot')
    ax3.set_xlabel('Re(Z) /$\Omega$')
    ax3.set_ylabel('Im(Z) /$\Omega$')
    fig.tight_layout()
    fig.savefig(ROOT / "figures" / "exploration.png", dpi=200)
    plt.show()


def model(params, f):
    """Complex impedance of your circuit model at frequencies f."""
    R, L, C = params
    omega = 2 * np.pi * f
    D = (1 - omega**2 * L * C)**2 +(omega * R * C)**2
    Z = (R + 1j * (omega * L - omega * R**2 * C - omega**3 * L**2 * C)) / D
    return Z


def overlay(guesses, z, f):
    f_dense = np.logspace(2, 4, 2000)

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12, 6))

    ax1.loglog(f, np.abs(z), 'o', label='Data')
    ax1.set_title('Predicted model overlayed with data')
    ax1.set_xlabel('Frequency /Hz')
    ax1.set_ylabel('|Z| /$\Omega$')
    ax1.legend()

    ax2.semilogx(f, np.angle(z), 'o', label='Data')
    ax2.set_title('Phase against f')
    ax2.set_xlabel('Frequency /Hz')
    ax2.set_ylabel('Phase /rad')
    ax2.legend()

    ax3.plot(np.real(z), np.imag(z), 'o', label='Data')
    ax3.set_aspect('equal', adjustable='datalim')
    ax3.set_title('Nyquist plot')
    ax3.set_xlabel('Re(Z) /$\Omega$')
    ax3.set_ylabel('Im(Z) /$\Omega$')
    ax3.legend()

    for params in guesses:
        z_model = model(params, f_dense)
        ax1.loglog(f_dense, np.abs(z_model), '-', label='Model')
        ax2.semilogx(f_dense, np.angle(z_model), '-', label='Model')
        ax3.plot(np.real(z_model), np.imag(z_model), '-', label='Model')

    fig.tight_layout()
    plt.savefig(ROOT / "figures" / "Overlay.png", dpi=200)
    plt.show()


def residuals(params, f, z):
    """Week 3: what least_squares minimises. It needs a REAL 1D array."""
    # TODO: how will you handle real and imaginary parts? Should every point
    #       have the same weight when |Z| varies so much?
    raise NotImplementedError


def fit(f, z, guess):
    """Best-fit parameters and their standard errors."""
    # TODO: call least_squares (look up x_scale: R, L, C differ by many orders)
    # TODO: build the covariance matrix from the Jacobian and reduced chi-squared
    raise NotImplementedError


if __name__ == "__main__":                   # runs only when executed directly
    f, z = load_data()
    print(f"{f.size} points, {f.min():.0f} Hz to {f.max():.0f} Hz")
    guesses = [
    (10, 1e-3, 1e-6),
    (10, 2e-3, 1e-6),
    (20, 1e-3, 1e-6),
    ]
    explore(f, z)
    overlay(guesses, z, f)

