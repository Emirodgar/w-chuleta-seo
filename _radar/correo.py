"""Lee por IMAP las newsletters de _data/fuentes.yml que no tienen feed (via: correo con remitente).

El repositorio y sus registros son públicos. Por eso:
- el buzón se abre en solo lectura y solo se aceptan remitentes de la lista con la firma verificada;
- no se imprimen asuntos ni textos, y el cuerpo solo vive en memoria;
- nunca se publican ni se visitan los enlaces del mensaje tal cual: pueden identificar al suscriptor.

Uso:  python _radar/correo.py     lista los remitentes de los últimos 7 días, para añadir fuentes nuevas
"""
import email
import email.policy
import imaplib
import os
import re
import sys
import time
from email.utils import parseaddr, parsedate_to_datetime
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

SERVIDOR = os.environ.get("RADAR_IMAP", "imap.gmail.com")
MAX_MENSAJES = 200
# Altas, bienvenidas y avisos de cuenta: no son novedades y pueden llevar códigos o enlaces de acceso.
TRAMITE = re.compile(r"confirm|verif|welcome|bienvenid|activa|suscripci|subscri|c[oó]digo|\bcode\b|sign.?in|log.?in|password|contrase|on the list|thanks for|gracias por", re.I)


def conectar():
    m = imaplib.IMAP4_SSL(SERVIDOR, timeout=30)
    m.login(os.environ["RADAR_EMAIL"].strip(), os.environ["RADAR_EMAIL_PASSWORD"].replace(" ", "").strip())
    return m


def mensajes(m, dias, carpeta="INBOX"):
    estado, _ = m.select(f'"{carpeta}"', readonly=True)
    if estado != "OK":
        return
    desde = time.gmtime(time.time() - dias * 86400)
    # IMAP exige el mes en inglés; strftime depende del idioma del sistema.
    mes = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[desde.tm_mon - 1]
    fecha = f"{desde.tm_mday:02d}-{mes}-{desde.tm_year}"
    _, datos = m.search(None, "SINCE", fecha)
    for i in datos[0].split()[-MAX_MENSAJES:]:
        _, partes = m.fetch(i, "(BODY.PEEK[])")
        yield email.message_from_bytes(partes[0][1], policy=email.policy.default)


def remitente(msj):
    # Substack añade +sección a la dirección de algunas ediciones.
    return re.sub(r"\+[^@]*@", "@", parseaddr(str(msj.get("From", "")))[1].lower())


def autentico(msj):
    """Gmail añade arriba su propia comprobación; las cabeceras de más abajo puede escribirlas el remitente."""
    r = str((msj.get_all("Authentication-Results") or [""])[0])
    if not r.strip().startswith("mx.google.com"):
        return False
    dominio = remitente(msj).rpartition("@")[2]
    firmas = re.findall(r"dkim=pass\s+header\.[id]=@?([\w.-]+)", r)
    return bool(re.search(r"\bdmarc=pass\b", r)) or any(dominio == f or dominio.endswith("." + f) for f in firmas)


def cuerpo(msj):
    parte = msj.get_body(("html", "plain"))
    if not parte:
        return "", ""
    crudo = parte.get_content()
    texto = BeautifulSoup(crudo, "html.parser").get_text(" ", strip=True) if parte.get_content_subtype() == "html" else crudo
    plano = msj.get_body(("plain",))
    return texto, crudo + (plano.get_content() if plano and plano is not parte else "")


def enlace_publico(crudo, web):
    """Dirección de la edición en la web de la fuente, sin parámetros. Si no es reconocible, la portada."""
    casa = re.sub(r"^www\.", "", urlsplit(web).netloc.lower())
    for host, ruta in re.findall(r"https?://([\w.-]+)(/p/[a-z0-9-]+)(?=[?\"'\s<>#)]|$)", crudo):
        if re.sub(r"^www\.", "", host.lower()) == casa:
            return f"https://{host.lower()}{ruta}"
    return web


def limpiar(t):
    """Quita direcciones de correo y enlaces: no hacen falta para analizar y pueden ser personales."""
    return re.sub(r"\s+", " ", re.sub(r"https?://\S+|[\w.+-]+@[\w-]+\.[\w.-]+", "", t)).strip()


def leer_correo(fuentes, dias):
    """Devuelve (novedades, fallos) con el mismo formato que los feeds."""
    lista = {f["remitente"].lower(): f for f in fuentes if f.get("remitente")}
    if not lista or not os.environ.get("RADAR_EMAIL_PASSWORD"):
        return [], []
    novedades, sin_firma = [], set()
    try:
        m = conectar()
        try:
            for msj in mensajes(m, dias):
                f = lista.get(remitente(msj))
                titulo = limpiar(str(msj.get("Subject", "")))
                if not f or not titulo or TRAMITE.search(titulo):
                    continue
                fecha = parsedate_to_datetime(str(msj["Date"])).strftime("%Y-%m-%d")
                if fecha < str(f.get("desde", "")):
                    continue
                if not autentico(msj):
                    sin_firma.add(f["nombre"])
                    continue
                texto, crudo = cuerpo(msj)
                novedades.append({
                    "fecha": fecha, "fuente": f["nombre"], "tipo": f["tipo"],
                    "titulo": titulo, "url": enlace_publico(crudo, f["web"]), "guias": [],
                    "_resumen": limpiar(texto)[:15000], "_correo": True})
        finally:
            m.logout()
    except Exception as e:
        # El detalle del error podría incluir datos del buzón: solo el tipo.
        return novedades, [f"Buzón de newsletters: {type(e).__name__}"]
    return novedades, [f"{n}: mensaje sin firma válida, ignorado" for n in sorted(sin_firma)]


def main():
    m = conectar()
    print("Acceso correcto")
    nombres = {"\\All": "Todos (incluye archivados)", "\\Junk": "Spam", "\\Trash": "Papelera"}
    for linea in m.list()[1]:
        linea = linea.decode(errors="replace")
        nombre = next((n for marca, n in nombres.items() if marca in linea), None)
        carpeta = re.search(r'"([^"]+)"$', linea)
        if not nombre or not carpeta:
            continue
        vistos = {}
        for msj in mensajes(m, 7, carpeta[1]):
            k = (remitente(msj), "firma válida" if autentico(msj) else "SIN FIRMA")
            vistos[k] = vistos.get(k, 0) + 1
        print("Carpeta", nombre, sum(vistos.values()))
        for (r, firma), n in sorted(vistos.items()):
            if not r.endswith("google.com"):
                print(f"  {n}  {r}  {firma}")
    m.logout()


if __name__ == "__main__":
    sys.exit(main())
