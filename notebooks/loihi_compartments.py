APP_ID = "loihi-compartments"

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
        ## Demo 5.2 — Multi-Compartment Neuron (Loihi-style)

        A neuron split into dendrite and soma compartments with different leak
        and coupling. Varying parameters yields distinct spiking patterns.
        """
    )
    return


@app.cell
def __(mo):
    tau_d_slider = mo.ui.slider(5.0, 40.0, value=25.0, step=1.0, label="Dendrite τ (ms)")
    tau_s_slider = mo.ui.slider(5.0, 30.0, value=10.0, step=1.0, label="Soma τ (ms)")
    coupling_slider = mo.ui.slider(0.1, 1.0, value=0.4, step=0.05, label="Coupling strength")
    i_slider = mo.ui.slider(0.5, 3.0, value=1.5, step=0.1, label="Input current (nA)")
    mo.vstack([tau_d_slider, tau_s_slider, coupling_slider, i_slider])
    return coupling_slider, i_slider, tau_d_slider, tau_s_slider


@app.cell
def __(coupling_slider, i_slider, np, plt, tau_d_slider, tau_s_slider):
    dt = 1.0
    t = np.arange(0, 500, dt)
    n = len(t)

    tau_d = tau_d_slider.value
    tau_s = tau_s_slider.value
    g_c = coupling_slider.value
    i_in = i_slider.value
    v_thresh, v_reset = 50.0, 0.0

    vd = np.zeros(n)
    vs = np.zeros(n)
    spikes = []

    for k in range(1, n):
        dvd = (-vd[k - 1] + i_in + g_c * (vs[k - 1] - vd[k - 1])) / tau_d * dt
        dvs = (-vs[k - 1] + g_c * (vd[k - 1] - vs[k - 1])) / tau_s * dt
        vd[k] = vd[k - 1] + dvd
        vs[k] = vs[k - 1] + dvs
        if vs[k] >= v_thresh:
            spikes.append(k)
            vs[k] = v_reset
            vd[k] *= 0.5

    fig, axes = plt.subplots(2, 1, figsize=(8, 5), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    axes[0].plot(t, vd, color="#2563eb", lw=1.5, label="Dendrite")
    axes[0].plot(t, vs, color="#ef4444", lw=1.5, label="Soma")
    axes[0].axhline(v_thresh, color="#6b7280", ls="--", alpha=0.7)
    axes[0].set_ylabel("Potential (mV)")
    axes[0].legend(fontsize=8)
    axes[0].grid(True, alpha=0.3)

    if spikes:
        axes[1].eventplot([t[spikes]], colors="#ef4444", lineoffsets=0.5, linelengths=0.8)
    axes[1].set_ylim(0, 1)
    axes[1].set_yticks([])
    axes[1].set_xlabel("Time (ms)")
    axes[1].set_ylabel("Spikes")
    axes[1].set_title(f"{len(spikes)} soma spikes")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
