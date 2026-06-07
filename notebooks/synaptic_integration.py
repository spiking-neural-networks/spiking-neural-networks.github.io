APP_ID = "synaptic-integration"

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
        ## Demo 3.1 — Synaptic Integration

        One postsynaptic LIF neuron receives spikes from three Poisson inputs.
        Adjust synaptic weights to see how excitation and inhibition shape output.
        """
    )
    return


@app.cell
def __(mo):
    w1_slider = mo.ui.slider(-2.0, 2.0, value=1.0, step=0.1, label="Weight 1")
    w2_slider = mo.ui.slider(-2.0, 2.0, value=0.8, step=0.1, label="Weight 2")
    w3_slider = mo.ui.slider(-2.0, 2.0, value=-0.5, step=0.1, label="Weight 3")
    seed_slider = mo.ui.slider(0, 10, value=1, step=1, label="Seed")
    mo.vstack([w1_slider, w2_slider, w3_slider, seed_slider])
    return seed_slider, w1_slider, w2_slider, w3_slider


@app.cell
def __(np, plt, seed_slider, w1_slider, w2_slider, w3_slider):
    dt = 1.0
    t = np.arange(0, 500, dt)
    n = len(t)
    weights = [w1_slider.value, w2_slider.value, w3_slider.value]
    rates = [40.0, 25.0, 35.0]
    rng = np.random.default_rng(seed_slider.value)

    input_spikes = []
    for rate in rates:
        p = rate * dt / 1000.0
        input_spikes.append(rng.random(n) < p)

    tau_m, v_thresh, v_reset, v_rest = 15.0, 50.0, 0.0, 0.0
    v = np.zeros(n)
    out_spikes = []
    for k in range(n):
        i_syn = sum(w * input_spikes[j][k] for j, w in enumerate(weights))
        dv = (-(v[k - 1] - v_rest) + i_syn * 5.0) / tau_m * dt if k > 0 else 0
        v[k] = (v[k - 1] + dv) if k > 0 else v_rest
        if v[k] >= v_thresh:
            out_spikes.append(k)
            v[k] = v_reset

    fig, axes = plt.subplots(4, 1, figsize=(8, 6), sharex=True, gridspec_kw={"height_ratios": [1, 1, 1, 2]})
    colors = ["#2563eb", "#16a34a", "#f97316"]
    for j in range(3):
        times = t[np.array(input_spikes[j])]
        axes[j].eventplot([times], colors=colors[j], lineoffsets=0.5, linelengths=0.8)
        axes[j].set_ylim(0, 1)
        axes[j].set_yticks([])
        axes[j].set_ylabel(f"In {j+1} (w={weights[j]:.1f})")
    axes[3].plot(t, v, color="#7c3aed", lw=1.5)
    axes[3].axhline(v_thresh, color="#ef4444", ls="--")
    if out_spikes:
        axes[3].plot(t[out_spikes], [v_thresh] * len(out_spikes), "v", color="#ef4444", ms=6)
    axes[3].set_xlabel("Time (ms)")
    axes[3].set_ylabel("V_m (mV)")
    axes[3].set_title(f"Output: {len(out_spikes)} spikes")
    axes[3].grid(True, alpha=0.3)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
