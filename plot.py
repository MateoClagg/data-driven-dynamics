import matplotlib.pyplot as plt
from forecast import benchmark

target, forecasts = benchmark()
fig, axes = plt.subplots(2, 1, figsize=(10, 5), sharex=True, layout="constrained")
for ax, (name, pred) in zip(axes, list(forecasts.items())[2:4]):
    ax.plot(target, color="#17374c", lw=3, label="Clean signal")
    ax.plot(pred, "--", color="#c54a24", lw=2, label="Forecast")
    ax.set_title(name, loc="left", weight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel("Amplitude")
axes[0].legend(ncol=2, frameon=False)
axes[-1].set_xlabel("Steps after training (zero indexed)")
fig.savefig("forecast.png", dpi=150)
