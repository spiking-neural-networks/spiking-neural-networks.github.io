APP_ID = "exponential-characteristics"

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
        ## Demo 0.1 — Exponential Characteristics

        Compare MOSFET weak-inversion drain current with ion-channel conductance.
        Both follow exponential voltage dependence — same math, different substrate.
        """
    )
    return


@app.cell
def __(mo):
    vgs_slider = mo.ui.slider(0.0, 0.6, value=0.3, step=0.01, label="V_GS (V)")
    n_slider = mo.ui.slider(1.2, 2.0, value=1.5, step=0.05, label="Subthreshold slope factor n")
    v_slider = mo.ui.slider(-80.0, 40.0, value=-20.0, step=1.0, label="Membrane V (mV)")
    mo.vstack([vgs_slider, n_slider, v_slider])
    return n_slider, v_slider, vgs_slider


@app.cell
def __(n_slider, np, plt, v_slider, vgs_slider):
    ut = 0.026  # thermal voltage at room temp (V)
    vgs = np.linspace(0, 0.6, 200)
    v_mem = np.linspace(-80, 40, 200)

    n = n_slider.value
    id_weak = np.exp(vgs / (n * ut))
    id_weak = id_weak / id_weak.max()

    # Hodgkin-Huxley-style toy: g increases exponentially with depolarization
    g_ion = np.exp((v_mem + 50) / 15.0)
    g_ion = g_ion / g_ion.max()

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))

    axes[0].plot(vgs * 1000, id_weak, color="#2563eb", lw=2)
    axes[0].axvline(vgs_slider.value * 1000, color="#ef4444", ls="--", alpha=0.8)
    axes[0].set_xlabel("Gate-source voltage (mV)")
    axes[0].set_ylabel("Normalized I_D (weak inversion)")
    axes[0].set_title("MOSFET subthreshold")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(v_mem, g_ion, color="#16a34a", lw=2)
    axes[1].axvline(v_slider.value, color="#ef4444", ls="--", alpha=0.8)
    axes[1].set_xlabel("Membrane potential (mV)")
    axes[1].set_ylabel("Normalized conductance")
    axes[1].set_title("Ion channel (toy model)")
    axes[1].grid(True, alpha=0.3)

    fig.suptitle("Exponential I–V / g–V relationships", fontsize=11)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
