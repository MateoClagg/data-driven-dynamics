"""Time-delay dynamic mode decomposition on a scalar sensor stream."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


def forecast(signal, delays, rank, horizon):
    """Infer a reduced linear operator, then roll forward from the last window."""
    signal = np.asarray(signal, dtype=float)
    if signal.ndim != 1 or not 1 <= delays < signal.size or horizon < 1:
        raise ValueError("Expected a scalar history, valid window and positive horizon")
    history = sliding_window_view(signal, delays).T
    x, y = history[:, :-1], history[:, 1:]
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    cutoff = np.finfo(float).eps * max(x.shape) * s[0]
    if not 1 <= rank <= np.count_nonzero(s > cutoff):
        raise ValueError("Requested rank exceeds numerical rank or is nonpositive")
    basis = u[:, :rank]
    operator = basis.T @ y @ (vt[:rank].T / s[:rank])
    state = basis.T @ history[:, -1]
    predictions = np.empty(horizon)
    for i in range(horizon):
        state = operator @ state
        predictions[i] = basis[-1] @ state
    return predictions


def benchmark():
    t = np.arange(400)
    clean = np.sin(0.15*t) + 0.4*np.cos(0.39*t)
    observed = clean + np.random.default_rng(17).normal(0, 0.05, len(t))
    train, target = observed[:300], clean[300:]
    results = {"Persistence": np.full(len(target), train[-1])}
    for delays, rank in [(1, 1), (32, 2), (32, 4), (32, 12)]:
        results[f"Window {delays}, rank {rank}"] = forecast(train, delays, rank, len(target))
    for name, pred in results.items():
        print(f"{name:22} RMSE {np.mean((target-pred)**2)**0.5:.5f}")
    return target, results


if __name__ == "__main__":
    benchmark()
