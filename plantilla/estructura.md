# Estructura de la hoja

La hoja tiene 9 pestañas. Las de **datos** las rellenas tú; las de **cálculo** son fórmulas y no se tocan. Convención de color: azul para lo que escribes, negro para fórmulas.

| Pestaña | Tipo | Filas congeladas | Contenido |
|---|---|---|---|
| Movimientos | Datos | 1 | Un movimiento por fila |
| Cuentas | Datos + cálculo | 1 | Cuentas y su saldo |
| Categorias | Datos | 1 | Categorías, su tipo y presupuesto mensual |
| Objetivos | Datos + cálculo | 1 | Metas de ahorro |
| Deudas | Datos + cálculo | 1 | Préstamos y su avance |
| Ajustes | Configuración | 0 | Mes activo, objetivos y listas de tipos |
| Resumen | Cálculo | 0 | Foto del mes activo y patrimonio |
| Presupuesto | Cálculo | 3 | Real contra presupuesto por categoría del mes activo |
| Anual | Cálculo | 3 | Totales por mes y tipo del año activo |

## Movimientos

Columnas: `Fecha`, `Cuenta`, `Categoría`, `Concepto`, `Importe (€)` ([cabeceras](cabeceras/movimientos.csv)).

- Ingresos en positivo, gastos en negativo.
- `Cuenta` debe existir en Cuentas y `Categoría` en Categorias (validación de datos con lista desplegable).

## Cuentas

Columnas: `Cuenta`, `Tipo`, `Saldo inicial (€)`, `Saldo actual (€)`. `Tipo` es uno de los tipos de cuenta de Ajustes (Corriente, Ahorro, Inversión, Efectivo). `Saldo actual` es fórmula.

## Categorias

Columnas: `Categoría`, `Tipo`, `Presupuesto mensual (€)`. Tipos posibles: Ingreso, Gasto fijo, Gasto variable, Ahorro, Inversión, Transferencia. Las categorías por defecto están en [categorias.csv](categorias.csv).

## Objetivos

Columnas: `Objetivo`, `Importe objetivo (€)`, `Importe actual (€)`, `Aportación mensual (€)`, `Progreso` (fórmula), `Meses restantes` (fórmula).

## Deudas

Columnas: `Deuda`, `Capital inicial (€)`, `Saldo pendiente (€)`, `Interés anual`, `Cuota mensual (€)`, y tres fórmulas: `Intereses del mes`, `Meses restantes`, `Pagado`.

## Ajustes

| Celda | Qué es | Valor por defecto |
|---|---|---|
| B3 | Año activo | año en curso |
| B4 | Mes activo (1 a 12) | mes en curso |
| B5 | Primer día del mes | fórmula |
| B6 | Último día del mes | fórmula |
| B7 | Objetivo de tasa de ahorro | 20 % |
| B8 | Fondo de emergencia objetivo (meses de gasto) | 6 |
| D4:D9 | Tipos de categoría | Ingreso, Gasto fijo, Gasto variable, Ahorro, Inversión, Transferencia |
| F4:F7 | Tipos de cuenta | Corriente, Ahorro, Inversión, Efectivo |

## Resumen

Filas 4 a 8: Ingreso, Gasto fijo, Gasto variable, Ahorro, Inversión, con columnas `Real del mes`, `Presupuesto` y `Diferencia`. Fila 9: Saldo libre del mes. Después: tasa de ahorro real y objetivo, saldo en cuentas, deudas pendientes, patrimonio neto y fondo de emergencia (meses cubiertos y objetivo).

## Presupuesto

Desde la fila 4, una fila por categoría (copiada de Categorias) con `Presupuesto`, `Real`, `Diferencia` y `% usado` del mes activo. Preparada para 30 categorías (filas 4 a 33).

## Anual

Filas 4 a 15: un mes por fila del año activo. Columnas por tipo, saldo libre y tasa de ahorro. Fila 16: totales.

Las fórmulas exactas están en [formulas.md](formulas.md).
