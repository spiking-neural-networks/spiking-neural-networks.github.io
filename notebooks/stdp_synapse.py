APP_ID = "stdp-synapse"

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
        ## Demo 4.2 — Synapse Under STDP

        Repeated spike pairings drive synaptic weight evolution.
        Choose pre-before-post (potentiation) or post-before-pre (depression).
        """
    )
    return


@app.cell
def __(mo):
    dt_pair_slider = mo.ui.slider(-30.0, 30.0, value=10.0, step=1.0, label="Pair Δt (ms)")
    n_pairs_slider = mo.ui.slider(5, 30, value=15, step=1, label="Number of pairings")
    lr_slider = mo.ui.slider(0.01, 0.2, value=0.05, step=0.01, label="Learning rate")
    mo.vstack([dt_pair_slider, n_pairs_slider, lr_slider])
    return dt_pair_slider, lr_slider, n_pairs_slider


@app.cell
def __(dt_pair_slider, lr_slider, n_pairs_slider, np, plt):
    dt_pair = dt_pair_slider.value
    n_pairs = n_pairs_slider.value
    lr = lr_slider.value
    tau_p, tau_m, a_p, a_m = 20.0, 20.0, 0.1, 0.08

    pair_interval = 80  # ms between pairings
    t_max = n_pairs * pair_interval + 50
    t = np.arange(0, t_max, 1.0)

    pre_times = [i * pair_interval for i in range(n_pairs)]
    post_times = [pt + dt_pair for pt in pre_times]

    w = 0.5
    w_trace = [w]
    w_times = [0.0]

    for pt, qt in zip(pre_times, post_times):
        dt = qt - pt
        dw = lr * (a_p * np.exp(-dt / tau_p) if dt > 0 else -a_m * np.exp(dt / tau_m))
        w = np.clip(w + dw, 0.0, 1.0)
        w_trace.append(w)
        w_times.append(qt)

    fig, axes = plt.subplots(2, 1, figsize=(8, 5), sharex=True, gridspec_kw={"height_ratios": [1, 2]})
    axes[0].eventplot([pre_times, post_times], colors=["#2563eb", "#ef4444"], lineoffsets=[0.3, 0.7], linelengths=0.5)
    axes[0].set_ylim(0, 1)
    axes[0].set_yticks([0.3, 0.7])
    axes[0].set_yticklabels(["Pre", "Post"])
    axes[0].set_title("Spike rasters")
    axes[0].grid(True, alpha=0.3, axis="x")

    axes[1].plot(w_times, w_trace, "o-", color="#16a34a", lw=2, ms=4)
    axes[1].set_xlabel("Time (ms)")
    axes[1].set_ylabel("Synaptic weight")
    axes[1].set_ylim(0, 1.05)
    axes[1].set_title(f"Final weight: {w_trace[-1]:.3f}")
    axes[1].grid(True, alpha=0.3)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
