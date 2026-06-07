APP_ID = "stdp-curve"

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
        ## Demo 4.1 — Pair-Based STDP Curve

        Weight change Δw depends on spike timing Δt = t_post − t_pre.
        Pre-before-post strengthens; post-before-pre weakens.
        """
    )
    return


@app.cell
def __(mo):
    tau_plus_slider = mo.ui.slider(5.0, 40.0, value=20.0, step=1.0, label="τ₊ (ms)")
    tau_minus_slider = mo.ui.slider(5.0, 40.0, value=20.0, step=1.0, label="τ₋ (ms)")
    a_plus_slider = mo.ui.slider(0.01, 0.2, value=0.1, step=0.01, label="A₊")
    dt_slider = mo.ui.slider(-80.0, 80.0, value=15.0, step=1.0, label="Δt = t_post − t_pre (ms)")
    mo.vstack([tau_plus_slider, tau_minus_slider, a_plus_slider, dt_slider])
    return a_plus_slider, dt_slider, tau_minus_slider, tau_plus_slider


@app.cell
def __(a_plus_slider, dt_slider, np, plt, tau_minus_slider, tau_plus_slider):
    tau_p = tau_plus_slider.value
    tau_m = tau_minus_slider.value
    a_p = a_plus_slider.value
    a_m = a_p * 0.8

    dt_arr = np.linspace(-100, 100, 400)
    dw_arr = np.where(
        dt_arr > 0,
        a_p * np.exp(-dt_arr / tau_p),
        -a_m * np.exp(dt_arr / tau_m),
    )

    dt_sel = dt_slider.value
    dw_sel = a_p * np.exp(-dt_sel / tau_p) if dt_sel > 0 else -a_m * np.exp(dt_sel / tau_m)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(dt_arr, dw_arr, color="#2563eb", lw=2)
    ax.axhline(0, color="#6b7280", lw=0.8)
    ax.axvline(0, color="#6b7280", lw=0.8)
    ax.plot(dt_sel, dw_sel, "o", color="#ef4444", ms=12, zorder=5, label=f"Δt={dt_sel:.0f} ms, Δw={dw_sel:.3f}")
    ax.set_xlabel("Δt = t_post − t_pre (ms)")
    ax.set_ylabel("Δw")
    ax.set_title("STDP learning window")
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
