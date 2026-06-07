APP_ID = "weak-inversion"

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
        ## Demo 1.2 — Weak vs Strong Inversion

        In weak inversion, drain current grows exponentially with gate voltage.
        In strong inversion, current follows a quasi-linear (square-law) dependence.
        """
    )
    return


@app.cell
def __(mo):
    vth_slider = mo.ui.slider(0.2, 0.5, value=0.35, step=0.01, label="Threshold V_th (V)")
    n_slider = mo.ui.slider(1.2, 2.0, value=1.5, step=0.05, label="Subthreshold factor n")
    mo.hstack([vth_slider, n_slider])
    return n_slider, vth_slider


@app.cell
def __(n_slider, np, plt, vth_slider):
    ut = 0.026
    vgs = np.linspace(0, 0.8, 300)
    vth = vth_slider.value
    n = n_slider.value

    i_weak = np.exp((vgs - vth) / (n * ut))
    i_weak[vgs < vth - 0.1] = i_weak[vgs >= vth - 0.1][0] * 0.01
    i_strong = np.maximum(vgs - vth, 0) ** 2

    i_weak_n = i_weak / i_weak.max()
    i_strong_n = i_strong / i_strong.max() if i_strong.max() > 0 else i_strong

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.semilogy(vgs * 1000, i_weak_n + 1e-4, color="#2563eb", lw=2, label="Weak inversion")
    ax.plot(vgs * 1000, i_strong_n, color="#f97316", lw=2, label="Strong inversion")
    ax.axvline(vth * 1000, color="#6b7280", ls="--", alpha=0.7, label="V_th")
    ax.fill_between(
        vgs * 1000, 1e-4, i_weak_n + 1e-4,
        where=(vgs < vth + 0.05), alpha=0.1, color="#2563eb",
        label="Neuromorphic region",
    )
    ax.set_xlabel("Gate-source voltage (mV)")
    ax.set_ylabel("Normalized drain current")
    ax.set_title("MOSFET operating regimes")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3, which="both")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
