# Dashboard

## Idea

La hoja de Google Sheets es el motor: ahí se apuntan los movimientos y las fórmulas calculan resumen, presupuesto, anual, saldos, objetivos y deudas. El dashboard es una capa **solo visual** encima, con el kit de tema Graphite Data que usan el resto de aplicaciones (Software Factory, Madre CG).

```
Hoja de Google Sheets ──(API de Sheets, solo lectura)──> exportar.py ──> datos/finanzas.json ──> web local
                                                                              │
                                                                              └──> /api/resumen ──> centro de mando
```

## Por qué así

- **Un JSON en medio** (contrato `rn-finance/dashboard@1`, definido en `dashboard/rnfin/esquema.py`). La web no sabe de dónde vienen los datos: hoy de la hoja o de datos inventados, mañana de otra fuente. Cambiar la fuente no toca la web.
- **Se leen las pestañas ya calculadas** (Resumen, Presupuesto, Anual, Cuentas…). No se duplican las fórmulas en Python: si cambias una fórmula en la hoja, el dashboard la refleja.
- **Python sin dependencias para servir** y gráficos en SVG hechos a mano: nada que instalar para verlo y nada que se rompa con una actualización de una librería de gráficos.
- **Datos solo en local**: `datos/` y `config.local.json` no se suben; el servidor escucha solo en `127.0.0.1`.

## Vistas

| Vista | Qué enseña | Pestañas que lee |
|---|---|---|
| Resumen | Ingresos, gastos, saldo libre, tasa de ahorro, patrimonio, fondo de emergencia; ingresos y gastos por mes; gasto por categoría con su presupuesto; tasa de ahorro por mes; próximos cargos | Resumen, Anual, Presupuesto, Fijos |
| Presupuesto | Real contra presupuesto del mes, % usado y previsión anual | Presupuesto |
| Patrimonio | Cuentas, deudas en orden avalancha y objetivos | Cuentas, Deudas, Objetivos |
| Fijos | Recibos y suscripciones, próximo cobro y coste al mes | Fijos |
| Movimientos | Últimos movimientos con filtro y búsqueda | Movimientos |

## Fases

1. **Prototipo con datos inventados** (hecho): web, contrato, servidor local, lector de la hoja.
2. **Conectarlo a la hoja real**: autorización con tu cuenta de Google en el navegador (OAuth de escritorio, solo lectura), token guardado en `~/.config/rn-finance/`, `exportar` programado.
3. **Apuntar gastos desde el dashboard**: un formulario que hace `POST /api/movimientos` al servidor local y este añade **una fila a Movimientos** de la hoja (pidiendo entonces permiso de escritura, `spreadsheets`, en vez del de solo lectura). La hoja sigue siendo la fuente de verdad: el dashboard no guarda nada propio. Se validan tipo, cuenta y categoría contra sus pestañas y nunca se escribe en columnas de fórmula.
4. **Panel en el centro de mando**: el centro de mando lee `panel.json` (nombre, icono, URL, rutas de la API) y muestra una tarjeta con `/api/resumen`, igual que hace con la Software Factory. Al pulsarla abre el dashboard completo.
5. **Movimientos del banco**: lo que traiga bank-mcp / Enable Banking se escribe en la pestaña **Importar** de la hoja, no en el dashboard. Así las reglas y el «¿Ya en Movimientos?» siguen funcionando y el dashboard no cambia.
