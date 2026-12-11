# RN Finance

Plantilla y documentación para llevar las finanzas personales con una hoja de **Google Sheets** y un espacio de **AFFiNE** en local.

Web: https://littlegreen73.github.io/RN-FINANCE/

> Este repositorio es público y **no contiene ningún dato financiero**. Los movimientos se apuntan en una hoja privada de Google Drive. Aquí solo vive la estructura de esa hoja, la documentación y la gestión del proyecto.

## Cómo funciona

| Pieza | Qué hace | Dónde vive |
|---|---|---|
| Hoja de Google Sheets | Guarda los movimientos, cuentas, presupuesto, objetivos y deudas, y calcula los resúmenes | Tu Google Drive (privada) |
| Dashboard ([`dashboard/`](dashboard/)) | Gráficos y resumen de la hoja, solo lectura, con el kit Graphite Data | Tu ordenador |
| AFFiNE (app de escritorio, espacio local) | Notas y revisión mensual (descartado como panel, ver decisiones) | Tu ordenador |
| Este repo | Plantilla vacía, documentación, hoja de ruta | GitHub (público) |
| Claude | Lee la hoja con el conector de Google Sheets y te ayuda a apuntar y revisar | Tu cuenta de Claude |

## Empezar

1. Crea una hoja nueva en Google Sheets siguiendo [`plantilla/estructura.md`](plantilla/estructura.md) y las fórmulas de [`plantilla/formulas.md`](plantilla/formulas.md). Las cabeceras de cada pestaña están en [`plantilla/cabeceras/`](plantilla/cabeceras/) y las categorías por defecto en [`plantilla/categorias.csv`](plantilla/categorias.csv).
2. Lee [`docs/uso.md`](docs/uso.md) para saber cómo apuntar movimientos, traslados, ahorro, fijos y deudas.
3. Monta tu espacio de AFFiNE con [`docs/affine.md`](docs/affine.md).

## Hoja de ruta

- [x] Plan y decisiones iniciales ([`docs/decisiones.md`](docs/decisiones.md))
- [x] Plantilla de la hoja documentada
- [x] Comprobación automática que impide subir datos
- [x] Web en GitHub Pages con el tema Rumbo Norte
- [x] Tipo de movimiento y traslados en una fila, pestaña Fijos y más datos de deudas
- [x] Importar el extracto del banco con reglas de categoría
- [x] Previsión anual al ritmo del año en Presupuesto
- [x] Columnas opcionales «Pagado por» y «Método de pago»
- [x] Rutina de revisión mensual documentada
- [x] Prototipo del dashboard con datos inventados ([`docs/dashboard.md`](docs/dashboard.md))
- [ ] Dashboard conectado a la hoja real
- [ ] Apuntar gastos desde el dashboard
- [ ] Panel de finanzas en el centro de mando
- [ ] Espacio local de AFFiNE con páginas de Resumen, Objetivos y Revisión mensual
- [ ] Revisión mensual automática con Claude leyendo la hoja
- [ ] Opcional: AFFiNE autoalojado con Docker en local y conexión MCP para que Claude escriba en AFFiNE

Las tareas abiertas están en los issues del repositorio.

## Licencia

[MIT](LICENSE)
