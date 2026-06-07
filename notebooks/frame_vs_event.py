APP_ID = "frame-vs-event"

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
        ## Demo 6.1 — Frame vs Event Stream

        A moving bar produces dense frame samples but sparse, asynchronous events
        (ON/OFF polarity) — the natural input for neuromorphic processors.
        """
    )
    return


@app.cell
def __(mo):
    speed_slider = mo.ui.slider(1.0, 8.0, value=3.0, step=0.5, label="Bar speed (px/frame)")
    contrast_slider = mo.ui.slider(0.2, 1.0, value=0.8, step=0.05, label="Contrast")
    mo.hstack([speed_slider, contrast_slider])
    return contrast_slider, speed_slider


@app.cell
def __(contrast_slider, np, plt, speed_slider):
    grid = 16
    n_frames = 8
    speed = speed_slider.value
    contrast = contrast_slider.value

    frames = []
    events = []  # (t, x, y, polarity)

    for f in range(n_frames):
        frame = np.zeros((grid, grid))
        cx = int(2 + f * speed) % (grid + 4) - 2
        for x in range(max(0, cx), min(grid, cx + 3)):
            frame[:, x] = contrast
        frames.append(frame)

        if f > 0:
            diff = frame - frames[f - 1]
            ys, xs = np.where(np.abs(diff) > 0.05)
            for y, x in zip(ys, xs):
                events.append((f, x, y, 1 if diff[y, x] > 0 else -1))

    fig, axes = plt.subplots(1, 2, figsize=(9, 4))

    combined_frame = np.hstack(frames)
    axes[0].imshow(combined_frame, cmap="gray", aspect="auto", vmin=0, vmax=1)
    axes[0].set_title(f"Frame sequence ({n_frames} frames)")
    axes[0].set_xlabel("Time →")
    axes[0].set_ylabel("Y")

    if events:
        ev = np.array(events)
        colors = ["#2563eb" if p > 0 else "#ef4444" for p in ev[:, 3]]
        axes[1].scatter(ev[:, 1], ev[:, 2], c=colors, s=20, alpha=0.8)
        for e in events:
            axes[1].annotate("", xy=(e[1] + 0.3, e[2]), xytext=(e[1], e[2]),
                             arrowprops=dict(arrowstyle="->", color="#6b7280", lw=0.5))
    axes[1].set_xlim(-0.5, grid - 0.5)
    axes[1].set_ylim(grid - 0.5, -0.5)
    axes[1].set_title(f"Events ({len(events)} total, sparse)")
    axes[1].set_xlabel("X")
    axes[1].set_ylabel("Y")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
