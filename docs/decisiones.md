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

## 2026-12-11: tipo de movimiento, fijos y más datos de deudas

Ideas recogidas del antiguo sistema de Notion y de Actual Budget y Firefly III:

- Movimientos lleva `Tipo` (Gasto, Ingreso, Traslado) y el importe va siempre en positivo. Un traslado entre cuentas es una sola fila con `Cuenta destino`, en lugar de dos filas. Las fórmulas suman una columna calculada con el signo.
- Nueva pestaña Fijos para recibos y suscripciones, con próximo cobro y equivalente mensual, y casilla `Recurrente` en Movimientos.
- Deudas añade tipo, entidad, día de pago, fecha de fin y el orden por los métodos avalancha y bola de nieve.

Y en una segunda tanda:

- Pestañas Importar y Reglas: se pega el extracto del banco y la hoja sugiere tipo y categoría y avisa de lo ya apuntado. Se queda en fórmulas, sin scripts ni conexión al banco.
- Presupuesto con real del año, previsión anual al ritmo de los meses que van, presupuesto anual y margen.
- Columnas opcionales `Método de pago` y `Pagado por` en Movimientos.
- Rutina de revisión mensual de 15 minutos en `docs/uso.md` y plantilla de la página de revisión en `docs/affine.md`.

## 2026-12-11: dashboard propio en lugar de AFFiNE

AFFiNE se descarta como capa visual. Se monta un dashboard local con Python, JSON y HTML y el kit de tema Graphite Data, igual que el resto de aplicaciones. La hoja sigue siendo el motor y el dashboard solo lee las pestañas ya calculadas a través de un JSON con contrato propio. Apuntar gastos desde el dashboard (fase 3) escribirá en la hoja, nunca en un almacén aparte. Detalle en [`dashboard.md`](dashboard.md).
