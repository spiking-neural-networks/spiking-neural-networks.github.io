APP_ID = "lif-neuron"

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
        ## Demo 2.1 — Leaky Integrate-and-Fire Neuron

        A LIF neuron integrates input current, leaks toward rest, and fires when
        membrane potential crosses threshold.
        """
    )
    return


@app.cell
def __(mo):
    i_slider = mo.ui.slider(0.0, 3.0, value=1.2, step=0.1, label="Input current (nA)")
    tau_m_slider = mo.ui.slider(5.0, 30.0, value=15.0, step=1.0, label="τ_m (ms)")
    v_thresh_slider = mo.ui.slider(30.0, 70.0, value=50.0, step=1.0, label="Threshold (mV)")
    tau_ref_slider = mo.ui.slider(0.0, 10.0, value=2.0, step=0.5, label="Refractory (ms)")
    mo.vstack([i_slider, tau_m_slider, v_thresh_slider, tau_ref_slider])
    return i_slider, tau_m_slider, tau_ref_slider, v_thresh_slider


@app.cell
def __(i_slider, np, plt, tau_m_slider, tau_ref_slider, v_thresh_slider):
    dt = 1.0
    t = np.arange(0, 500, dt)
    n = len(t)

    i_in = i_slider.value
    tau_m = tau_m_slider.value
    v_thresh = v_thresh_slider.value
    tau_ref = tau_ref_slider.value
    v_rest, v_reset = 0.0, 0.0

    v = np.zeros(n)
    spikes = []
    ref = 0
    for k in range(n):
        if ref > 0:
            ref -= 1
            v[k] = v_reset
        else:
            dv = (-(v[k - 1] - v_rest) + i_in) / tau_m * dt if k > 0 else 0
            v[k] = (v[k - 1] + dv) if k > 0 else v_rest
            if v[k] >= v_thresh:
                spikes.append(k)
                v[k] = v_reset
                ref = int(tau_ref / dt)

    fig, axes = plt.subplots(2, 1, figsize=(8, 5), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    axes[0].plot(t, v, color="#2563eb", lw=1.5)
    axes[0].axhline(v_thresh, color="#ef4444", ls="--", label="Threshold")
    axes[0].set_ylabel("V_m (mV)")
    axes[0].set_title("LIF membrane potential")
    axes[0].legend(fontsize=8)
    axes[0].grid(True, alpha=0.3)

    if spikes:
        axes[1].eventplot([t[s] for s in spikes], colors="#ef4444", lineoffsets=0.5, linelengths=0.8)
    axes[1].set_ylim(0, 1)
    axes[1].set_yticks([])
    axes[1].set_xlabel("Time (ms)")
    axes[1].set_ylabel("Spikes")
    axes[1].set_title(f"{len(spikes)} spikes")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
