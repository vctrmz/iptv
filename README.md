# iptv

Playlist de TV en abierto de **España y México** para VLC en Fire TV, generada a partir de [iptv-org/iptv](https://github.com/iptv-org/iptv).

## URL de la playlist

```
https://raw.githubusercontent.com/vctrmz/iptv/main/iptv-es-mx.m3u
```

Solo funciona si el repo es **público**: VLC no puede autenticarse contra un repo privado.

En el Fire TV Cube: VLC → **Browse** → **Stream** → pegar la URL.

## Qué contiene

- Canales de `countries/es.m3u` y `countries/mx.m3u`, sin streams duplicados.
- Ordenados por país (España, luego México) y por categoría: General, Noticias, Deportes, Cine, Series, Entretenimiento, Infantil…
- Nombres con prefijo `ES ·` / `MX ·` y `group-title` del tipo `España · Noticias`, para las apps que agrupan (TiviMate, IPTV Smarters).
- Se conservan las cabeceras `#EXTVLCOPT` (referrer, user-agent) que algunos canales necesitan.
- Se mantienen las marcas `[Geo-blocked]` y `[Not 24/7]` del original.

Los streams son públicos y de terceros: algunos caen o cambian sin aviso.

## Actualización

El workflow `.github/workflows/update.yml` regenera la playlist cada día y hace commit solo si cambia. También se puede lanzar a mano desde **Actions → Actualizar playlist → Run workflow**.

En local:

```bash
python3 scripts/build.py iptv-es-mx.m3u
```
