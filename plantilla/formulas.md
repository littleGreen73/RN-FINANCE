# Fórmulas de la hoja

Fórmulas tal cual en Google Sheets con configuración regional española (separador `;`). Con configuración en inglés, cambia `;` por `,`.

## Ajustes

| Celda | Fórmula |
|---|---|
| B5 | `=DATE(B3;B4;1)` |
| B6 | `=EOMONTH(B5;0)` |

## Movimientos

| Celda | Fórmula |
|---|---|
| I2 Importe con signo | `=ARRAYFORMULA(IF(G2:G="";"";IF(B2:B="Ingreso";G2:G;-G2:G)))` |

Una sola fórmula en I2 rellena toda la columna, también las filas que se añadan. El resto de pestañas suma esta columna, no `Importe (€)`.

## Cuentas

| Celda | Fórmula (fila 2, copiar hacia abajo) |
|---|---|
| D2 | `=IF($A2="";"";C2+SUMIFS(Movimientos!$I:$I;Movimientos!$C:$C;$A2)+SUMIFS(Movimientos!$G:$G;Movimientos!$D:$D;$A2;Movimientos!$B:$B;"Traslado"))` |

El primer `SUMIFS` resta o suma lo que sale o entra por `Cuenta`; el segundo suma los traslados que llegan por `Cuenta destino`.

## Objetivos

| Celda | Fórmula (fila 2, copiar hacia abajo) |
|---|---|
| E2 Progreso | `=IF($A2="";"";IF(B2=0;0;C2/B2))` |
| F2 Meses restantes | `=IF($A2="";"";IF(D2=0;"";ROUNDUP(MAX(B2-C2;0)/D2;0)))` |

## Deudas

| Celda | Fórmula (fila 2, copiar hacia abajo) |
|---|---|
| F2 Intereses del mes | `=IF($A2="";"";C2*D2/12)` |
| G2 Meses restantes | `=IF(OR($A2="";E2=0);"";IFERROR(ROUNDUP(NPER(D2/12;-E2;C2);0);""))` |
| H2 Pagado | `=IF($A2="";"";IF(B2=0;0;1-C2/B2))` |
| M2 Orden avalancha | `=IF(OR($A2="";$C2<=0);"";COUNTIFS($D$2:$D;">"&$D2;$C$2:$C;">0")+1)` |
| N2 Orden bola de nieve | `=IF(OR($A2="";$C2<=0);"";COUNTIFS($C$2:$C;"<"&$C2;$C$2:$C;">0")+1)` |

## Fijos

| Celda | Fórmula (fila 2, copiar hacia abajo) |
|---|---|
| J2 Meses entre cobros | `=IF($A2="";"";SWITCH($F2;"Mensual";1;"Bimestral";2;"Trimestral";3;"Semestral";6;"Anual";12;1))` |
| K2 Próximo cobro | `=IF(OR($A2="";$G2="");"";IF($G2>=TODAY();$G2;EDATE($G2;$J2*ROUNDUP((12*(YEAR(TODAY())-YEAR($G2))+MONTH(TODAY())-MONTH($G2)+IF(DAY(TODAY())>DAY($G2);1;0))/$J2;0))))` |
| L2 Equivalente mensual | `=IF($A2="";"";IF($H2=TRUE;$E2/$J2;0))` |

`Próximo cobro` cuenta cuántos meses han pasado desde la fecha de referencia, lo redondea hacia arriba al siguiente múltiplo de la frecuencia y suma ese número de meses.

## Presupuesto

Fila 4, copiar hasta la 33. La fila 4 lee la fila 2 de Categorias.

| Celda | Fórmula |
|---|---|
| A1 | `="Presupuesto de "&TEXT(Ajustes!B5;"mmmm")&" "&Ajustes!B3` |
| A4 | `=IF(Categorias!A2="";"";Categorias!A2)` |
| B4 | `=IF($A4="";"";Categorias!B2)` |
| C4 | `=IF($A4="";"";Categorias!C2)` |
| D4 Real | `=IF($A4="";"";IF($B4="Ingreso";1;-1)*SUMIFS(Movimientos!$I:$I;Movimientos!$E:$E;$A4;Movimientos!$A:$A;">="&Ajustes!$B$5;Movimientos!$A:$A;"<="&Ajustes!$B$6))` |
| E4 Diferencia | `=IF($A4="";"";IF($B4="Ingreso";D4-C4;C4-D4))` |
| F4 % usado | `=IF($A4="";"";IF(C4=0;0;D4/C4))` |
| G4 Real del año | `=IF($A4="";"";IF($B4="Ingreso";1;-1)*SUMIFS(Movimientos!$I:$I;Movimientos!$E:$E;$A4;Movimientos!$A:$A;">="&DATE(Ajustes!$B$3;1;1);Movimientos!$A:$A;"<="&Ajustes!$B$6))` |
| H4 Previsión anual | `=IF($A4="";"";G4/Ajustes!$B$4*12)` |
| I4 Presupuesto anual | `=IF(OR($A4="";$C4="");"";$C4*12)` |
| J4 Margen anual | `=IF(OR($A4="";$I4="");"";IF($B4="Ingreso";H4-I4;I4-H4))` |

El signo se invierte en los gastos para que el «Real» salga en positivo. La diferencia es positiva cuando vas bien: ingresas más o gastas menos de lo previsto.

## Importar

Cada fórmula va solo en la fila 2 y rellena la columna entera.

| Celda | Fórmula |
|---|---|
| E2 Tipo sugerido | `=ARRAYFORMULA(IF(C2:C="";"";IF(C2:C>0;"Ingreso";"Gasto")))` |
| F2 Importe | `=ARRAYFORMULA(IF(C2:C="";"";ABS(C2:C)))` |
| G2 Categoría sugerida | `=MAP(B2:B;LAMBDA(c;IF(c="";"";IFERROR(INDEX(FILTER(Reglas!$B$2:$B;Reglas!$A$2:$A<>"";ISNUMBER(SEARCH(Reglas!$A$2:$A;c)));1);"Sin regla"))))` |
| H2 ¿Ya en Movimientos? | `=ARRAYFORMULA(IF(C2:C="";"";IF(COUNTIFS(Movimientos!$A$2:$A;A2:A;Movimientos!$G$2:$G;ABS(C2:C))>0;"Sí";"No")))` |

`SEARCH` no distingue mayúsculas; `FILTER` devuelve las reglas que encajan en su orden y `INDEX(…;1)` se queda con la primera.

## Resumen

| Celda | Fórmula |
|---|---|
| A1 | `="Resumen de "&TEXT(Ajustes!B5;"mmmm")&" "&Ajustes!B3` |
| B4:B8 Real | `=SUMIFS(Presupuesto!$D$4:$D$33;Presupuesto!$B$4:$B$33;$A4)` |
| C4:C8 Presupuesto | `=SUMIFS(Presupuesto!$C$4:$C$33;Presupuesto!$B$4:$B$33;$A4)` |
| D4:D8 Diferencia | `=IF($A4="Ingreso";B4-C4;C4-B4)` |
| B9 Saldo libre | `=B4-SUM(B5:B8)` (igual en C9; D9 `=B9-C9`) |
| B11 Tasa de ahorro real | `=IF(B4=0;0;(B7+B8)/B4)` |
| B12 Tasa objetivo | `=Ajustes!B7` |
| B15 Saldo en cuentas | `=SUM(Cuentas!D2:D)` |
| B16 Deudas pendientes | `=SUM(Deudas!C2:C)` |
| B17 Patrimonio neto | `=B15-B16` |
| B18 Fondo de emergencia | `=IF(B5+B6=0;0;SUMIFS(Cuentas!D2:D;Cuentas!B2:B;"Ahorro")/(B5+B6))` |
| B19 Fondo objetivo | `=Ajustes!B8` |
| B22 Fijos de gasto, equivalente mensual | `=SUMIFS(Fijos!L2:L;Fijos!B2:B;"Gasto")` |
| B23 Cuotas de deudas al mes | `=SUM(Deudas!E2:E)` |
| B24 Cuotas sobre ingresos del mes | `=IF(B4=0;0;B23/B4)` |

## Anual

| Celda | Fórmula |
|---|---|
| A1 | `="Año "&Ajustes!B3` |
| A4 | `=DATE(Ajustes!$B$3;1;1)` (formato `mmmm`) |
| A5:A15 | `=EDATE(A4;1)` |
| B4:F15 | `=IF(B$3="Ingreso";1;-1)*IFERROR(SUMPRODUCT(SUMIFS(Movimientos!$I$2:$I;Movimientos!$E$2:$E;FILTER(Categorias!$A$2:$A;Categorias!$B$2:$B=B$3);Movimientos!$A$2:$A;">="&$A4;Movimientos!$A$2:$A;"<"&EDATE($A4;1)));0)` |
| G4 Saldo libre | `=B4-SUM(C4:F4)` |
| H4 Tasa de ahorro | `=IF(B4=0;0;(E4+F4)/B4)` |
| B16:G16 Total | `=SUM(B4:B15)` |
| H16 | `=IF(B16=0;0;(E16+F16)/B16)` |

La fórmula de B4:F15 suma, para el mes de la fila, todos los movimientos cuyas categorías son del tipo de la cabecera de la columna.

## Formatos

- Importes: moneda en euros, negativos entre paréntesis.
- Porcentajes: `0,0%`.
- Fechas: `dd/mm/aaaa`.
