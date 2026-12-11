#!/usr/bin/env python3
"""Dashboard de RN Finance (solo visual, en local).

Uso:
  python3 finanzas.py ejemplo            # genera datos/finanzas.json con datos INVENTADOS
  python3 finanzas.py exportar           # lee tu hoja (la 1.ª vez pide permiso en el navegador)
  python3 finanzas.py desconectar        # borra el permiso guardado en tu ordenador
  python3 finanzas.py servir [--puerto 8765]   # abre el dashboard en http://127.0.0.1:8765
  python3 finanzas.py demo salida.html   # un único HTML con datos inventados, para enseñarlo

Los datos reales solo existen en datos/ (ignorado por git). config.local.json tampoco se sube.
"""
from __future__ import annotations

import argparse
import http.server
import json
import pathlib
import sys
import webbrowser

from rnfin import ejemplo, esquema

AQUI = pathlib.Path(__file__).resolve().parent
ESTATICO = AQUI / "static"
DATOS = AQUI / "datos" / "finanzas.json"
CONFIG = AQUI / "config.local.json"


def guardar(datos: dict) -> None:
    errores = esquema.validar(datos)
    if errores:
        sys.exit("El JSON no cumple el contrato:\n" + "\n".join(errores))
    DATOS.parent.mkdir(exist_ok=True)
    DATOS.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Guardado {DATOS.relative_to(AQUI)} ({datos['origen']}, {len(datos['movimientos'])} movimientos)")


def cmd_ejemplo(_args) -> None:
    guardar(ejemplo.generar())


def cmd_exportar(_args) -> None:
    from rnfin import hoja

    if not CONFIG.exists():
        sys.exit("Falta config.local.json. Copia config.example.json y pon el id de tu hoja (ver README).")
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    cliente = pathlib.Path(cfg.get("cliente_oauth", hoja.CLIENTE_POR_DEFECTO)).expanduser()
    token = pathlib.Path(cfg.get("token", hoja.TOKEN_POR_DEFECTO)).expanduser()
    cred = hoja.credenciales(cliente, token)
    guardar(hoja.convertir(hoja.leer_rangos(cfg["id_hoja"], cred)))


def cmd_desconectar(_args) -> None:
    """Borra el token local. Para quitar también el permiso: myaccount.google.com/permissions."""
    from rnfin import hoja

    cfg = json.loads(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
    token = pathlib.Path(cfg.get("token", hoja.TOKEN_POR_DEFECTO)).expanduser()
    if token.exists():
        token.unlink()
        print(f"Borrado {token}")
    else:
        print("No había token guardado.")


class Manejador(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ESTATICO), **kw)

    def _json(self, cuerpo: dict, estado: int = 200) -> None:
        datos = json.dumps(cuerpo, ensure_ascii=False).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def _leer(self) -> dict | None:
        if not DATOS.exists():
            self._json({"error": "No hay datos. Ejecuta 'python3 finanzas.py ejemplo' o 'exportar'."}, 404)
            return None
        return json.loads(DATOS.read_text(encoding="utf-8"))

    def do_GET(self):  # noqa: N802
        ruta = self.path.split("?")[0]
        if ruta == "/api/finanzas":
            if (d := self._leer()) is not None:
                self._json(d)
        elif ruta == "/api/resumen":  # tarjeta para el centro de mando
            if (d := self._leer()) is not None:
                self._json(esquema.resumen_corto(d))
        else:
            super().do_GET()

    def do_POST(self):  # noqa: N802
        # Fase 2: aquí entrará POST /api/movimientos, que añadirá una fila a Movimientos de la hoja.
        self._json({"error": "Solo lectura por ahora. Apuntar gastos llegará en la fase 2."}, 501)

    def log_message(self, fmt, *args):  # sin ruido en consola
        pass


def cmd_servir(args) -> None:
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", args.puerto), Manejador)
    url = f"http://127.0.0.1:{args.puerto}/"
    print(f"Dashboard en {url}  (Ctrl+C para parar)")
    if not args.sin_navegador:
        webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass


def cmd_demo(args) -> None:
    """Empaqueta la web en un solo HTML con datos inventados (sin servidor)."""
    html = (ESTATICO / "index.html").read_text(encoding="utf-8")
    css = "".join((ESTATICO / p).read_text(encoding="utf-8") for p in ("kit/tokens.css", "kit/theme.css", "app.css"))
    js = (ESTATICO / "app.js").read_text(encoding="utf-8")
    datos = json.dumps(ejemplo.generar(), ensure_ascii=False).replace("</", "<\\/")
    html = html.replace('<link rel="stylesheet" href="kit/tokens.css">', "")
    html = html.replace('<link rel="stylesheet" href="kit/theme.css">', "")
    html = html.replace('<link rel="stylesheet" href="app.css">', f"<style>{css}</style>")
    html = html.replace('<script src="app.js"></script>',
                        f"<script>window.RN_DATOS={datos};</script><script>{js}</script>")
    pathlib.Path(args.salida).write_text(html, encoding="utf-8")
    print(f"Demo en {args.salida}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("ejemplo").set_defaults(f=cmd_ejemplo)
    sub.add_parser("exportar").set_defaults(f=cmd_exportar)
    sub.add_parser("desconectar").set_defaults(f=cmd_desconectar)
    s = sub.add_parser("servir")
    s.add_argument("--puerto", type=int, default=8765)
    s.add_argument("--sin-navegador", action="store_true")
    s.set_defaults(f=cmd_servir)
    d = sub.add_parser("demo")
    d.add_argument("salida")
    d.set_defaults(f=cmd_demo)
    args = p.parse_args()
    args.f(args)


if __name__ == "__main__":
    main()
