# Fórmulas de la hoja

Fórmulas tal cual en Google Sheets con configuración regional española (separador `;`). Con configuración en inglés, cambia `;` por `,`.

## Ajustes

| Celda | Fórmula |
|---|---|
| B5 | `=DATE(B3;B4;1)` |
| B6 | `=EOMONTH(B5;0)` |

## Cuentas

| Celda | Fórmula (fila 2, copiar hacia abajo) |
|---|---|
| D2 | `=IF($A2="";"";C2+SUMIFS(Movimientos!$E:$E;Movimientos!$B:$B;$A2))` |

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

## Presupuesto

Fila 4, copiar hasta la 33. La fila 4 lee la fila 2 de Categorias.

| Celda | Fórmula |
|---|---|
| A1 | `="Presupuesto de "&TEXT(Ajustes!B5;"mmmm")&" "&Ajustes!B3` |
| A4 | `=IF(Categorias!A2="";"";Categorias!A2)` |
| B4 | `=IF($A4="";"";Categorias!B2)` |
| C4 | `=IF($A4="";"";Categorias!C2)` |
| D4 Real | `=IF($A4="";"";IF($B4="Ingreso";1;-1)*SUMIFS(Movimientos!$E:$E;Movimientos!$C:$C;$A4;Movimientos!$A:$A;">="&Ajustes!$B$5;Movimientos!$A:$A;"<="&Ajustes!$B$6))` |
| E4 Diferencia | `=IF($A4="";"";IF($B4="Ingreso";D4-C4;C4-D4))` |
| F4 % usado | `=IF($A4="";"";IF(C4=0;0;D4/C4))` |

El signo se invierte en los gastos para que el «Real» salga en positivo. La diferencia es positiva cuando vas bien: ingresas más o gastas menos de lo previsto.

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

## Anual

| Celda | Fórmula |
|---|---|
| A1 | `="Año "&Ajustes!B3` |
| A4 | `=DATE(Ajustes!$B$3;1;1)` (formato `mmmm`) |
| A5:A15 | `=EDATE(A4;1)` |
| B4:F15 | `=IF(B$3="Ingreso";1;-1)*IFERROR(SUMPRODUCT(SUMIFS(Movimientos!$E$2:$E;Movimientos!$C$2:$C;FILTER(Categorias!$A$2:$A;Categorias!$B$2:$B=B$3);Movimientos!$A$2:$A;">="&$A4;Movimientos!$A$2:$A;"<"&EDATE($A4;1)));0)` |
| G4 Saldo libre | `=B4-SUM(C4:F4)` |
| H4 Tasa de ahorro | `=IF(B4=0;0;(E4+F4)/B4)` |
| B16:G16 Total | `=SUM(B4:B15)` |
| H16 | `=IF(B16=0;0;(E16+F16)/B16)` |

La fórmula de B4:F15 suma, para el mes de la fila, todos los movimientos cuyas categorías son del tipo de la cabecera de la columna.

## Formatos

- Importes: moneda en euros, negativos entre paréntesis.
- Porcentajes: `0,0%`.
- Fechas: `dd/mm/aaaa`.
