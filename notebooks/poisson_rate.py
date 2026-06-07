APP_ID = "poisson-rate"

import marimo

__generated_with = "0.9.0"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell
def __(mo):
    mo.md(
        """
        ## Demo 2.2 — Poisson Spike Trains

        Poisson neurons fire stochastically with a tunable rate. Mean spike count
        over a window scales linearly with the rate parameter.
        """
    )
    return


@app.cell
def __(mo):
    rate_slider = mo.ui.slider(5.0, 100.0, value=30.0, step=1.0, label="Firing rate (Hz)")
    seed_slider = mo.ui.slider(0, 20, value=0, step=1, label="Random seed")
    mo.hstack([rate_slider, seed_slider])
    return rate_slider, seed_slider


@app.cell
def __(np, plt, rate_slider, seed_slider):
    dt = 1.0
    t = np.arange(0, 1000, dt)
    rate = rate_slider.value
    rng = np.random.default_rng(seed_slider.value)

    p_spike = rate * dt / 1000.0
    spikes = rng.random(len(t)) < p_spike
    spike_times = t[spikes]

    window = 100  # ms
    n_windows = len(t) // window
    counts = np.array([spikes[i * window:(i + 1) * window].sum() for i in range(n_windows)])
    window_centers = np.arange(n_windows) * window + window / 2

    fig, axes = plt.subplots(2, 1, figsize=(8, 5), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    axes[0].eventplot([spike_times], colors="#2563eb", lineoffsets=0.5, linelengths=0.8)
    axes[0].set_ylim(0, 1)
    axes[0].set_yticks([])
    axes[0].set_ylabel("Spikes")
    axes[0].set_title(f"Poisson train — target rate {rate:.0f} Hz, observed {len(spike_times):.0f} spikes/s")
    axes[0].grid(True, alpha=0.3, axis="x")

    axes[1].bar(window_centers, counts, width=window * 0.8, color="#16a34a", alpha=0.7)
    axes[1].axhline(rate * window / 1000, color="#ef4444", ls="--", label="Expected count/window")
    axes[1].set_xlabel("Time (ms)")
    axes[1].set_ylabel("Count / 100 ms")
    axes[1].legend(fontsize=8)
    axes[1].grid(True, alpha=0.3, axis="y")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
