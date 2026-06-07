APP_ID = "rc-membrane"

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
        ## Demo 1.1 — RC Membrane Charging

        A neuron's membrane behaves like an RC circuit: capacitance C stores charge,
        leak resistance R sets the time constant τ = R·C.
        """
    )
    return


@app.cell
def __(mo):
    r_slider = mo.ui.slider(5.0, 50.0, value=20.0, step=1.0, label="R (MΩ)")
    c_slider = mo.ui.slider(50.0, 200.0, value=100.0, step=5.0, label="C (pF)")
    i_slider = mo.ui.slider(0.0, 2.0, value=0.5, step=0.05, label="Input current (nA)")
    mo.vstack([r_slider, c_slider, i_slider])
    return c_slider, i_slider, r_slider


@app.cell
def __(c_slider, i_slider, np, plt, r_slider):
    dt = 1.0  # ms
    t = np.arange(0, 500, dt)
    r = r_slider.value  # MΩ
    c = c_slider.value  # pF
    i_in = i_slider.value  # nA

    tau = r * c / 1000.0  # ms (MΩ·pF → ms)
    v_rest = 0.0
    v_thresh = 50.0

    v = np.zeros(len(t))
    v[0] = v_rest
    for k in range(1, len(t)):
        dv = (-(v[k - 1] - v_rest) + i_in * r) / tau * dt
        v[k] = v[k - 1] + dv

    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.plot(t, v, color="#2563eb", lw=2, label=r"$V_m(t)$")
    ax.axhline(v_thresh, color="#ef4444", ls="--", label="Threshold")
    ax.axhline(v_rest + i_in * r, color="#16a34a", ls=":", label="Steady state")
    ax.fill_between(t, 0, v, alpha=0.1, color="#2563eb")
    ax.set_xlabel("Time (ms)")
    ax.set_ylabel("Membrane potential (mV)")
    ax.set_title(f"τ = R·C = {tau:.1f} ms")
    ax.legend(loc="lower right", fontsize=8)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
