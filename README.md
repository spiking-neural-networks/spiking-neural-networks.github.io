# Neuromorphic Computing — Interactive Whitepaper

An interactive whitepaper on spiking neural networks and neuromorphic hardware, built as a static site with embedded marimo/Pyodide demo islands.

Live site: [spiking-neural-networks.github.io](https://spiking-neural-networks.github.io)

## Repository layout

- `site/` — Astro static site (MDX chapters, layout, styling)
- `notebooks/` — marimo Python notebooks for interactive demos
- `scripts/build_islands.py` — compiles notebooks into `site/public/islands/`
- `snn_technical_guide.md` — engineering design document
- `snn_written_guide.md` — chapter prose and bibliographies

## Local development

```bash
# Optional: build interactive marimo islands (requires marimo)
pip install marimo numpy matplotlib
python scripts/build_islands.py

cd site
npm install
npm run dev
```

Open `http://localhost:4321`.

## Production build

```bash
python scripts/build_islands.py
cd site && npm run build
```

Output is written to `site/dist/`.

## Deployment

Pushes to `main` trigger GitHub Actions (`.github/workflows/deploy.yml`), which builds marimo islands, compiles the Astro site, and deploys to GitHub Pages.

## Interactive demos

Each chapter embeds focused SNN/neuromorphic demos (LIF neurons, STDP, event cameras, energy models, etc.) as marimo islands running in the browser via Pyodide. Without marimo installed locally, `build_islands.py` emits static SVG placeholders; CI installs marimo for full interactivity.
