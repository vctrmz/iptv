"""Genera deportes-cine.m3u: canales de deportes y cine en español y en coreano, agrupados por tipo y región.

Fuentes (iptv-org): countries/es, countries/mx, languages/spa y languages/kor.
Se descartan los canales [Geo-blocked] de fuera de España, que no se ven desde España.

Uso: python3 scripts/build_deportes_cine.py deportes-cine.m3u
"""
import re, sys, urllib.request
from collections import Counter

SOURCES = ["countries/es", "countries/mx", "languages/spa", "languages/kor"]
TYPES = {"Sports": "Deportes", "Movies": "Cine", "Classic": "Cine"}
LATAM = set("ar bo cl co cr cu do ec gt hn ni pa pe pr py sv uy ve".split())
TYPE_ORDER = ["Deportes", "Cine"]
REGION_ORDER = ["España", "México", "Latinoamérica", "Corea", "Internacional"]

def fetch(path):
    url = f"https://iptv-org.github.io/iptv/{path}.m3u"
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8").splitlines()

def parse(lines):
    out, cur = [], None
    for line in lines:
        if line.startswith("#EXTINF"):
            cur = {"inf": line, "opts": []}
        elif line.startswith("#EXTVLCOPT") or line.startswith("#KODIPROP"):
            if cur: cur["opts"].append(line)
        elif line and not line.startswith("#") and cur:
            cur["url"] = line; out.append(cur); cur = None
    return out

def region(inf, src):
    if src == "languages/kor": return "Corea"
    m = re.search(r'tvg-id="[^"]*\.([a-z]{2})(?:@[^"]*)?"', inf)
    cc = m.group(1) if m else ""
    if cc == "es": return "España"
    if cc == "mx": return "México"
    if cc in LATAM: return "Latinoamérica"
    return "Internacional"

seen, items = set(), []
for src in SOURCES:
    for e in parse(fetch(src)):
        if e["url"] in seen: continue
        m = re.search(r'group-title="([^"]*)"', e["inf"])
        cats = [c.strip() for c in (m.group(1) if m else "").split(";")]
        kind = next((TYPES[c] for c in cats if c in TYPES), None)
        if not kind: continue
        reg = region(e["inf"], src)
        if "[Geo-blocked]" in e["inf"] and reg != "España": continue
        seen.add(e["url"])
        name = e["inf"].rsplit(",", 1)[1].strip()
        group = f"{kind} · {reg}"
        head = e["inf"].rsplit(",", 1)[0]
        head = re.sub(r'group-title="[^"]*"', f'group-title="{group}"', head) if m else head + f' group-title="{group}"'
        items.append((TYPE_ORDER.index(kind), REGION_ORDER.index(reg), name.lower(), head + "," + name, e["opts"], e["url"]))

items.sort(key=lambda x: x[:3])
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for *_, inf, opts, url in items:
        f.write(inf + "\n")
        for o in opts: f.write(o + "\n")
        f.write(url + "\n")
print(len(items), dict(Counter(f"{TYPE_ORDER[i[0]]} · {REGION_ORDER[i[1]]}" for i in items)))
