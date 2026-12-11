# Decisiones

## 2026-12-11: AFFiNE en lugar de Notion

Se prefiere una herramienta open source que pueda funcionar en local. AFFiNE ofrece documentos y tablas parecidos a Notion, con app de escritorio y opción de autoalojarlo.

## 2026-12-11: los datos se quedan en Google Sheets

Los movimientos se siguen apuntando en una hoja privada de Google Drive, que ya tiene fórmulas para presupuesto, resumen mensual, anual, patrimonio, objetivos y deudas.

## 2026-12-11: repositorio público y sin datos

El repo solo contiene la plantilla vacía de la hoja, la documentación y la gestión del proyecto. Para evitar fugas hay un `.gitignore` estricto y una comprobación automática (`scripts/comprobar_sin_datos.py`) que se ejecuta en cada push y pull request.

## 2026-12-11: AFFiNE en local, primero con la app de escritorio

La app de escritorio con espacio local no necesita cuenta ni servidor. Su límite es que el servidor MCP de AFFiNE no llega a espacios locales, así que Claude no puede escribir en él. Si eso se vuelve necesario, se monta AFFiNE autoalojado con Docker en el propio ordenador (ver `docs/affine.md`).

## 2026-12-11: web con el tema Rumbo Norte

Como en el resto de proyectos públicos, la documentación se publica en GitHub Pages con el tema del kit de marca de Rumbo Norte (mismo montaje que bishop-hq: `docs-site/`, Jekyll y GitHub Actions). La web solo publica las guías de una lista cerrada, sin hojas ni CSV.
