# Estructura de la hoja

La hoja tiene 12 pestañas. Las de **datos** las rellenas tú; las de **cálculo** son fórmulas y no se tocan. Convención de color: azul para lo que escribes, negro para fórmulas.

| Pestaña | Tipo | Filas congeladas | Contenido |
|---|---|---|---|
| Movimientos | Datos | 1 | Un movimiento por fila |
| Cuentas | Datos + cálculo | 1 | Cuentas y su saldo |
| Categorias | Datos | 1 | Categorías, su tipo y presupuesto mensual |
| Objetivos | Datos + cálculo | 1 | Metas de ahorro |
| Deudas | Datos + cálculo | 1 | Préstamos y su avance |
| Fijos | Datos + cálculo | 1 | Recibos, suscripciones e ingresos que se repiten |
| Importar | Datos + cálculo | 1 | Extracto del banco pegado, con tipo y categoría sugeridos |
| Reglas | Datos | 1 | Texto del concepto del banco y la categoría que le toca |
| Ajustes | Configuración | 0 | Mes activo, objetivos y listas de tipos |
| Resumen | Cálculo | 0 | Foto del mes activo y patrimonio |
| Presupuesto | Cálculo | 3 | Real contra presupuesto por categoría del mes activo |
| Anual | Cálculo | 3 | Totales por mes y tipo del año activo |

## Movimientos

Columnas: `Fecha`, `Tipo`, `Cuenta`, `Cuenta destino`, `Categoría`, `Concepto`, `Importe (€)`, `Recurrente`, la fórmula `Importe con signo (€)`, `Método de pago` y `Pagado por` ([cabeceras](cabeceras/movimientos.csv)).

- `Tipo` es Gasto, Ingreso o Traslado (lista en Ajustes H4:H6).
- `Importe (€)` va siempre en positivo; la validación no deja escribir negativos. El signo lo pone `Tipo`.
- `Cuenta destino` solo se rellena en los traslados: es la cuenta que recibe el dinero.
- `Recurrente` es una casilla para los cargos que se repiten.
- `Método de pago` (Tarjeta, Efectivo, Bizum, Transferencia, Domiciliación, Otro) y `Pagado por` (Yo, Compartido, Otra persona) son opcionales; sirven para filtrar y para repartir gastos compartidos.
- `Importe con signo (€)` (columna I) es una sola fórmula en I2 que calcula toda la columna: positivo en ingresos, negativo en gastos y traslados. No se escribe en ella.
- `Cuenta`, `Cuenta destino` y `Categoría` deben existir en Cuentas y Categorias (lista desplegable).

Un traslado es una sola fila: resta de `Cuenta` y suma en `Cuenta destino`. Si lleva una categoría de tipo Ahorro o Inversión, cuenta como ahorro en Resumen, Presupuesto y Anual; si no lleva categoría (o lleva «Transferencia entre cuentas»), solo mueve saldo.

## Cuentas

Columnas: `Cuenta`, `Tipo`, `Saldo inicial (€)`, `Saldo actual (€)`. `Tipo` es uno de los tipos de cuenta de Ajustes (Corriente, Ahorro, Inversión, Efectivo). `Saldo actual` es fórmula.

## Categorias

Columnas: `Categoría`, `Tipo`, `Presupuesto mensual (€)`. Tipos posibles: Ingreso, Gasto fijo, Gasto variable, Ahorro, Inversión, Transferencia. Las categorías por defecto están en [categorias.csv](categorias.csv).

## Objetivos

Columnas: `Objetivo`, `Importe objetivo (€)`, `Importe actual (€)`, `Aportación mensual (€)`, `Progreso` (fórmula), `Meses restantes` (fórmula).

## Deudas

Columnas: `Deuda`, `Capital inicial (€)`, `Saldo pendiente (€)`, `Interés anual`, `Cuota mensual (€)`, tres fórmulas (`Intereses del mes`, `Meses restantes`, `Pagado`), cuatro datos más (`Tipo`, `Entidad`, `Día de pago`, `Fecha de fin`) y dos fórmulas de orden:

- `Orden avalancha`: 1 para la deuda con el interés más alto. Con este método, el dinero extra va primero a ella y se pagan menos intereses en total.
- `Orden bola de nieve`: 1 para la deuda con menos saldo pendiente. Con este método se cierran deudas antes, lo que ayuda a mantener el ritmo.

Las deudas con saldo 0 no entran en el orden. `Tipo` sale de la lista de Ajustes (L4:L9).

## Fijos

Recibos, suscripciones, nómina y cualquier cargo o ingreso que se repite ([cabeceras](cabeceras/fijos.csv)).

Columnas de datos: `Concepto`, `Tipo`, `Cuenta`, `Categoría`, `Importe (€)`, `Frecuencia` (Mensual, Bimestral, Trimestral, Semestral o Anual), `Fecha de un cobro` (cualquier cobro pasado o futuro), `Activo` (casilla) y `Notas`.

Fórmulas: `Meses entre cobros`, `Próximo cobro` (la primera fecha de la serie que sea hoy o posterior) y `Equivalente mensual (€)` (importe entre meses; 0 si no está activo).

Esta pestaña no apunta movimientos: sirve para ver qué se va a cobrar, cuánto suman los fijos al mes y repasar cada trimestre qué sobra. Los cobros reales se siguen apuntando en Movimientos, con `Recurrente` marcado.

## Importar

Para pasar el extracto del banco sin teclearlo ([cabeceras](cabeceras/importar.csv)). Se pegan `Fecha`, `Concepto del banco` e `Importe del banco (€)` tal como vienen (gastos en negativo) y se elige la `Cuenta`. Cuatro fórmulas en la fila 2 rellenan toda la columna:

- `Tipo sugerido`: Ingreso si el importe es positivo, Gasto si es negativo.
- `Importe (€)`: el importe en positivo, listo para Movimientos.
- `Categoría sugerida`: la de la primera regla de Reglas cuyo texto aparece en el concepto; «Sin regla» si ninguna encaja.
- `¿Ya en Movimientos?`: «Sí» si ya hay un apunte con la misma fecha e importe.

Las filas con «No» se pasan a Movimientos (a mano o pidiéndoselo a Claude) y después se borran de Importar. Los traslados entre tus cuentas salen aquí como gasto o ingreso: corrígelos a Traslado al pasarlos.

## Reglas

Columnas: `Texto que contiene`, `Categoría`, `Notas` ([cabeceras](cabeceras/reglas.csv)). No distingue mayúsculas. Si varias reglas encajan, gana la de más arriba, así que pon las más concretas primero.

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
| H4:H6 | Tipos de movimiento | Gasto, Ingreso, Traslado |
| J4:J8 | Frecuencias de Fijos | Mensual, Bimestral, Trimestral, Semestral, Anual |
| L4:L9 | Tipos de deuda | Hipoteca, Préstamo personal, Préstamo coche, Tarjeta de crédito, Microcrédito, Otra |
| N4:N9 | Métodos de pago | Tarjeta, Efectivo, Bizum, Transferencia, Domiciliación, Otro |
| P4:P6 | Pagado por | Yo, Compartido, Otra persona |

## Resumen

Filas 4 a 8: Ingreso, Gasto fijo, Gasto variable, Ahorro, Inversión, con columnas `Real del mes`, `Presupuesto` y `Diferencia`. Fila 9: Saldo libre del mes. Después: tasa de ahorro real y objetivo, saldo en cuentas, deudas pendientes, patrimonio neto y fondo de emergencia (meses cubiertos y objetivo). Filas 21 a 24, «Fijos y deudas»: equivalente mensual de los fijos de gasto activos, cuotas de deudas al mes y qué parte de los ingresos del mes se llevan esas cuotas.

## Presupuesto

Desde la fila 4, una fila por categoría (copiada de Categorias) con `Presupuesto`, `Real`, `Diferencia` y `% usado` del mes activo. Preparada para 30 categorías (filas 4 a 33).

A la derecha, la vista del año: `Real del año` (de enero al mes activo), `Previsión anual` (lo real al ritmo de los meses que van, llevado a 12 meses), `Presupuesto anual` (mensual por 12) y `Margen anual` (positivo si vas bien). La previsión es más fiable cuantos más meses tengas apuntados.

## Anual

Filas 4 a 15: un mes por fila del año activo. Columnas por tipo, saldo libre y tasa de ahorro. Fila 16: totales.

Las fórmulas exactas están en [formulas.md](formulas.md).
