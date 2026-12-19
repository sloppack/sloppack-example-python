"""Generate an offline interactive print from SVG moon phases."""
from pathlib import Path

moons = []
for i in range(24):
    angle = 15 * i
    radius = 17 + i / 3
    moons.append(
        f'<g transform="rotate({angle}) translate(0 -158)">'
        f'<circle r="{radius}" fill="currentColor"/>'
        f'<circle r="{radius}" fill="#121324" class="shadow"/></g>'
    )
template = Path("index.html").read_text()
Path("dist").mkdir(exist_ok=True)
Path("dist/index.html").write_text(template.replace("<!--print-->", "".join(moons)))
