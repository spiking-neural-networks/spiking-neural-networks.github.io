APP_ID = "event-edge-detector"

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
        ## Demo 6.2 — Event-Driven Edge Detector

        A grid of LIF neurons accumulates DVS-like events; local contrast
        crossings produce spike responses that trace edges.
        """
    )
    return


@app.cell
def __(mo):
    thresh_slider = mo.ui.slider(1.0, 8.0, value=3.0, step=0.5, label="Spike threshold")
    decay_slider = mo.ui.slider(0.5, 0.95, value=0.8, step=0.05, label="Membrane decay")
    mo.hstack([thresh_slider, decay_slider])
    return decay_slider, thresh_slider


@app.cell
def __(decay_slider, np, plt, thresh_slider):
    grid = 12
    rng = np.random.default_rng(0)

    img = np.zeros((grid, grid))
    img[3:9, 4:8] = 1.0
    img += rng.normal(0, 0.05, (grid, grid))

    events = []
    for y in range(1, grid - 1):
        for x in range(1, grid - 1):
            lap = -4 * img[y, x] + img[y-1, x] + img[y+1, x] + img[y, x-1] + img[y, x+1]
            if abs(lap) > 0.3:
                events.append((x, y, 1 if lap > 0 else -1))

    thresh = thresh_slider.value
    decay = decay_slider.value
    membrane = np.zeros((grid, grid))
    spike_map = np.zeros((grid, grid))

    for x, y, pol in events:
        membrane[y, x] += pol * 2.0
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                ny, nx = y + dy, x + dx
                if 0 <= ny < grid and 0 <= nx < grid:
                    membrane[ny, nx] += pol * 0.5
        membrane *= decay
        fired = membrane >= thresh
        spike_map[fired] += 1
        membrane[fired] = 0

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.5))
    axes[0].imshow(img, cmap="gray", vmin=0, vmax=1)
    axes[0].set_title("Input")
    if events:
        ev = np.array(events)
        colors = ["#2563eb" if p > 0 else "#ef4444" for p in ev[:, 2]]
        axes[1].scatter(ev[:, 0], ev[:, 1], c=colors, s=15)
    axes[1].set_xlim(-0.5, grid - 0.5)
    axes[1].set_ylim(grid - 0.5, -0.5)
    axes[1].set_title(f"DVS events ({len(events)})")
    axes[2].imshow(spike_map, cmap="hot", vmin=0)
    axes[2].set_title("Edge spikes")
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
