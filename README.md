# iptv

Playlist de TV en abierto de **España y México** para VLC en Fire TV, generada a partir de [iptv-org/iptv](https://github.com/iptv-org/iptv).

## URLs para VLC

El repo es público, así que las playlists se abren directamente:

- Deportes y cine: `https://raw.githubusercontent.com/vctrmz/iptv/main/deportes-cine.m3u`
- España + México: `https://raw.githubusercontent.com/vctrmz/iptv/main/iptv-es-mx.m3u`

Si el repo vuelve a ser privado, estas URLs dejan de funcionar: VLC no puede autenticarse.

En el Fire TV Cube: VLC → **Browse** → **Stream** → pegar la URL.

## Qué contiene

- Canales de `countries/es.m3u` y `countries/mx.m3u`, sin streams duplicados.
- Ordenados por país (España, luego México) y por categoría: General, Noticias, Deportes, Cine, Series, Entretenimiento, Infantil…
- Nombres con prefijo `ES ·` / `MX ·` y `group-title` del tipo `España · Noticias`, para las apps que agrupan (TiviMate, IPTV Smarters).
- Se conservan las cabeceras `#EXTVLCOPT` (referrer, user-agent) que algunos canales necesitan.
- Se mantienen las marcas `[Geo-blocked]` y `[Not 24/7]` del original.

Los streams son públicos y de terceros: algunos caen o cambian sin aviso.

## Playlist de deportes y cine

`deportes-cine.m3u`: canales de **deportes y cine en español** (España, México y el resto de `languages/spa` de iptv-org), agrupados por tipo y región: `Deportes · España`, `Deportes · México`, `Deportes · Latinoamérica`, `Deportes · Internacional`, y lo mismo para `Cine`. Incluye también los canales de deportes y cine en coreano de `languages/kor` (`Deportes · Corea`, `Cine · Corea`).

Se descartan los canales `[Geo-blocked]` de fuera de España, que no se ven desde aquí. iptv-org ya no publica canales para adultos, así que esta lista no los incluye.

## Actualización

El workflow `.github/workflows/update.yml` regenera las dos playlists cada día y hace commit solo si cambia. También se puede lanzar a mano desde **Actions → Actualizar playlist → Run workflow**.

### Sincronización con el Gist

Si el repo es privado, VLC no puede leer la URL raw. Por eso la playlist vive también en un Gist secreto, cuya URL sí se puede abrir sin token:

```
https://gist.githubusercontent.com/vctrmz/ef4b0147d712e579d4ab605c875124f0/raw/iptv-es-mx.m3u
```

El id del Gist está en el workflow. Para cambiarlo sin tocar el código, crea la variable `GIST_ID` en **Settings → Secrets and variables → Actions → Variables**.

**La sincronización automática está desactivada**: el Gist se actualiza a mano. Para activarla, crea la variable `GIST_SYNC` = `true` (pestaña *Variables*) y el secret **`GIST_TOKEN`** (mismo sitio, pestaña *Secrets*): un token *classic* con solo el scope `gist`. Con la sincronización activa y sin token, el paso deja un aviso; si el token no vale o caduca, el paso falla.

En local:

```bash
python3 scripts/build.py iptv-es-mx.m3u
python3 scripts/build_deportes_cine.py deportes-cine.m3u
```
