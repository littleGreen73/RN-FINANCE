# Instrucciones para Claude

## Regla número uno: sin datos

Este repositorio es **público**. Nunca escribas en él:

- importes, saldos, nombres de bancos, números de cuenta ni movimientos reales;
- el enlace, el identificador ni el nombre exacto de la hoja privada del usuario;
- exportaciones de la hoja (`.xlsx`, `.ods`, `.csv` con filas), capturas con cifras ni credenciales.

Si una tarea pide guardar datos aquí, para y avisa. Los datos viven solo en la hoja privada de Google Drive.

## Qué hay aquí

- `plantilla/`: estructura vacía de la hoja (pestañas, columnas, fórmulas, categorías por defecto).
- `docs/`: guía de uso, montaje de AFFiNE y registro de decisiones.
- `docs-site/`: web de GitHub Pages con el tema Rumbo Norte. Solo publica las guías listadas en `docs-site/build.mjs`.
- `.github/workflows/sin-datos.yml`: comprobación que falla si alguien sube datos.

## Cómo ayudar con las finanzas

- Para apuntar o consultar, usa el conector de Google Sheets sobre la hoja privada del usuario, nunca este repo.
- Reglas de la hoja (ver `docs/uso.md`): ingresos en positivo y gastos en negativo; un ahorro o una inversión son dos filas (salida con categoría «Aportación a ahorro» o «Aportación a inversión» y entrada con «Transferencia entre cuentas»); usa solo categorías y cuentas que existan en sus pestañas.
- Las pestañas Resumen, Presupuesto y Anual son fórmulas: no se escriben a mano.
- AFFiNE se usa en local con la app de escritorio. El servidor MCP de AFFiNE no llega a espacios locales, así que no intentes escribir en AFFiNE salvo que el usuario haya montado AFFiNE autoalojado (ver `docs/affine.md`).

## Cambios en el repo

- Escribe en español.
- Antes de cada commit, ejecuta `python3 scripts/comprobar_sin_datos.py`.
