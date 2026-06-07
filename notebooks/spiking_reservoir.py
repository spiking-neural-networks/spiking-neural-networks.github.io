APP_ID = "spiking-reservoir"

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
        ## Demo 7.1 — Spiking Reservoir

        A small recurrent SNN acts as a dynamical reservoir. Different leak
        constants and connectivity affect how input patterns are transformed.
        """
    )
    return


@app.cell
def __(mo):
    leak_slider = mo.ui.slider(0.85, 0.99, value=0.93, step=0.01, label="Leak factor")
    conn_slider = mo.ui.slider(0.1, 0.6, value=0.3, step=0.05, label="Connection probability")
    pattern_slider = mo.ui.slider(0, 2, value=0, step=1, label="Input pattern (0/1/2)")
    mo.vstack([leak_slider, conn_slider, pattern_slider])
    return conn_slider, leak_slider, pattern_slider


@app.cell
def __(conn_slider, leak_slider, np, pattern_slider, plt):
    n_neurons = 20
    dt = 1.0
    t = np.arange(0, 300, dt)
    n_steps = len(t)

    rng = np.random.default_rng(42)
    w = (rng.random((n_neurons, n_neurons)) < conn_slider.value).astype(float)
    np.fill_diagonal(w, 0)
    w *= rng.normal(0.5, 0.2, (n_neurons, n_neurons))

    patterns = [
        np.array([1, 0, 1, 0, 1] + [0] * (n_neurons - 5)),
        np.array([0, 1, 0, 1, 0] + [1] * (n_neurons - 5)),
        np.array([1, 1, 0, 0, 1, 1, 0, 0] + [0] * (n_neurons - 8)),
    ]
    inp = patterns[pattern_slider.value]

    v = np.zeros(n_neurons)
    spikes = np.zeros((n_neurons, n_steps))
    leak = leak_slider.value
    thresh = 0.8

    for k in range(n_steps):
        i_in = inp * 0.3 if k < 50 else 0
        v = leak * v + w @ spikes[:, k - 1] * 0.1 + i_in if k > 0 else inp * 0.3
        fired = v >= thresh
        spikes[:, k] = fired.astype(float)
        v[fired] = 0

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(spikes, aspect="auto", cmap="Greys", interpolation="nearest", origin="lower")
    ax.set_xlabel("Time (ms)")
    ax.set_ylabel("Neuron")
    ax.set_title(f"Reservoir raster — pattern {pattern_slider.value}, leak={leak:.2f}")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
