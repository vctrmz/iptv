"""Genera iptv-es-mx.m3u a partir de las playlists de España y México de iptv-org.

Uso: python3 scripts/build.py iptv-es-mx.m3u
"""
import re, sys, urllib.request
CAT = {"News":"Noticias","Sports":"Deportes","Movies":"Cine","Series":"Series","Entertainment":"Entretenimiento",
"Music":"Música","Kids":"Infantil","Animation":"Infantil","Documentary":"Documentales","Religious":"Religioso",
"General":"General","Public":"General","Culture":"Cultura","Education":"Cultura","Lifestyle":"Estilo de vida",
"Cooking":"Estilo de vida","Travel":"Estilo de vida","Weather":"Tiempo","Business":"Noticias","Legislative":"Noticias",
"Comedy":"Entretenimiento","Classic":"Cine","Shop":"Compras","Outdoor":"Deportes","Auto":"Estilo de vida",
"Family":"Infantil","Science":"Documentales","Undefined":"Otros"}
ORDER = ["General","Noticias","Deportes","Cine","Series","Entretenimiento","Infantil","Documentales","Cultura",
"Música","Estilo de vida","Tiempo","Religioso","Compras","Otros"]
def fetch(code):
    url = f"https://iptv-org.github.io/iptv/countries/{code}.m3u"
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8").splitlines()

def parse(lines):
    out, cur = [], None
    for line in lines:
        line = line.rstrip("\n")
        if line.startswith("#EXTINF"): cur = {"inf": line, "opts": []}
        elif line.startswith("#EXTVLCOPT") or line.startswith("#KODIPROP"):
            if cur: cur["opts"].append(line)
        elif line and not line.startswith("#") and cur:
            cur["url"] = line; out.append(cur); cur = None
    return out
seen, items = set(), []
for code, label in [("es","España"),("mx","México")]:
    for e in parse(fetch(code)):
        if e["url"] in seen: continue
        seen.add(e["url"])
        m = re.search(r'group-title="([^"]*)"', e["inf"])
        cats = [CAT.get(c.strip(), "Otros") for c in (m.group(1) if m else "Undefined").split(";")]
        cat = next((c for c in cats if c != "General"), cats[0])
        name = e["inf"].rsplit(",", 1)[1].strip()
        group = f"{label} · {cat}"
        inf = re.sub(r'group-title="[^"]*"', f'group-title="{group}"', e["inf"]) if m else e["inf"].replace(",", f' group-title="{group}",', 1)
        inf = inf.rsplit(",", 1)[0] + "," + f"{code.upper()} · {name}"
        items.append((label, ORDER.index(cat), name.lower(), inf, e["opts"], e["url"]))
items.sort(key=lambda x: (x[0] != "España", x[1], x[2]))
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for *_, inf, opts, url in items:
        f.write(inf + "\n"); [f.write(o + "\n") for o in opts]; f.write(url + "\n")
from collections import Counter
print(len(items), dict(Counter(i[0] for i in items)))
