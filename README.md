# Demo · Moon Choir

[![Download on sloppack](https://sloppack.github.io/badge.svg)](https://sloppack.github.io/apps/sloppack/sloppack-example-python/)

Crescents in a circular score. A small interactive python example in the [sloppack](https://sloppack.github.io/) art series.

[Open the artwork](https://sloppack.github.io/sloppack-example-python/) · Move **Phase** and save a standalone SVG print.

![Moon Choir preview](preview.png)

## Build locally

Use Python 3 to build, then serve the output with Python or any static web server.

```sh
python3 build.py && cp style.css art.js save.js dist/
python3 -m http.server --directory dist 8080
```

Open http://localhost:8080/. The native generator produces the SVG geometry at build time. Plain JavaScript handles the slider in the browser.

The Pages workflow deploys the static build on pushes to main. This is a web example. To package it for Linux, follow the [publisher guide](https://sloppack.github.io/AGENTS.md).
