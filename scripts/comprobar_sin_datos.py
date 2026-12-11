#!/usr/bin/env python3
"""Falla si el repositorio contiene algo que parezca un dato financiero.

Comprueba:
- ficheros de hoja de cálculo o exportaciones bancarias;
- CSV de la plantilla con filas además de la cabecera (salvo plantilla/categorias.csv,
  que solo puede tener nombre y tipo);
- importes con céntimos, IBAN y enlaces a hojas de Google en cualquier fichero de texto.
"""
import csv
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
EXT_PROHIBIDAS = {".xlsx", ".xls", ".xlsm", ".ods", ".numbers", ".ofx", ".qif"}
IGNORAR = {".git"}
# Gráficos y estilos: sus coordenadas parecen importes y no pueden llevar datos.
EXT_SIN_TEXTO = {".svg", ".css"}
PERMITIDOS_TEXTO = {"plantilla/formulas.md", "docs/uso.md", "scripts/comprobar_sin_datos.py"}

PATRONES = {
    "importe": re.compile(r"(?<![\w.,])-?\d{1,3}(?:\.\d{3})*,\d{2}\s?€|(?<![\w.,])-?\d+(?:\.\d{3})*,\d{2}(?![\d%])"),
    "IBAN": re.compile(r"\b[A-Z]{2}\d{2}(?:\s?\d{4}){4,7}\b"),
    "hoja de Google": re.compile(r"docs\.google\.com/spreadsheets/d/[A-Za-z0-9_-]{20,}"),
}


def ficheros():
    for p in RAIZ.rglob("*"):
        if p.is_file() and not any(parte in IGNORAR for parte in p.relative_to(RAIZ).parts):
            yield p


def main() -> int:
    errores = []
    for p in ficheros():
        rel = p.relative_to(RAIZ).as_posix()
        if p.suffix.lower() in EXT_PROHIBIDAS:
            errores.append(f"{rel}: tipo de fichero no permitido ({p.suffix})")
            continue
        if p.suffix.lower() == ".csv":
            with p.open(encoding="utf-8", newline="") as f:
                filas = [fila for fila in csv.reader(f) if any(c.strip() for c in fila)]
            if rel == "plantilla/categorias.csv":
                if filas and len(filas[0]) > 2:
                    errores.append(f"{rel}: solo puede tener las columnas Categoría y Tipo")
            elif len(filas) > 1:
                errores.append(f"{rel}: solo puede tener la fila de cabecera")
        try:
            texto = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if rel in PERMITIDOS_TEXTO or p.suffix.lower() in EXT_SIN_TEXTO:
            continue
        for nombre, patron in PATRONES.items():
            for m in patron.finditer(texto):
                linea = texto.count("\n", 0, m.start()) + 1
                errores.append(f"{rel}:{linea}: posible {nombre}: {m.group(0)!r}")
    if errores:
        print("Se han encontrado posibles datos financieros. Este repo es público:\n")
        print("\n".join(errores))
        return 1
    print("Sin datos financieros. Todo correcto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
