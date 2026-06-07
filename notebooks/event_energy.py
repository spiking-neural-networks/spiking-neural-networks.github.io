APP_ID = "event-energy"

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
        ## Demo 5.1 — Event-Driven vs Clocked Energy

        Pedagogical comparison: a clocked dense layer always computes,
        while an event-driven SNN only pays energy for active neurons.
        """
    )
    return


@app.cell
def __(mo):
    n_slider = mo.ui.slider(100, 2000, value=500, step=50, label="Network size N")
    active_slider = mo.ui.slider(0.01, 0.5, value=0.05, step=0.01, label="Active fraction (SNN)")
    e_op_slider = mo.ui.slider(0.1, 5.0, value=1.0, step=0.1, label="Energy per op (a.u.)")
    mo.vstack([n_slider, active_slider, e_op_slider])
    return active_slider, e_op_slider, n_slider


@app.cell
def __(active_slider, e_op_slider, np, n_slider, plt):
    n = n_slider.value
    active_frac = active_slider.value
    e_op = e_op_slider.value

    e_clocked = n * n * e_op
    e_event = n * n * active_frac * e_op
    savings = (1 - e_event / e_clocked) * 100

    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(
        ["Clocked\ndense", "Event-driven\nsparse"],
        [e_clocked, e_event],
        color=["#ef4444", "#16a34a"],
        width=0.5,
    )
    ax.set_ylabel("Relative energy (a.u.)")
    ax.set_title(f"N={n}, active={active_frac*100:.0f}% → {savings:.0f}% savings")
    for bar, val in zip(bars, [e_clocked, e_event]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f"{val:.0f}", ha="center", va="bottom")
    ax.grid(True, alpha=0.3, axis="y")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
