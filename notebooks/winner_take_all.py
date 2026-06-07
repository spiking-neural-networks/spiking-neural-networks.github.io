APP_ID = "winner-take-all"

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
        ## Demo 3.2 — Winner-Take-All Microcircuit

        Two excitatory neurons compete via a shared inhibitory interneuron.
        Past a certain input imbalance, one neuron dominates and suppresses the other.
        """
    )
    return


@app.cell
def __(mo):
    bias_slider = mo.ui.slider(-1.0, 1.0, value=0.3, step=0.05, label="Input bias (E1 − E2)")
    inh_w_slider = mo.ui.slider(0.5, 3.0, value=1.5, step=0.1, label="Inhibitory weight")
    mo.hstack([bias_slider, inh_w_slider])
    return bias_slider, inh_w_slider


@app.cell
def __(bias_slider, inh_w_slider, np, plt):
    dt = 1.0
    t = np.arange(0, 500, dt)
    n = len(t)
    bias = bias_slider.value
    w_inh = inh_w_slider.value

    i_base = 1.0
    i_e1 = i_base + bias
    i_e2 = i_base - bias

    tau_m, v_thresh, v_reset, v_rest = 15.0, 50.0, 0.0, 0.0
    tau_ref = 3.0
    ref_steps = int(tau_ref / dt)

    v = [np.zeros(n), np.zeros(n), np.zeros(n)]  # E1, E2, I
    spikes = [[], [], []]
    refs = [0, 0, 0]

    for k in range(n):
        i_syn = [
            i_e1 - w_inh * (1 if k > 0 and v[2][k - 1] >= v_thresh else 0),
            i_e2 - w_inh * (1 if k > 0 and v[2][k - 1] >= v_thresh else 0),
            0.3 * (1 if k > 0 and v[0][k - 1] >= v_thresh else 0)
            + 0.3 * (1 if k > 0 and v[1][k - 1] >= v_thresh else 0),
        ]
        for idx in range(3):
            if refs[idx] > 0:
                refs[idx] -= 1
                v[idx][k] = v_reset
            else:
                dv = (-(v[idx][k - 1] - v_rest) + i_syn[idx] * 8.0) / tau_m * dt if k > 0 else 0
                v[idx][k] = (v[idx][k - 1] + dv) if k > 0 else v_rest
                if v[idx][k] >= v_thresh:
                    spikes[idx].append(k)
                    v[idx][k] = v_reset
                    refs[idx] = ref_steps

    fig, axes = plt.subplots(3, 1, figsize=(8, 5), sharex=True)
    labels = ["Excitatory 1", "Excitatory 2", "Inhibitory"]
    colors = ["#2563eb", "#16a34a", "#ef4444"]
    for idx, ax in enumerate(axes):
        if spikes[idx]:
            ax.eventplot([t[spikes[idx]]], colors=colors[idx], lineoffsets=0.5, linelengths=0.8)
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_ylabel(labels[idx])
        ax.set_title(f"{len(spikes[idx])} spikes", fontsize=9)
    axes[-1].set_xlabel("Time (ms)")
    fig.suptitle("WTA circuit raster", fontsize=11)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
