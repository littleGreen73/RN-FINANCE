# Cómo usar la hoja

## Al empezar

1. En **Cuentas**, escribe tus cuentas con su tipo y saldo inicial.
2. En **Categorias**, revisa las categorías y pon el presupuesto mensual de cada una.
3. En **Ajustes**, pon el año y el mes que quieres ver, tu objetivo de tasa de ahorro y los meses de fondo de emergencia.
4. Borra las filas de ejemplo que dicen «(borrar)».

## Cada vez que gastas o cobras

Añade una fila en **Movimientos**: fecha, tipo, cuenta, categoría, concepto e importe. Método de pago y pagado por son opcionales.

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

## Extracto del banco

1. Descarga el extracto del banco y copia las columnas de fecha, concepto e importe.
2. Pégalas en **Importar** y elige la cuenta.
3. Mira las sugerencias: tipo, importe en positivo, categoría según tus **Reglas** y si ya estaba apuntado.
4. Pasa a Movimientos las filas con «No» y borra el extracto de Importar.
5. Si una categoría sale «Sin regla» y se repite, añade una regla en Reglas.

## Revisión mensual (15 minutos)

Al empezar cada mes, sobre el mes que acaba de terminar:

1. **Al día**: pega el extracto en Importar y pasa lo que falte, para que la hoja tenga todo el mes.
2. **Mes**: pon el mes en Ajustes (B4) y mira **Resumen**: saldo libre, tasa de ahorro frente al objetivo, patrimonio y fondo de emergencia.
3. **Presupuesto**: qué categorías pasan del 100 % y cómo va la **previsión anual** frente al presupuesto anual.
4. **Deudas y objetivos**: actualiza el saldo pendiente de cada deuda y el importe actual de cada objetivo.
5. **Una decisión**: cambia una sola cosa (un presupuesto, una aportación, cancelar algo) y apúntala.
6. **Cada trimestre**: repasa **Fijos** y desmarca o cancela lo que ya no uses.
7. **AFFiNE**: guarda la revisión del mes (ver [`affine.md`](affine.md)).

Claude puede hacer los pasos 2 a 4 por ti y prepararte el texto del paso 7: pídele «haz la revisión de noviembre».

## Con Claude

Con el conector de Google Sheets activo, puedes pedir a Claude cosas como «apunta 45,30 de supermercado hoy en la cuenta corriente» o «¿cómo voy este mes?». Claude escribe solo en Movimientos (y en las pestañas de datos si se lo pides) y nunca en las de fórmulas.
