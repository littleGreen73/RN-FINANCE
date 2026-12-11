"""Contrato del fichero de datos del dashboard (rn-finance/dashboard@1).

El dashboard solo lee este JSON. Da igual quién lo genere (la hoja, datos de ejemplo o,
más adelante, un banco): mientras cumpla el contrato, la web lo pinta.
"""
from __future__ import annotations

ESQUEMA = "rn-finance/dashboard@1"

TIPOS_RESUMEN = ["Ingreso", "Gasto fijo", "Gasto variable", "Ahorro", "Inversión"]

# Claves de cada bloque. Sirven para validar y como documentación viva.
CLAVES = {
    "raiz": ["esquema", "generado", "origen", "periodo", "ajustes", "resumen",
             "presupuesto", "anual", "cuentas", "objetivos", "deudas", "fijos", "movimientos"],
    "periodo": ["anio", "mes"],
    "ajustes": ["objetivo_ahorro", "fondo_meses_objetivo"],
    "resumen": ["tipos", "saldo_libre", "tasa_ahorro", "saldo_cuentas", "deudas", "patrimonio",
                "fondo_meses", "fijos_mes", "cuotas_mes", "cuotas_sobre_ingresos"],
    "presupuesto": ["categoria", "tipo", "presupuesto", "real", "diferencia", "uso",
                    "real_anio", "prevision_anual", "presupuesto_anual", "margen_anual"],
    "anual": ["mes", "ingreso", "gasto_fijo", "gasto_variable", "ahorro", "inversion",
              "saldo_libre", "tasa_ahorro"],
    "cuentas": ["cuenta", "tipo", "saldo"],
    "objetivos": ["objetivo", "objetivo_importe", "actual", "aportacion_mensual", "progreso", "meses_restantes"],
    "deudas": ["deuda", "capital_inicial", "pendiente", "interes", "cuota", "pagado", "tipo", "entidad",
               "orden_avalancha", "orden_bola_nieve"],
    "fijos": ["concepto", "tipo", "cuenta", "categoria", "importe", "frecuencia", "activo",
              "proximo_cobro", "equivalente_mensual"],
    "movimientos": ["fecha", "tipo", "cuenta", "cuenta_destino", "categoria", "concepto", "importe"],
}

LISTAS = ["presupuesto", "anual", "cuentas", "objetivos", "deudas", "fijos", "movimientos"]


def validar(datos: dict) -> list[str]:
    """Devuelve la lista de problemas; vacía si el JSON cumple el contrato."""
    errores = []
    if datos.get("esquema") != ESQUEMA:
        errores.append(f"esquema distinto de {ESQUEMA}: {datos.get('esquema')!r}")
    for k in CLAVES["raiz"]:
        if k not in datos:
            errores.append(f"falta la clave {k}")
    for bloque in ("periodo", "ajustes", "resumen"):
        for k in CLAVES[bloque]:
            if k not in datos.get(bloque, {}):
                errores.append(f"{bloque}: falta {k}")
    for bloque in LISTAS:
        filas = datos.get(bloque, [])
        if not isinstance(filas, list):
            errores.append(f"{bloque} debe ser una lista")
            continue
        for i, fila in enumerate(filas):
            for k in CLAVES[bloque]:
                if k not in fila:
                    errores.append(f"{bloque}[{i}]: falta {k}")
    return errores


def resumen_corto(datos: dict) -> dict:
    """Lo mínimo para una tarjeta en otro panel (centro de mando)."""
    r = datos["resumen"]
    tipos = {t["tipo"]: t for t in r["tipos"]}
    gasto = tipos.get("Gasto fijo", {}).get("real", 0) + tipos.get("Gasto variable", {}).get("real", 0)
    pasadas = [p["categoria"] for p in datos["presupuesto"]
               if p["tipo"].startswith("Gasto") and p["presupuesto"] and p["uso"] > 1]
    return {
        "esquema": ESQUEMA + "#resumen",
        "generado": datos["generado"],
        "origen": datos["origen"],
        "periodo": datos["periodo"],
        "ingresos_mes": tipos.get("Ingreso", {}).get("real", 0),
        "gastos_mes": round(gasto, 2),
        "saldo_libre": r["saldo_libre"]["real"],
        "tasa_ahorro": r["tasa_ahorro"],
        "objetivo_ahorro": datos["ajustes"]["objetivo_ahorro"],
        "patrimonio": r["patrimonio"],
        "categorias_pasadas": pasadas,
    }
