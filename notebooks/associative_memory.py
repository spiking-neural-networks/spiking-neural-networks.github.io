APP_ID = "associative-memory"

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
        ## Demo 7.2 — STDP Associative Memory

        Pairwise STDP stores a pattern in synaptic weights. A partial cue
        drives the network toward pattern completion (toy Hopfield-like SNN).
        """
    )
    return


@app.cell
def __(mo):
    cue_slider = mo.ui.slider(0.2, 0.8, value=0.5, step=0.05, label="Cue strength (fraction revealed)")
    lr_slider = mo.ui.slider(0.01, 0.15, value=0.05, step=0.01, label="STDP learning rate")
    mo.hstack([cue_slider, lr_slider])
    return cue_slider, lr_slider


@app.cell
def __(cue_slider, lr_slider, np, plt):
    n = 8
    pattern = np.array([1, -1, 1, -1, -1, 1, -1, 1], dtype=float)

    w = np.zeros((n, n))
    np.fill_diagonal(w, 0)
    for i in range(n):
        for j in range(n):
            if i != j and pattern[i] * pattern[j] > 0:
                w[i, j] += lr_slider.value * 2
            elif i != j:
                w[i, j] -= lr_slider.value * 0.5

    cue_frac = cue_slider.value
    n_reveal = max(2, int(n * cue_frac))
    reveal_idx = np.arange(n_reveal)
    cue = np.zeros(n)
    cue[reveal_idx] = pattern[reveal_idx]

    state = cue.copy()
    history = [state.copy()]
    for _ in range(15):
        new_state = np.sign(w @ state)
        new_state[new_state == 0] = state[new_state == 0]
        state = new_state
        history.append(state.copy())

    history = np.array(history)
    match = np.mean(history[-1] == pattern) * 100

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
    axes[0].bar(range(n), pattern, color=["#2563eb" if p > 0 else "#ef4444" for p in pattern])
    axes[0].set_title("Stored pattern")
    axes[0].set_xlabel("Neuron")
    axes[0].set_ylabel("State")
    axes[0].set_ylim(-1.5, 1.5)

    im = axes[1].imshow(history.T, aspect="auto", cmap="RdBu", vmin=-1, vmax=1, origin="lower")
    axes[1].set_xlabel("Recall step")
    axes[1].set_ylabel("Neuron")
    axes[1].set_title(f"Recall from {n_reveal}/{n} cues — {match:.0f}% match")
    fig.colorbar(im, ax=axes[1], fraction=0.046)
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
