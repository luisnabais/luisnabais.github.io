"""Static SVG charts for EV road-trip posts, rendered at build time (no JavaScript).

In a post (Markdown, raw HTML), a placeholder such as

    <div class="trip-chart" data-chart="consumption" data-trip="2026-09-benidorm"></div>
    <div class="trip-chart" data-chart="soc" data-trip="2026-09-benidorm"></div>

is replaced by inline SVG built from TRIP_DATA_PATH/<trip>.json (produced by
tools/trip_report.py), in the post's language. Colours are CSS classes, so the
charts follow the site's light/dark theme. Each chart is rendered twice (wide
and narrow) and a CSS container query shows the one that fits. Details on
hover come from native SVG <title> tooltips; the tables in the post are the
full data view.
"""

import json
import os
import re
from html import escape

from pelican import signals

PLACEHOLDER = re.compile(
    r'<div class="trip-chart" data-chart="(?P<kind>\w+)" data-trip="(?P<trip>[\w.-]+)"\s*>\s*</div>')

STRINGS = {
    "en": {
        "avg": "Trip average", "kwh100": "kWh/100 km", "km": "km", "speed": "Avg. speed",
        "temp": "Avg. temp.", "energy": "Energy used", "time": "Driving time", "soc": "Battery",
        "charged": "Charged", "cost": "Cost", "note": "Note",
        "consumption": "Consumption per leg, in kWh per 100 km",
        "soc_label": "Battery level along the route, by distance driven",
    },
    "pt": {
        "avg": "Média da viagem", "kwh100": "kWh/100 km", "km": "km", "speed": "Vel. média",
        "temp": "Temp. média", "energy": "Energia gasta", "time": "Tempo de condução", "soc": "Bateria",
        "charged": "Carregado", "cost": "Custo", "note": "Nota",
        "consumption": "Consumo por troço, em kWh por 100 km",
        "soc_label": "Nível de bateria ao longo do percurso, por distância percorrida",
    },
}

WIDE, NARROW = 640, 340


class Chart:
    """Small helpers bound to a language."""

    def __init__(self, lang):
        self.lang = lang if lang in STRINGS else "en"
        self.s = STRINGS[self.lang]

    def label(self, obj):
        return obj if isinstance(obj, str) else obj.get(self.lang) or obj["en"]

    def num(self, n, digits=0):
        text = f"{n:,.{digits}f}"
        if self.lang == "pt":
            # pt-PT: decimal comma; no thousands separator below 10 000
            text = text.replace(",", " ").replace(".", ",")
            if abs(n) < 10000:
                text = text.replace(" ", "")
        return text

    @staticmethod
    def duration(minutes):
        h, m = divmod(minutes, 60)
        return f"{h}h{m:02d}" if h else f"{m} min"

    @staticmethod
    def text_width(text, size):
        return len(text) * size * 0.56  # good-enough estimate for the system sans


def svg_text(x, y, content, cls, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{escape(content)}</text>'


def bar_path(x0, y, w, h):
    """Horizontal bar: square at the baseline, 4px rounded data end."""
    r = min(4, w / 2, h / 2)
    return (f"M{x0:.1f},{y:.1f}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r:.1f}"
            f"a{r},{r} 0 0 1 {-r},{r}h{-(w - r):.1f}z")


def consumption_svg(c, data, width):
    s = c.s
    row_h, bar_h, group_gap, top, right = 46, 14, 30, 26, 48
    legs = []
    for di, d in enumerate(data["directions"]):
        for li, leg in enumerate(d["legs"]):
            legs.append((leg, di, li == 0, c.label(d["name"])))
    max_v = -(-max(l[0]["kwh100"] for l in legs) // 5) * 5
    plot_w = width - right
    xs = lambda v: v / max_v * plot_w
    height = top + len(legs) * row_h + (len(data["directions"]) - 1) * group_gap + 22

    out = [f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{escape(s["consumption"])}">']
    v = 0
    while v <= max_v:
        cls = "axis-line" if v == 0 else "grid-line"
        out.append(f'<line x1="{xs(v):.1f}" x2="{xs(v):.1f}" y1="{top - 6}" y2="{height - 22}" class="{cls}"/>')
        out.append(svg_text(xs(v), height - 6, c.num(v), "axis-text", "start" if v == 0 else "middle"))
        v += 5

    y = top
    for i, (leg, di, first, dir_name) in enumerate(legs):
        if i and first:
            y += group_gap
        name = f'{c.label(leg["from"])} → {c.label(leg["to"])}'
        tip = [name,
               f'{s["kwh100"]}: {c.num(leg["kwh100"], 1)}',
               f'{s["km"]}: {c.num(leg["km"], 1)}',
               f'{s["time"]}: {c.duration(leg["minutes"])}',
               f'{s["speed"]}: {c.num(leg["kmh"])} km/h',
               f'{s["temp"]}: {c.num(leg["temp"])} °C',
               f'{s["energy"]}: {c.num(leg["kwh"], 1)} kWh']
        if leg.get("note"):
            tip.append(f'{s["note"]}: {c.label(leg["note"])}')
        out.append(f'<g class="row"><title>{escape(chr(10).join(tip))}</title>')
        if first:
            out.append(svg_text(0, y - 8, dir_name.upper(), "group-text"))
        out.append(svg_text(0, y + 14, name, "row-text"))
        out.append(f'<path d="{bar_path(0, y + 22, xs(leg["kwh100"]), bar_h)}" class="bar s{di + 1}"/>')
        out.append(svg_text(xs(leg["kwh100"]) + 6, y + 22 + bar_h - 3, c.num(leg["kwh100"], 1), "value-text"))
        out.append(f'<rect x="0" y="{y}" width="{width}" height="{row_h}" class="hit"/></g>')
        y += row_h

    avg = data["summary"]["kwh100"]
    out.append(f'<line x1="{xs(avg):.1f}" x2="{xs(avg):.1f}" y1="{top - 6}" y2="{height - 22}" class="ref-line"/>')
    anchor = "end" if xs(avg) > width * 0.6 else "middle"
    out.append(svg_text(xs(avg), 12, f'{s["avg"]} {c.num(avg, 1)}', "ref-text", anchor))
    out.append("</svg>")
    return "".join(out)


def soc_svg(c, data, direction, di, width):
    s = c.s
    max_km = -(-max(d["summary"]["km"] for d in data["directions"]) // 100) * 100
    step = 250 if width < 480 else 100
    left, right, top, bottom, plot_h = 38, 10, 26, 24, 150
    plot_w = width - left - right
    xs = lambda km: left + km / max_km * plot_w
    ys = lambda soc: top + (100 - soc) / 100 * plot_h
    height = top + plot_h + bottom
    cls = f"s{di + 1}"

    out = [f'<svg viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="{escape(s["soc_label"])} ({escape(c.label(direction["name"]))})">']
    for soc in (0, 25, 50, 75, 100):
        line_cls = "axis-line" if soc == 0 else "grid-line"
        out.append(f'<line x1="{left}" x2="{width - right}" y1="{ys(soc):.1f}" y2="{ys(soc):.1f}" class="{line_cls}"/>')
        out.append(svg_text(left - 6, ys(soc) + 4, f"{soc}%", "axis-text", "end"))
    km = 0
    while km <= max_km and xs(km) <= width - right - 36:  # leave room for the unit
        out.append(svg_text(xs(km), height - 6, c.num(km), "axis-text", "start" if km == 0 else "middle"))
        km += step
    out.append(svg_text(width - right, height - 6, s["km"], "axis-text", "end"))

    pts = direction["soc"]
    line = "".join(f'{"L" if i else "M"}{xs(k):.1f},{ys(v):.1f}' for i, (k, v) in enumerate(pts))
    area = f"{line}L{xs(pts[-1][0]):.1f},{ys(0):.1f}L{xs(0):.1f},{ys(0):.1f}z"
    out.append(f'<path d="{area}" class="area {cls}"/>')
    out.append(f'<path d="{line}" class="line {cls}"/>')

    last_right = float("-inf")
    for ch in direction["charges"]:
        x, y = xs(ch["km"]), ys(ch["soc_end"])
        tip = [ch["name"],
               f'{s["km"]}: {c.num(ch["km"])}',
               f'{s["soc"]}: {ch["soc_start"]}% → {ch["soc_end"]}%',
               f'{s["charged"]}: {c.num(ch["kwh"], 1)} kWh · {ch["minutes"]} min',
               f'{s["cost"]}: {c.num(ch["cost"], 2)} €']
        out.append(f'<g class="mark"><title>{escape(chr(10).join(tip))}</title>'
                   f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" class="dot {cls}"/>'
                   f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" class="hit"/></g>')
        # Direct label above the plot, dropped if it would collide with the previous one
        w = c.text_width(ch["name"], 11)
        x0 = min(max(x - w / 2, 0), width - w)
        if x0 >= last_right + 8:
            out.append(svg_text(x0, top - 10, ch["name"], "mark-text"))
            last_right = x0 + w
    out.append("</svg>")
    return "".join(out)


def legend(c, data):
    items = "".join(f'<li><span class="swatch s{i + 1}"></span>{escape(c.label(d["name"]))}</li>'
                    for i, d in enumerate(data["directions"]))
    return f'<ul class="chart-legend">{items}</ul>'


def render(kind, data, lang):
    c = Chart(lang)
    variants = []
    for width, cls in ((WIDE, "chart-wide"), (NARROW, "chart-narrow")):
        if kind == "consumption":
            body = consumption_svg(c, data, width)
        else:
            body = "".join(
                f'<div class="chart-panel"><p class="chart-panel-title">'
                f'{escape(c.label(d["name"]))} · {escape(c.label(d["legs"][0]["from"]))} → '
                f'{escape(c.label(d["legs"][-1]["to"]))}</p>{soc_svg(c, data, d, i, width)}</div>'
                for i, d in enumerate(data["directions"]))
        variants.append(f'<div class="{cls}">{body}</div>')
    head = legend(c, data) if kind == "consumption" else ""
    return f'<figure class="trip-chart">{head}{"".join(variants)}</figure>'


def replace_placeholders(instance):
    content = getattr(instance, "_content", None)
    if not content or "trip-chart" not in content:
        return
    base = os.path.join(os.path.dirname(instance.settings["PATH"]),
                        instance.settings.get("TRIP_DATA_PATH", "data/trips"))
    cache = {}

    def substitute(match):
        trip, kind = match["trip"], match["kind"]
        if kind not in ("consumption", "soc"):
            raise ValueError(f"Unknown trip chart '{kind}' in {instance.source_path}")
        if trip not in cache:
            with open(os.path.join(base, f"{trip}.json"), encoding="utf-8") as f:
                cache[trip] = json.load(f)
        return render(kind, cache[trip], instance.lang)

    instance._content = PLACEHOLDER.sub(substitute, content)


def register():
    signals.content_object_init.connect(replace_placeholders)
