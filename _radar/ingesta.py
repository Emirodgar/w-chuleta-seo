"""Lee los feeds de _data/fuentes.yml y acumula novedades en _radar/candidatas.json.

Solo guarda titular, enlace, fecha y guía relacionada: el texto de terceros no se almacena.
Uso:  python _radar/ingesta.py [días]     (30 por defecto)
"""
import calendar
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import feedparser
import requests
import yaml

from correo import leer_correo

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "candidatas.json"


def limpiar_url(url):
    """Quita parámetros de campaña para que la misma noticia no entre dos veces."""
    p = urlsplit(url)
    q = [(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith("utm_")]
    return urlunsplit((p.scheme, p.netloc.lower(), p.path, urlencode(q), p.fragment))


def relacionar(titulo, guias):
    return [g for g, patrones in guias.items() if any(re.search(x, titulo, re.I) for x in patrones)]


def clave(n):
    # Los cambios de documentación de Google comparten URL: hace falta también el titular.
    return n["url"] + "|" + n["titulo"]


def leer(fuente, guias, desde):
    try:
        r = requests.get(fuente["feed"], timeout=20, headers={"User-Agent": "Mozilla/5.0 (compatible; feed-reader/1.0)"})
        r.raise_for_status()
        feed = feedparser.parse(r.content)
        if not feed.version:  # una página HTML o un error; un feed válido puede estar vacío
            raise ValueError("la respuesta no es un feed")
        entradas = feed.entries
    except Exception as e:
        return [], f"{fuente['nombre']}: {e}"
    novedades = []
    for e in entradas:
        fecha = e.get("published_parsed") or e.get("updated_parsed")
        if not fecha or calendar.timegm(fecha) < desde or not e.get("link"):
            continue
        titulo = re.sub(r"\s+", " ", e.get("title", "")).strip()
        if fuente.get("excluir") and re.search(fuente["excluir"], titulo, re.I):
            continue
        # En las fuentes oficiales el resumen describe el cambio; en el resto suele añadir ruido.
        texto = titulo + " " + e.get("summary", "") if fuente["tipo"] == "oficial" else titulo
        afectadas = relacionar(texto, guias)
        if fuente.get("filtrar") and not afectadas:
            continue
        novedades.append({
            "fecha": time.strftime("%Y-%m-%d", fecha), "fuente": fuente["nombre"], "tipo": fuente["tipo"],
            "titulo": titulo, "url": limpiar_url(e.link), "guias": afectadas,
            "_resumen": e.get("summary", "")[:3000],  # solo en memoria: no se guarda
        })
    return novedades, None


def leer_todas(dias):
    """Devuelve (novedades, fallos, número de feeds), con las newsletters del buzón si está configurado."""
    fuentes = yaml.safe_load((AQUI.parent / "_data" / "fuentes.yml").read_text(encoding="utf-8"))
    guias = yaml.safe_load((AQUI / "guias.yml").read_text(encoding="utf-8"))
    activas = [f for f in fuentes if f["via"] == "rss"]
    desde = time.time() - dias * 86400
    with ThreadPoolExecutor(8) as pool:
        resultados = list(pool.map(lambda f: leer(f, guias, desde), activas))
    correo, fallos = leer_correo(fuentes, dias)
    return [n for ns, _ in resultados for n in ns] + correo, [err for _, err in resultados if err] + fallos, len(activas)


def main():
    dias = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    novedades, fallos, total = leer_todas(dias)
    previas = json.loads(SALIDA.read_text(encoding="utf-8")) if SALIDA.exists() else []
    todas = {clave(n): n for n in previas}

    nuevas = 0
    for n in novedades:
        n.pop("_resumen")
        n.pop("_correo", None)
        nuevas += clave(n) not in todas
        todas[clave(n)] = n
    lista = sorted(todas.values(), key=lambda n: (n["fecha"], n["titulo"]), reverse=True)
    SALIDA.write_text(json.dumps(lista, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"{total - len(fallos)}/{total} feeds leídos, {nuevas} novedades nuevas, {len(lista)} en total")
    print(f"{sum(bool(n['guias']) for n in lista)} relacionadas con alguna guía, {sum(not n['guias'] for n in lista)} sin guía")
    for err in fallos:
        print("FALLO", err)
    return 1 if len(fallos) == total else 0


if __name__ == "__main__":
    sys.exit(main())
