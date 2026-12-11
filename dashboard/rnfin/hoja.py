"""Lee la hoja privada de Google Sheets y la convierte al contrato del dashboard.

Solo lectura: pide los rangos de las pestañas con la API de Google Sheets y no escribe nada.
La hoja sigue siendo el motor: Resumen, Presupuesto y Anual se leen ya calculados.

Autorización con tu propia cuenta de Google (OAuth de escritorio): la primera vez se abre
el navegador, das permiso de solo lectura y el token se guarda en tu ordenador, fuera del repo
(por defecto ~/.config/rn-finance/token.json). Las siguientes veces ya no pregunta.

Necesita: pip install google-auth google-auth-oauthlib requests
"""
from __future__ import annotations

import datetime as dt
import pathlib
from typing import Any

from .esquema import ESQUEMA, TIPOS_RESUMEN

RANGOS = {
    "ajustes": "Ajustes!A1:B8",
    "resumen": "Resumen!A1:D24",
    "presupuesto": "Presupuesto!A4:J33",
    "anual": "Anual!A4:H15",
    "cuentas": "Cuentas!A2:D",
    "objetivos": "Objetivos!A2:F",
    "deudas": "Deudas!A2:N",
    "fijos": "Fijos!A2:L",
    "movimientos": "Movimientos!A2:G",
}
SOLO_LECTURA = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
EPOCA_SHEETS = dt.date(1899, 12, 30)
CARPETA = pathlib.Path("~/.config/rn-finance").expanduser()
CLIENTE_POR_DEFECTO = CARPETA / "cliente-oauth.json"
TOKEN_POR_DEFECTO = CARPETA / "token.json"


def credenciales(cliente: pathlib.Path = CLIENTE_POR_DEFECTO, token: pathlib.Path = TOKEN_POR_DEFECTO):
    """Devuelve credenciales de solo lectura; abre el navegador solo si no hay token válido."""
    from google.auth.transport.requests import Request  # dependencias opcionales
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    cred = None
    if token.exists():
        cred = Credentials.from_authorized_user_file(str(token), SOLO_LECTURA)
    if cred and cred.valid:
        return cred
    if cred and cred.expired and cred.refresh_token:
        try:
            cred.refresh(Request())
        except Exception:  # token caducado (app en modo prueba: 7 días) o revocado
            print("El permiso guardado ha caducado; hay que volver a aceptarlo.")
            cred = None
    if not cred or not cred.valid:
        if not cliente.exists():
            raise SystemExit(f"No encuentro el cliente OAuth en {cliente}. Sigue los pasos de dashboard/README.md.")
        flujo = InstalledAppFlow.from_client_secrets_file(str(cliente), SOLO_LECTURA)
        print("Se abre el navegador para que des permiso de solo lectura a tu hoja…")
        cred = flujo.run_local_server(port=0, open_browser=True)
    token.parent.mkdir(parents=True, exist_ok=True)
    token.write_text(cred.to_json(), encoding="utf-8")
    token.chmod(0o600)
    return cred


def leer_rangos(id_hoja: str, cred) -> dict[str, list[list[Any]]]:
    from google.auth.transport.requests import AuthorizedSession

    sesion = AuthorizedSession(cred)
    url = f"https://sheets.googleapis.com/v4/spreadsheets/{id_hoja}/values:batchGet"
    params = [("ranges", r) for r in RANGOS.values()]
    params += [("valueRenderOption", "UNFORMATTED_VALUE"), ("dateTimeRenderOption", "SERIAL_NUMBER")]
    resp = sesion.get(url, params=params, timeout=30)
    resp.raise_for_status()
    valores = [vr.get("values", []) for vr in resp.json().get("valueRanges", [])]
    return dict(zip(RANGOS.keys(), valores))


# --- conversión de filas a contrato -------------------------------------------------------------

def _c(fila: list, i: int, defecto: Any = "") -> Any:
    return fila[i] if i < len(fila) and fila[i] != "" else defecto


def _num(v: Any) -> float:
    try:
        return round(float(v), 4)
    except (TypeError, ValueError):
        return 0.0


def _fecha(v: Any) -> str:
    if isinstance(v, (int, float)) and v:
        return (EPOCA_SHEETS + dt.timedelta(days=int(v))).isoformat()
    return str(v or "")


def _es_ejemplo(nombre: Any) -> bool:
    return "(borrar)" in str(nombre)


def convertir(r: dict[str, list[list[Any]]]) -> dict:
    # Celdas fijas de Ajustes (plantilla/estructura.md): B3 año, B4 mes, B7 objetivo de ahorro, B8 fondo.
    filas_aj = r.get("ajustes", [])

    def ajuste(fila_hoja: int, defecto: float) -> float:
        i = fila_hoja - 1
        return _num(_c(filas_aj[i], 1, defecto)) if i < len(filas_aj) else defecto

    hoy = dt.date.today()
    anio = int(ajuste(3, hoy.year)) or hoy.year
    mes = int(ajuste(4, hoy.month)) or hoy.month
    objetivo = ajuste(7, 0.2)
    fondo_obj = ajuste(8, 6)

    res = r.get("resumen", [])

    def celda(fila_hoja: int, col: int) -> float:  # fila_hoja empieza en 1, col en 0 (A)
        i = fila_hoja - 1
        return _num(_c(res[i], col, 0)) if i < len(res) else 0.0

    tipos = [{"tipo": t, "real": celda(4 + i, 1), "presupuesto": celda(4 + i, 2), "diferencia": celda(4 + i, 3)}
             for i, t in enumerate(TIPOS_RESUMEN)]

    presupuesto = []
    for f in r.get("presupuesto", []):
        if not _c(f, 0) or _es_ejemplo(_c(f, 0)):
            continue
        presupuesto.append({
            "categoria": str(_c(f, 0)), "tipo": str(_c(f, 1)), "presupuesto": _num(_c(f, 2, 0)),
            "real": _num(_c(f, 3, 0)), "diferencia": _num(_c(f, 4, 0)), "uso": _num(_c(f, 5, 0)),
            "real_anio": _num(_c(f, 6, 0)), "prevision_anual": _num(_c(f, 7, 0)),
            "presupuesto_anual": _num(_c(f, 8, 0)), "margen_anual": _num(_c(f, 9, 0)),
        })

    anual = []
    for i, f in enumerate(r.get("anual", [])[:12]):
        anual.append({"mes": i + 1, "ingreso": _num(_c(f, 1, 0)), "gasto_fijo": _num(_c(f, 2, 0)),
                      "gasto_variable": _num(_c(f, 3, 0)), "ahorro": _num(_c(f, 4, 0)),
                      "inversion": _num(_c(f, 5, 0)), "saldo_libre": _num(_c(f, 6, 0)),
                      "tasa_ahorro": _num(_c(f, 7, 0))})

    cuentas = [{"cuenta": str(_c(f, 0)), "tipo": str(_c(f, 1)), "saldo": _num(_c(f, 3, 0))}
               for f in r.get("cuentas", []) if _c(f, 0) and not _es_ejemplo(_c(f, 0))]
    objetivos = [{"objetivo": str(_c(f, 0)), "objetivo_importe": _num(_c(f, 1, 0)), "actual": _num(_c(f, 2, 0)),
                  "aportacion_mensual": _num(_c(f, 3, 0)), "progreso": _num(_c(f, 4, 0)),
                  "meses_restantes": _c(f, 5, None)}
                 for f in r.get("objetivos", []) if _c(f, 0) and not _es_ejemplo(_c(f, 0))]
    deudas = [{"deuda": str(_c(f, 0)), "capital_inicial": _num(_c(f, 1, 0)), "pendiente": _num(_c(f, 2, 0)),
               "interes": _num(_c(f, 3, 0)), "cuota": _num(_c(f, 4, 0)), "pagado": _num(_c(f, 7, 0)),
               "tipo": str(_c(f, 8)), "entidad": str(_c(f, 9)),
               "orden_avalancha": _c(f, 12, None), "orden_bola_nieve": _c(f, 13, None)}
              for f in r.get("deudas", []) if _c(f, 0) and not _es_ejemplo(_c(f, 0))]
    fijos = [{"concepto": str(_c(f, 0)), "tipo": str(_c(f, 1)), "cuenta": str(_c(f, 2)),
              "categoria": str(_c(f, 3)), "importe": _num(_c(f, 4, 0)), "frecuencia": str(_c(f, 5)),
              "activo": _c(f, 7, False) is True, "proximo_cobro": _fecha(_c(f, 10)),
              "equivalente_mensual": _num(_c(f, 11, 0))}
             for f in r.get("fijos", []) if _c(f, 0) and not _es_ejemplo(_c(f, 0))]
    movimientos = [{"fecha": _fecha(_c(f, 0)), "tipo": str(_c(f, 1)), "cuenta": str(_c(f, 2)),
                    "cuenta_destino": str(_c(f, 3)), "categoria": str(_c(f, 4)), "concepto": str(_c(f, 5)),
                    "importe": _num(_c(f, 6, 0))}
                   for f in r.get("movimientos", []) if _c(f, 0) and not _es_ejemplo(_c(f, 5))]
    movimientos.sort(key=lambda m: m["fecha"], reverse=True)

    return {
        "esquema": ESQUEMA,
        "generado": dt.datetime.now().replace(microsecond=0).isoformat(),
        "origen": "hoja",
        "periodo": {"anio": anio, "mes": mes},
        "ajustes": {"objetivo_ahorro": objetivo, "fondo_meses_objetivo": fondo_obj},
        "resumen": {
            "tipos": tipos,
            "saldo_libre": {"real": celda(9, 1), "presupuesto": celda(9, 2)},
            "tasa_ahorro": celda(11, 1), "saldo_cuentas": celda(15, 1), "deudas": celda(16, 1),
            "patrimonio": celda(17, 1), "fondo_meses": celda(18, 1), "fijos_mes": celda(22, 1),
            "cuotas_mes": celda(23, 1), "cuotas_sobre_ingresos": celda(24, 1),
        },
        "presupuesto": presupuesto, "anual": anual, "cuentas": cuentas, "objetivos": objetivos,
        "deudas": deudas, "fijos": fijos, "movimientos": movimientos[:200],
    }
