"""Genera assets/weekly.svg con las contribuciones de los últimos 7 días.

Lee la variable de entorno DAYS: lista JSON de {"date": "YYYY-MM-DD", "contributionCount": n}.
"""
import json
import os
from datetime import datetime

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
DAY = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

data = json.loads(os.environ["DAYS"])
counts = [d["contributionCount"] for d in data]
total = sum(counts)
top = max(counts) if counts and max(counts) > 0 else 1

W, H = 1000, 300
base_y, max_h = 240, 140
n = len(data)
bar_w, gap = 90, (W - 80 - n * 90) / max(n - 1, 1)

bars = ""
for i, d in enumerate(data):
    c = d["contributionCount"]
    dt = datetime.strptime(d["date"], "%Y-%m-%d")
    h = max(c / top * max_h, 6)
    x = 40 + i * (bar_w + gap)
    b = 0.3 + i * 0.12
    fill = "url(#hot)" if c == top and c > 0 else "url(#bar)"
    bars += f'''
  <rect x="{x:.1f}" y="{base_y - max_h}" width="{bar_w}" height="{max_h}" rx="12" fill="#ffffff" fill-opacity="0.03"/>
  <rect x="{x:.1f}" y="{base_y}" width="{bar_w}" height="0" rx="12" fill="{fill}">
    <animate attributeName="height" from="0" to="{h:.1f}" dur="1s" begin="{b:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.22 1 0.36 1"/>
    <animate attributeName="y" from="{base_y}" to="{base_y - h:.1f}" dur="1s" begin="{b:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.22 1 0.36 1"/>
  </rect>
  <text x="{x + bar_w / 2:.1f}" y="{base_y - h - 10:.1f}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="#e6edf3" opacity="0">{c}<animate attributeName="opacity" from="0" to="1" dur="0.4s" begin="{b + 0.8:.2f}s" fill="freeze"/></text>
  <text x="{x + bar_w / 2:.1f}" y="{base_y + 24}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="#c9d1d9">{DAY[dt.weekday()]}</text>
  <text x="{x + bar_w / 2:.1f}" y="{base_y + 42}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#6e7681">{dt.day:02d}/{dt.month:02d}</text>'''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bar" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
  <linearGradient id="hot" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#a78bfa"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
  <linearGradient id="tt" x1="0" x2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
</defs>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="#0d1117" stroke="#30363d"/>
<text x="40" y="46" font-family="{SANS}" font-size="18" font-weight="700" fill="#e6edf3">Últimos 7 días</text>
<text x="40" y="66" font-family="{MONO}" font-size="12" fill="#8b949e">// contribuciones diarias</text>
<text x="{W - 40}" y="50" text-anchor="end" font-family="{SANS}" font-size="30" font-weight="800" fill="url(#tt)">{total}</text>
<text x="{W - 40}" y="68" text-anchor="end" font-family="{MONO}" font-size="12" fill="#8b949e">en total</text>
{bars}
</svg>
'''

os.makedirs("assets", exist_ok=True)
with open("assets/weekly.svg", "w") as f:
    f.write(svg)
