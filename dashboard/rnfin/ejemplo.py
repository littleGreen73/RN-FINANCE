"""Datos de ejemplo INVENTADOS con la misma forma que la hoja.

Genera movimientos ficticios de enero al mes activo y calcula Resumen, Presupuesto y Anual
con las mismas reglas que las fórmulas de la hoja (plantilla/formulas.md). No lee nada real.
"""
from __future__ import annotations

import datetime as dt
import math
import random

from .esquema import ESQUEMA, TIPOS_RESUMEN

CATEGORIAS = [  # categoría, tipo, presupuesto mensual
    ("Nómina", "Ingreso", 2400), ("Pagas extra", "Ingreso", 0), ("Otros ingresos", "Ingreso", 60),
    ("Alquiler o hipoteca", "Gasto fijo", 750), ("Suministros", "Gasto fijo", 120),
    ("Seguros", "Gasto fijo", 45), ("Suscripciones", "Gasto fijo", 35),
    ("Cuotas de préstamos", "Gasto fijo", 180),
    ("Supermercado", "Gasto variable", 330), ("Restaurantes", "Gasto variable", 120),
    ("Transporte", "Gasto variable", 90), ("Ocio", "Gasto variable", 80),
    ("Ropa", "Gasto variable", 50), ("Salud", "Gasto variable", 40),
    ("Viajes", "Gasto variable", 100), ("Otros gastos", "Gasto variable", 50),
    ("Aportación a ahorro", "Ahorro", 250), ("Aportación a inversión", "Inversión", 150),
    ("Transferencia entre cuentas", "Transferencia", 0),
]
CUENTAS = [("Cuenta nómina", "Corriente", 1800), ("Cuenta de ahorro", "Ahorro", 4000),
           ("Fondo indexado", "Inversión", 2500), ("Efectivo", "Efectivo", 100)]
CONCEPTOS = {
    "Supermercado": ["Super barrio", "Mercado", "Hiper semanal"], "Restaurantes": ["Cena", "Menú del día", "Café"],
    "Transporte": ["Abono transporte", "Gasolina", "Taxi"], "Ocio": ["Cine", "Concierto", "Libro"],
    "Ropa": ["Zapatillas", "Camisetas"], "Salud": ["Farmacia", "Fisio"], "Viajes": ["Tren", "Hotel"],
    "Otros gastos": ["Regalo", "Ferretería"],
}


def _r(x: float) -> float:
    return round(x, 2)


def _movimientos(anio: int, mes: int, hoy: dt.date, rng: random.Random) -> list[dict]:
    movs = []

    def add(fecha, tipo, cuenta, categoria, concepto, importe, destino=""):
        if fecha <= hoy:
            movs.append({"fecha": fecha.isoformat(), "tipo": tipo, "cuenta": cuenta, "cuenta_destino": destino,
                         "categoria": categoria, "concepto": concepto, "importe": _r(importe)})

    for m in range(1, mes + 1):
        d = lambda dia: dt.date(anio, m, min(dia, 28))  # noqa: E731
        add(d(1), "Ingreso", "Cuenta nómina", "Nómina", "Nómina", 2400)
        if m in (6, 12):
            add(d(20), "Ingreso", "Cuenta nómina", "Pagas extra", "Paga extra", 1200)
        if rng.random() < 0.4:
            add(d(rng.randint(5, 25)), "Ingreso", "Cuenta nómina", "Otros ingresos", "Venta segunda mano",
                rng.uniform(20, 140))
        add(d(2), "Gasto", "Cuenta nómina", "Alquiler o hipoteca", "Alquiler", 750)
        add(d(8), "Gasto", "Cuenta nómina", "Suministros", "Luz y agua", 95 + 35 * math.cos((m - 1) / 11 * 2 * math.pi))
        add(d(12), "Gasto", "Cuenta nómina", "Suscripciones", "Música y vídeo", 23.98)
        if m in (1, 7):
            add(d(15), "Gasto", "Cuenta nómina", "Seguros", "Seguro hogar (semestral)", 260)
        add(d(5), "Gasto", "Cuenta nómina", "Cuotas de préstamos", "Préstamo coche", 180)
        for cat, base, n in (("Supermercado", 80, 4), ("Restaurantes", 28, 4), ("Transporte", 30, 3),
                             ("Ocio", 22, 3), ("Ropa", 45, 1), ("Salud", 20, 1), ("Otros gastos", 18, 2)):
            for _ in range(n):
                if rng.random() < 0.85:
                    add(d(rng.randint(1, 28)), "Gasto", "Efectivo" if rng.random() < 0.12 else "Cuenta nómina",
                        cat, rng.choice(CONCEPTOS[cat]), base * rng.uniform(0.5, 1.6))
        if m in (4, 8, 12):
            add(d(rng.randint(3, 25)), "Gasto", "Cuenta nómina", "Viajes", "Escapada", rng.uniform(250, 520))
        add(d(3), "Traslado", "Cuenta nómina", "Aportación a ahorro", "Ahorro del mes", 250, "Cuenta de ahorro")
        add(d(3), "Traslado", "Cuenta nómina", "Aportación a inversión", "Aportación fondo", 150, "Fondo indexado")
        add(d(10), "Traslado", "Cuenta nómina", "Transferencia entre cuentas", "Sacar efectivo", 80, "Efectivo")
    movs.sort(key=lambda x: x["fecha"], reverse=True)
    return movs


def _con_signo(mv: dict) -> float:
    return mv["importe"] if mv["tipo"] == "Ingreso" else -mv["importe"]


def generar(hoy: dt.date | None = None, semilla: int = 7) -> dict:
    hoy = hoy or dt.date.today()
    anio, mes = hoy.year, hoy.month
    rng = random.Random(semilla)
    movs = _movimientos(anio, mes, hoy, rng)
    tipo_de = {c: t for c, t, _ in CATEGORIAS}
    ini_mes = dt.date(anio, mes, 1).isoformat()

    # Presupuesto: como las columnas D a J de la pestaña.
    presupuesto = []
    for cat, tipo, pres in CATEGORIAS:
        if tipo == "Transferencia":
            continue
        signo = 1 if tipo == "Ingreso" else -1
        real = signo * sum(_con_signo(m) for m in movs if m["categoria"] == cat and m["fecha"] >= ini_mes)
        real_anio = signo * sum(_con_signo(m) for m in movs if m["categoria"] == cat)
        prevision = real_anio / mes * 12
        presupuesto.append({
            "categoria": cat, "tipo": tipo, "presupuesto": pres, "real": _r(real),
            "diferencia": _r(real - pres if tipo == "Ingreso" else pres - real),
            "uso": round(real / pres, 4) if pres else 0,
            "real_anio": _r(real_anio), "prevision_anual": _r(prevision), "presupuesto_anual": pres * 12,
            "margen_anual": _r(prevision - pres * 12 if tipo == "Ingreso" else pres * 12 - prevision),
        })

    # Resumen: filas 4 a 24.
    tipos = []
    for t in TIPOS_RESUMEN:
        real = sum(p["real"] for p in presupuesto if p["tipo"] == t)
        pres = sum(p["presupuesto"] for p in presupuesto if p["tipo"] == t)
        tipos.append({"tipo": t, "real": _r(real), "presupuesto": pres,
                      "diferencia": _r(real - pres if t == "Ingreso" else pres - real)})
    tv = {t["tipo"]: t for t in tipos}
    libre_real = tv["Ingreso"]["real"] - sum(tv[t]["real"] for t in TIPOS_RESUMEN[1:])
    libre_pres = tv["Ingreso"]["presupuesto"] - sum(tv[t]["presupuesto"] for t in TIPOS_RESUMEN[1:])

    cuentas = []
    for nombre, tipo, inicial in CUENTAS:
        saldo = inicial + sum(_con_signo(m) for m in movs if m["cuenta"] == nombre) \
            + sum(m["importe"] for m in movs if m["tipo"] == "Traslado" and m["cuenta_destino"] == nombre)
        cuentas.append({"cuenta": nombre, "tipo": tipo, "saldo": _r(saldo)})

    deudas = [
        {"deuda": "Préstamo coche", "capital_inicial": 12000, "pendiente": 7400, "interes": 0.069, "cuota": 180,
         "tipo": "Préstamo coche", "entidad": "Banco ejemplo", "orden_avalancha": 2, "orden_bola_nieve": 2},
        {"deuda": "Tarjeta de crédito", "capital_inicial": 900, "pendiente": 320, "interes": 0.21, "cuota": 60,
         "tipo": "Tarjeta de crédito", "entidad": "Banco ejemplo", "orden_avalancha": 1, "orden_bola_nieve": 1},
    ]
    for dd in deudas:
        dd["pagado"] = round(1 - dd["pendiente"] / dd["capital_inicial"], 4)

    objetivos = []
    for nombre, obj, actual, aport in (("Fondo de emergencia", 9000, 0, 250), ("Viaje a Japón", 3500, 1400, 120),
                                       ("Cambiar de portátil", 1500, 1100, 50)):
        if nombre == "Fondo de emergencia":
            actual = next(c["saldo"] for c in cuentas if c["tipo"] == "Ahorro")
        objetivos.append({"objetivo": nombre, "objetivo_importe": obj, "actual": _r(actual),
                          "aportacion_mensual": aport, "progreso": round(min(actual / obj, 1), 4),
                          "meses_restantes": max(0, math.ceil((obj - actual) / aport)) if aport else None})

    def proximo(dia: int, cada: int, desde_mes: int) -> str:
        f = dt.date(anio, desde_mes, dia)
        while f < hoy:
            m = f.month - 1 + cada
            f = dt.date(f.year + m // 12, m % 12 + 1, dia)
        return f.isoformat()

    fijos = []
    for concepto, tipo, cat, importe, frec, cada, dia, desde in (
            ("Nómina", "Ingreso", "Nómina", 2400, "Mensual", 1, 1, 1),
            ("Alquiler", "Gasto", "Alquiler o hipoteca", 750, "Mensual", 1, 2, 1),
            ("Préstamo coche", "Gasto", "Cuotas de préstamos", 180, "Mensual", 1, 5, 1),
            ("Luz y agua", "Gasto", "Suministros", 95, "Mensual", 1, 8, 1),
            ("Música y vídeo", "Gasto", "Suscripciones", 23.98, "Mensual", 1, 12, 1),
            ("Seguro hogar", "Gasto", "Seguros", 260, "Semestral", 6, 15, 1),
            ("Dominio web", "Gasto", "Suscripciones", 12, "Anual", 12, 20, 3)):
        fijos.append({"concepto": concepto, "tipo": tipo, "cuenta": "Cuenta nómina", "categoria": cat,
                      "importe": importe, "frecuencia": frec, "activo": True,
                      "proximo_cobro": proximo(dia, cada, desde), "equivalente_mensual": _r(importe / cada)})

    # Anual: filas 4 a 15.
    anual = []
    for m in range(1, 13):
        pref = f"{anio}-{m:02d}"
        fila = {"mes": m}
        for t, clave in zip(TIPOS_RESUMEN, ["ingreso", "gasto_fijo", "gasto_variable", "ahorro", "inversion"]):
            signo = 1 if t == "Ingreso" else -1
            fila[clave] = _r(signo * sum(_con_signo(mv) for mv in movs
                                         if mv["fecha"].startswith(pref) and tipo_de.get(mv["categoria"]) == t))
        fila["saldo_libre"] = _r(fila["ingreso"] - fila["gasto_fijo"] - fila["gasto_variable"]
                                 - fila["ahorro"] - fila["inversion"])
        fila["tasa_ahorro"] = round((fila["ahorro"] + fila["inversion"]) / fila["ingreso"], 4) if fila["ingreso"] else 0
        anual.append(fila)

    saldo_cuentas = sum(c["saldo"] for c in cuentas)
    total_deudas = sum(dd["pendiente"] for dd in deudas)
    gasto_mes = tv["Gasto fijo"]["real"] + tv["Gasto variable"]["real"]
    ahorro_cuentas = sum(c["saldo"] for c in cuentas if c["tipo"] == "Ahorro")
    cuotas = sum(dd["cuota"] for dd in deudas)
    return {
        "esquema": ESQUEMA,
        "generado": dt.datetime.now().replace(microsecond=0).isoformat(),
        "origen": "ejemplo",
        "periodo": {"anio": anio, "mes": mes},
        "ajustes": {"objetivo_ahorro": 0.2, "fondo_meses_objetivo": 6},
        "resumen": {
            "tipos": tipos,
            "saldo_libre": {"real": _r(libre_real), "presupuesto": _r(libre_pres)},
            "tasa_ahorro": round((tv["Ahorro"]["real"] + tv["Inversión"]["real"]) / tv["Ingreso"]["real"], 4)
            if tv["Ingreso"]["real"] else 0,
            "saldo_cuentas": _r(saldo_cuentas), "deudas": _r(total_deudas),
            "patrimonio": _r(saldo_cuentas - total_deudas),
            "fondo_meses": round(ahorro_cuentas / gasto_mes, 2) if gasto_mes else 0,
            "fijos_mes": _r(sum(f["equivalente_mensual"] for f in fijos if f["tipo"] == "Gasto")),
            "cuotas_mes": cuotas,
            "cuotas_sobre_ingresos": round(cuotas / tv["Ingreso"]["real"], 4) if tv["Ingreso"]["real"] else 0,
        },
        "presupuesto": presupuesto, "anual": anual, "cuentas": cuentas, "objetivos": objetivos,
        "deudas": deudas, "fijos": fijos, "movimientos": movs[:60],
    }
