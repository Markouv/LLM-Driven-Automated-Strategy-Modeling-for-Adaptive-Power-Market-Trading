"""Frozen deterministic forecasting policy: no history or adaptation inputs."""
import numpy as np

def build_distribution(forecast):
    return dict(scenarios=np.clip(np.asarray(forecast, dtype=float), -1000., 20300.)[None],
                weights=np.ones(1), options={})
