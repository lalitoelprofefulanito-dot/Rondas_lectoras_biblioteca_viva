#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenera los datos de «Rondas Lectoras · Biblioteca Viva» desde el Registro del Acervo.

Uso (dentro de la carpeta de la app):

    python generar_datos.py Registro_Acervo_BibliotecaViva_AAAA-MM-DD.xlsx

Qué hace:
  1. Lee la hoja «Registro» (título, autor, subserie, procedencia, cantidad, ubicación,
     categoría, nivel de exigencia, situación).
  2. Lee la hoja «Acomodo por anaquel» (N.º de acomodo y «Dónde está hoy»).
  3. Lee la hoja «Rutas lectoras 2026-27» (grupos, alumnos, alumnos sin préstamo,
     libros ya leídos en las rondas anteriores y gustos del Semáforo Lector).
  4. Extrae las portadas incrustadas (columna I) a portadas/BV-####.jpg.
  5. Escribe datos.js y renueva la versión de caché de sw.js.

Requiere: Python 3.9+, openpyxl y Pillow  (pip install openpyxl pillow)
"""
import io, json, posixpath, re, sys, warnings, zipfile, hashlib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET
import openpyxl
from PIL import Image

AQUI = Path(__file__).resolve().parent
LADO, CALIDAD = 420, 72
# Ubicación especial por subserie. Vacío: «Al sol solito» va en su anaquel original del Registro,
# igual que en Tandas de acomodo (decisión de Eduardo, 01/12/2026).
UBICACION_POR_SUBSERIE = {}
DOCENTES = {"1.° A": "Rocío Maya Morones", "2.° A": "Paola Ittzel Ayala López", "3.° A": "Julieta Romero López",
            "4.° A": "Pedro Rumbo Layna", "5.° A": "Ruth Adriana Díaz Badillo", "6.° A": "Martha Alicia Sánchez Garduño"}
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NSR = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
NSP = "{http://schemas.openxmlformats.org/package/2006/relationships}"
NSRV = "{http://schemas.microsoft.com/office/spreadsheetml/2017/richdata}"
NSRVR = "{http://schemas.microsoft.com/office/spreadsheetml/2022/richvaluerel}"
ID = re.compile(r"BV-\d{4}")
UB = re.compile(r"Anaquel\s*(\d+)\s*/\s*Entrepaño\s*(\d+)")
T = lambda v: "" if v is None else re.sub(r"\s+", " ", str(v)).strip()

TEMAS = {  # gusto del Semáforo Lector -> palabras que lo delatan en el libro
    "animales": ["animal", "naturaleza", "bosque", "selva", "mar ", "pajaro", "perro", "gato", "insecto", "planta", "oso", "lobo", "dinosaur"],
    "aventura": ["aventura", "viaje", "explorad", "pirata", "tesoro", "heroe", "fantas"],
    "miedo": ["miedo", "misterio", "monstruo", "fantasma", "terror", "bruja", "vampir", "espant", "detective"],
    "humor": ["humor", "chiste", "adivinanza", "divertid", "risa", "disparate", "absurdo"],
    "ciencia": ["ciencia", "experiment", "invento", "funciona", "tecnolog", "fisic", "quimic", "espacio", "planeta", "cuerpo"],
    "juegos": ["juego", "jugar", "deporte", "futbol"],
    "historia": ["historia", "leyenda", "mito", "cultura", "pueblo", "antigu", "indigena", "tradicion"],
    "arte": ["musica", "arte", "pintur", "dibuj", "cancion", "danza", "teatro", "poesia", "poema"],
    "emociones": ["amig", "familia", "emocion", "sentimiento", "abuel", "herman"],
    "mates": ["matematic", "numero", "geometr", "contar"],
}
def sin_acentos(s):
    import unicodedata
    return unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
def tema_de(t):
    t = sin_acentos(t)
    for k, kw in [("animales", "animal"), ("aventura", "aventura"), ("aventura", "fantas"), ("miedo", "miedo"), ("miedo", "misterio"),
                  ("humor", "humor"), ("humor", "chiste"), ("ciencia", "ciencia"), ("juegos", "juego"), ("historia", "historia"),
                  ("arte", "arte"), ("arte", "music"), ("emociones", "emocion"), ("emociones", "amist"), ("mates", "matem")]:
        if kw in t: return k


def portadas(archivo):
    """{fila: bytes de la imagen en celda (columna I de la hoja Registro)}. Misma cadena que Tandas de acomodo."""
    z = zipfile.ZipFile(archivo); nombres = set(z.namelist())
    if not all(n in nombres for n in ["xl/metadata.xml", "xl/richData/rdrichvalue.xml", "xl/richData/richValueRel.xml",
                                      "xl/richData/_rels/richValueRel.xml.rels"]): return {}
    meta = ET.fromstring(z.read("xl/metadata.xml"))
    valores = [bk.find(NS + "rc").get("v") for bk in meta.find(NS + "valueMetadata").findall(NS + "bk")]
    futuros = []
    for bloque in meta.findall(NS + "futureMetadata"):
        if bloque.get("name") == "XLRICHVALUE":
            futuros = [bk.find(".//" + NSRV + "rvb").get("i") for bk in bloque.findall(NS + "bk")]
    ricos = [rv.find(NSRV + "v").text for rv in ET.fromstring(z.read("xl/richData/rdrichvalue.xml")).findall(NSRV + "rv")]
    rels = [r.get(NSR + "id") for r in ET.fromstring(z.read("xl/richData/richValueRel.xml")).findall(NSRVR + "rel")]
    dest = {r.get("Id"): posixpath.normpath(posixpath.join("xl/richData", r.get("Target")))
            for r in ET.fromstring(z.read("xl/richData/_rels/richValueRel.xml.rels")).findall(NSP + "Relationship")}
    out = {}
    for c in re.finditer(r'<c r="I(\d+)"([^>]*)>', z.read("xl/worksheets/sheet1.xml").decode("utf-8")):
        vm = re.search(r'\bvm="(\d+)"', c.group(2))
        if not vm: continue
        try: ruta = dest[rels[int(ricos[int(futuros[int(valores[int(vm.group(1)) - 1])])])]]
        except (IndexError, KeyError, ValueError, TypeError): continue
        if ruta in nombres: out[int(c.group(1))] = z.read(ruta)
    return out

def main(xlsx):
    warnings.simplefilter("ignore")
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    orden, donde = {}, {}
    for r in wb["Acomodo por anaquel"].iter_rows(min_row=4, values_only=True):
        if r[3] and ID.fullmatch(T(r[3])):
            try: orden[T(r[3])] = int(float(r[1]))
            except Exception: pass
            donde[T(r[3])] = T(r[11])
    libros, filas = {}, {}
    for i, r in enumerate(wb["Registro"].iter_rows(min_row=2, values_only=True), start=2):
        bid = T(r[2])
        if not ID.fullmatch(bid) or not T(r[3]) or T(r[28]).lower() == "baja": continue
        m = UB.search(T(r[0])); an, en = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
        sub = T(r[9]) or ""
        if sub in UBICACION_POR_SUBSERIE: an, en = UBICACION_POR_SUBSERIE[sub]
        try: q = int(r[5] or 1)
        except Exception: q = 1
        texto = sin_acentos(" ".join(T(x) for x in (r[3], r[15], r[16], r[17], r[18])))
        g = [k for k, kw in TEMAS.items() if any(w in texto for w in kw)]
        libros[bid] = [T(r[3]), T(r[11]), sub, 1 if T(r[10]).startswith("Libros del Rincón") else 0, an, en,
                       orden.get(bid, 9999), q, T(r[36]) or "", T(r[15]), donde.get(bid, ""), g]
        filas[i] = bid
    # Rutas lectoras: grupos, alumnos, leídos, gustos
    grupos = {}
    rows = [r for r in wb["Rutas lectoras 2026-27"].iter_rows(min_row=5, values_only=True) if r[2] and T(r[2]).startswith("Ronda")]
    ultima = max(int(T(r[2]).split()[-1]) for r in rows)
    for r in rows:
        g = T(r[0]); d = grupos.setdefault(g, {"docente": DOCENTES.get(g, ""), "alumnos": {}, "leidos": set(), "gustos": Counter()})
        al = T(r[1]); sit = T(r[10])
        if T(r[2]) == f"Ronda {ultima}" or al not in d["alumnos"]:
            d["alumnos"][al] = 0 if ("Sin préstamo" in sit and "REANUDADO" not in sit.upper()) else 1
        if T(r[14]) == "Sí" and ID.fullmatch(T(r[4])): d["leidos"].add(T(r[4]))
        for t in re.split(r";\s*", T(r[13])):
            k = tema_de(t)
            if k: d["gustos"][k] += 1
    for g, d in grupos.items():
        d["alumnos"] = [[a, p] for a, p in sorted(d["alumnos"].items())]
        d["leidos"] = sorted(d["leidos"]); d["gustos"] = dict(d["gustos"])
    # Portadas
    carpeta = AQUI / "portadas"; carpeta.mkdir(exist_ok=True); n = 0
    for fila, datos in portadas(xlsx).items():
        bid = filas.get(fila)
        if not bid: continue
        try:
            im = Image.open(io.BytesIO(datos)).convert("RGB"); im.thumbnail((LADO, LADO))
            buf = io.BytesIO(); im.save(buf, "JPEG", quality=CALIDAD, optimize=True)
            destino = carpeta / f"{bid}.jpg"
            if not destino.exists() or destino.read_bytes() != buf.getvalue(): destino.write_bytes(buf.getvalue()); n += 1
        except Exception: pass
    datos = {"fecha": date.today().isoformat(), "fuente": Path(xlsx).name, "libros": libros, "grupos": grupos,
             "ubicacionEspecial": {k: list(v) for k, v in UBICACION_POR_SUBSERIE.items()}}
    lotes = AQUI / "lotes_iniciales.json"
    if lotes.exists(): datos["rondaInicial"] = json.loads(lotes.read_text(encoding="utf-8"))
    js = "window.DATOS = " + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (AQUI / "datos.js").write_text(js, encoding="utf-8")
    sw = (AQUI / "sw.js").read_text(encoding="utf-8")
    ver = hashlib.sha1((js + (AQUI / "index.html").read_text(encoding="utf-8")).encode()).hexdigest()[:8]
    (AQUI / "sw.js").write_text(re.sub(r"const CACHE = '[^']*'", f"const CACHE = 'rondas-{ver}'", sw), encoding="utf-8")
    print(f"Listo: {len(libros)} libros, {len(grupos)} grupos, {n} portadas nuevas o cambiadas, caché rondas-{ver}")


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
