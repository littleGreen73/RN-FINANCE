# Cómo usar la hoja

## Al empezar

1. En **Cuentas**, escribe tus cuentas con su tipo y saldo inicial.
2. En **Categorias**, revisa las categorías y pon el presupuesto mensual de cada una.
3. En **Ajustes**, pon el año y el mes que quieres ver, tu objetivo de tasa de ahorro y los meses de fondo de emergencia.
4. Borra las filas de ejemplo que dicen «(borrar)».

## Cada vez que gastas o cobras

Añade una fila en **Movimientos**: fecha, tipo, cuenta, categoría, concepto e importe.

- `Tipo`: Gasto, Ingreso o Traslado.
- `Importe` siempre en positivo: `45,30`. El signo lo pone el tipo.
- Marca `Recurrente` si es un cargo que se repite (recibo, suscripción, nómina).

## Traslados, ahorro e inversión

Mover dinero entre tus cuentas es **una sola fila** de tipo Traslado:

| Fecha | Tipo | Cuenta | Cuenta destino | Categoría | Concepto | Importe |
|---|---|---|---|---|---|---|
| 01/01 | Traslado | Cuenta corriente | Cuenta de ahorro | Aportación a ahorro | Ahorro del mes | 200,00 |

- Resta de `Cuenta` y suma en `Cuenta destino`, así los saldos cuadran.
- Con la categoría «Aportación a ahorro» o «Aportación a inversión» cuenta como ahorro en el Resumen.
- Para un traslado que no es ahorro (pagar la tarjeta de crédito, sacar efectivo), usa «Transferencia entre cuentas»: solo mueve saldo.

## Fijos

En **Fijos** apunta una vez cada recibo, suscripción o ingreso que se repite, con su importe, frecuencia y la fecha de un cobro. La hoja calcula el próximo cobro y cuánto supone al mes. Si cancelas uno, desmarca `Activo`.

Los cobros reales se siguen apuntando en Movimientos cuando llegan.

## Deudas

Además del capital, la cuota y el interés, rellena tipo, entidad, día de pago y fecha de fin. Las columnas `Orden avalancha` y `Orden bola de nieve` dicen a qué deuda conviene destinar el dinero extra según el método que prefieras: avalancha (primero el interés más alto, se pagan menos intereses) o bola de nieve (primero la deuda más pequeña, se cierran antes).

## Revisión mensual

1. Cambia el mes en Ajustes (B4).
2. Mira **Resumen**: saldo libre, tasa de ahorro, patrimonio y fondo de emergencia.
3. Mira **Presupuesto**: qué categorías se han pasado (% usado por encima de 100 %).
4. Una vez al trimestre, repasa **Fijos** y desmarca o cancela lo que ya no uses.
5. Apunta conclusiones y ajustes en tu página de revisión mensual de AFFiNE.

## Con Claude

Con el conector de Google Sheets activo, puedes pedir a Claude cosas como «apunta 45,30 de supermercado hoy en la cuenta corriente» o «¿cómo voy este mes?». Claude escribe solo en Movimientos (y en las pestañas de datos si se lo pides) y nunca en las de fórmulas.
