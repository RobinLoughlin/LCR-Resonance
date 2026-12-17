"""Analysis of the measured impedance of an RLC circuit. Fill in every TODO."""

import json                                  # reads the data file
from pathlib import Path                     # builds file paths that work on any OS

import matplotlib.pyplot as plt              # plotting
import numpy as np                           # arrays and maths
from scipy.optimize import least_squares     # non-linear least-squares fitting

ROOT = Path(__file__).parent                 # the folder containing this script


def load_data():
    """Return frequency (Hz) and complex impedance (ohm), sorted by frequency."""
    with open(ROOT / "data" / "rlc_circuit.json") as file:
        raw = json.load(file)                # a dictionary of lists
    f = np.array(raw["f"])
    z = np.array(raw["z_real"]) + 1j * np.array(raw["z_imag"])  # 1j is sqrt(-1)
    order = np.argsort(f)                    # indices that put f in increasing order
    return f[order], z[order]


def explore(f, z):
    """Week 1: plot |Z| against f, phase against f, and Im Z against Re Z."""
    # TODO: three labelled plots, saved into figures/. Which axes should be logarithmic?


def model(params, f):
    """Week 2: complex impedance of your circuit model at frequencies f."""
    # TODO: unpack params (R, L, C), compute omega, return a complex array
    raise NotImplementedError


def residuals(params, f, z):
    """Week 3: what least_squares minimises. It needs a REAL 1D array."""
    # TODO: how will you handle real and imaginary parts? Should every point
    #       have the same weight when |Z| varies so much?
    raise NotImplementedError


def fit(f, z, guess):
    """Week 3: best-fit parameters and their standard errors."""
    # TODO: call least_squares (look up x_scale: R, L, C differ by many orders)
    # TODO: build the covariance matrix from the Jacobian and reduced chi-squared
    raise NotImplementedError


if __name__ == "__main__":                   # runs only when executed directly
    f, z = load_data()
    print(f"{f.size} points, {f.min():.0f} Hz to {f.max():.0f} Hz")
    explore(f, z)
