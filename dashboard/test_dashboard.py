"""Pruebas del dashboard: python3 -m unittest discover dashboard"""
import datetime as dt
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from rnfin import ejemplo, esquema, hoja  # noqa: E402


class PruebasEjemplo(unittest.TestCase):
    def test_cumple_contrato(self):
        d = ejemplo.generar(dt.date(2026, 5, 20))
        self.assertEqual(esquema.validar(d), [])
        self.assertEqual(d["origen"], "ejemplo")
        self.assertEqual(len(d["anual"]), 12)

    def test_saldo_libre_cuadra(self):
        d = ejemplo.generar(dt.date(2026, 9, 28))
        t = {x["tipo"]: x["real"] for x in d["resumen"]["tipos"]}
        libre = t["Ingreso"] - sum(t[k] for k in esquema.TIPOS_RESUMEN[1:])
        self.assertAlmostEqual(d["resumen"]["saldo_libre"]["real"], libre, places=1)

    def test_resumen_corto(self):
        r = esquema.resumen_corto(ejemplo.generar(dt.date(2026, 3, 15)))
        self.assertIn("tasa_ahorro", r)


class PruebasHoja(unittest.TestCase):
    """Convierte filas con la forma que devuelve la API de Sheets (valores inventados)."""

    def filas(self):
        resumen = [[""] * 4 for _ in range(24)]
        resumen[3] = ["Ingreso", 100, 100, 0]
        resumen[8] = ["Saldo libre", 10, 0, 10]
        resumen[16] = ["Patrimonio neto", 50]
        return {
            "ajustes": [[""], [""], ["Año activo", 2026], ["Mes activo", 4], [""], [""], ["Objetivo", 0.25], ["Fondo", 3]],
            "resumen": resumen,
            "presupuesto": [["Ocio", "Gasto variable", 10, 12, -2, 1.2, 40, 120, 120, 0]],
            "anual": [["", 100, 20, 30, 10, 0, 40, 0.1]] * 12,
            "cuentas": [["Cuenta (borrar)", "Corriente", 0, 0], ["Cuenta A", "Corriente", 0, 70]],
            "objetivos": [], "deudas": [], "fijos": [["Recibo", "Gasto", "Cuenta A", "Ocio", 5, "Mensual", 46000, True, "", 1, 46150, 5]],
            "movimientos": [[46120, "Gasto", "Cuenta A", "", "Ocio", "Cine", 7]],
        }

    def test_convierte(self):
        d = hoja.convertir(self.filas())
        self.assertEqual(esquema.validar(d), [])
        self.assertEqual(d["periodo"], {"anio": 2026, "mes": 4})
        self.assertEqual(d["ajustes"]["objetivo_ahorro"], 0.25)
        self.assertEqual([c["cuenta"] for c in d["cuentas"]], ["Cuenta A"])  # quita las filas de ejemplo
        self.assertEqual(d["resumen"]["patrimonio"], 50)
        self.assertEqual(d["movimientos"][0]["fecha"], "2026-04-08")


if __name__ == "__main__":
    unittest.main()
