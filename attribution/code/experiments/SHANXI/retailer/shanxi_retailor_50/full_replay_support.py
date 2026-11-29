"""Shared numerical plumbing for the full-period proposal generator continuation.

There is no proposal generator, candidate catalogue or strategy selector here.
"""
import numpy as np
from gurobi_policy_replay_support import inputs, expected_cap, expected_two_price, fixed


def safe_ratio(actual, forecast):
    """A zero historical forecast cannot identify a multiplicative correction.

    Use a neutral ratio for that observation, matching the existing offline
    calibration convention. Actual forecasts and submission bounds are untouched.
    """
    return np.divide(actual, forecast, out=np.ones_like(actual, dtype=float), where=forecast > 1e-9)
