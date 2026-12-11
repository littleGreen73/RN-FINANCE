# Instrucciones para Claude

## Regla número uno: sin datos

Este repositorio es **público**. Nunca escribas en él:

- importes, saldos, nombres de bancos, números de cuenta ni movimientos reales;
- el enlace, el identificador ni el nombre exacto de la hoja privada del usuario;
- exportaciones de la hoja (`.xlsx`, `.ods`, `.csv` con filas), capturas con cifras ni credenciales.

Si una tarea pide guardar datos aquí, para y avisa. Los datos viven solo en la hoja privada de Google Drive.

## Qué hay aquí

- `plantilla/`: estructura vacía de la hoja (pestañas, columnas, fórmulas, categorías por defecto).
- `docs/`: guía de uso, dashboard, montaje de AFFiNE y registro de decisiones.
- `dashboard/`: web local solo visual que lee la hoja (Python, JSON y HTML, kit Graphite Data). Sus datos (`dashboard/datos/`) y `config.local.json` nunca se suben; para probar usa `python3 dashboard/finanzas.py ejemplo`.
- `docs-site/`: web de GitHub Pages con el tema Rumbo Norte. Solo publica las guías listadas en `docs-site/build.mjs`.
- `.github/workflows/sin-datos.yml`: comprobación que falla si alguien sube datos.

## Cómo ayudar con las finanzas

- Para apuntar o consultar, usa el conector de Google Sheets sobre la hoja privada del usuario, nunca este repo.
- Reglas de la hoja (ver `docs/uso.md`): cada movimiento lleva `Tipo` (Gasto, Ingreso o Traslado) y el importe siempre en positivo; un ahorro, una inversión o un pago de tarjeta es una sola fila de tipo Traslado con `Cuenta destino` (categoría «Aportación a ahorro», «Aportación a inversión» o «Transferencia entre cuentas»); usa solo categorías y cuentas que existan en sus pestañas.
- No escribas en la columna I de Movimientos (`Importe con signo`) ni en las columnas E a H de Importar: son fórmulas que rellenan toda la columna.
- Para pasar un extracto: el usuario lo pega en Importar; pasa a Movimientos solo las filas con «¿Ya en Movimientos?» = «No», usando el tipo, importe y categoría sugeridos (corrige a Traslado los movimientos entre sus cuentas), y no borres Importar sin que te lo pida.
- Revisión mensual: sigue los pasos de `docs/uso.md` y la plantilla de página de `docs/affine.md`.
- Las pestañas Resumen, Presupuesto y Anual son fórmulas: no se escriben a mano. En Fijos y Deudas solo se escriben las columnas de datos (azules).
- AFFiNE se usa en local con la app de escritorio. El servidor MCP de AFFiNE no llega a espacios locales, así que no intentes escribir en AFFiNE salvo que el usuario haya montado AFFiNE autoalojado (ver `docs/affine.md`).

## Cambios en el repo

- Escribe en español.
- Antes de cada commit, ejecuta `python3 scripts/comprobar_sin_datos.py`.
