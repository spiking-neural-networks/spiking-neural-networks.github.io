APP_ID = "surrogate-gradient"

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
        ## Demo 4.3 — Surrogate Gradient Toy

        Spikes are non-differentiable, but a smooth surrogate lets gradient descent
        adjust synaptic weight to match a target firing rate.
        """
    )
    return


@app.cell
def __(mo):
    target_slider = mo.ui.slider(10.0, 80.0, value=40.0, step=1.0, label="Target rate (Hz)")
    beta_slider = mo.ui.slider(1.0, 20.0, value=5.0, step=0.5, label="Surrogate width β")
    steps_slider = mo.ui.slider(5, 30, value=15, step=1, label="Gradient steps")
    mo.vstack([target_slider, beta_slider, steps_slider])
    return beta_slider, steps_slider, target_slider


@app.cell
def __(beta_slider, np, plt, steps_slider, target_slider):
    dt = 1.0
    t = np.arange(0, 200, dt)
    n = len(t)
    target_rate = target_slider.value
    beta = beta_slider.value
    n_steps = steps_slider.value

    def sigmoid_surrogate(v, thresh=50.0):
        return 1.0 / (1.0 + np.exp(-beta * (v - thresh)))

    def simulate_rate(weight):
        v = 0.0
        tau_m, v_thresh = 15.0, 50.0
        spikes = 0
        for k in range(n):
            dv = (-v + weight * 2.0) / tau_m * dt
            v += dv
            if v >= v_thresh:
                spikes += 1
                v = 0.0
        return spikes / (len(t) / 1000.0)

    w = 0.3
    w_history = [w]
    rate_history = [simulate_rate(w)]

    for _ in range(n_steps):
        v = 0.0
        tau_m, v_thresh = 15.0, 50.0
        grad_accum = 0.0
        for k in range(n):
            dv = (-v + w * 2.0) / tau_m * dt
            v += dv
            grad_accum += sigmoid_surrogate(v, v_thresh)
            if v >= v_thresh:
                v = 0.0
        rate = simulate_rate(w)
        loss_grad = 2 * (rate - target_rate) * (n / 1000.0)
        w -= 0.05 * loss_grad * grad_accum / n
        w = np.clip(w, 0.05, 3.0)
        w_history.append(w)
        rate_history.append(simulate_rate(w))

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
    v_plot = np.linspace(0, 70, 200)
    axes[0].plot(v_plot, sigmoid_surrogate(v_plot), color="#2563eb", lw=2)
    axes[0].axvline(50, color="#ef4444", ls="--", label="Threshold")
    axes[0].set_xlabel("Membrane potential (mV)")
    axes[0].set_ylabel("Surrogate ∂s/∂v")
    axes[0].set_title("Sigmoid surrogate")
    axes[0].legend(fontsize=8)
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(rate_history, "o-", color="#16a34a", label="Observed rate")
    axes[1].axhline(target_rate, color="#ef4444", ls="--", label="Target")
    axes[1].set_xlabel("Gradient step")
    axes[1].set_ylabel("Firing rate (Hz)")
    axes[1].set_title(f"Weight → {w_history[-1]:.2f}")
    axes[1].legend(fontsize=8)
    axes[1].grid(True, alpha=0.3)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
