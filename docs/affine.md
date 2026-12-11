# AFFiNE en local

[AFFiNE](https://affine.pro) es una alternativa open source a Notion con documentos, tablas y pizarras. Aquí se usa **en local**, sin nube.

## Fase 1: app de escritorio con espacio local (recomendado para empezar)

1. Descarga la app de escritorio desde https://affine.pro/download (macOS, Windows o Linux).
2. Al abrirla, crea un espacio de trabajo **local** llamado «RN Finance». No hace falta cuenta: los datos quedan en tu ordenador.
3. Crea estas páginas:
   - **Inicio**: enlace a tu hoja de Google Drive (solo en tu AFFiNE, nunca en este repo) y a este repositorio.
   - **Revisión mensual**: una página por mes con saldo libre, tasa de ahorro, categorías pasadas de presupuesto y decisiones.
   - **Objetivos**: una tabla (base de datos de AFFiNE) con objetivo, importe, fecha y estado.
   - **Ideas y tareas**: lo que quieras mejorar del sistema; lo que afecte al repo, pásalo a un issue.
4. Haz copia de seguridad del espacio desde los ajustes de la app de vez en cuando.

Límite: Claude no puede leer ni escribir en un espacio local. El servidor MCP de la comunidad ([affine-mcp-server](https://github.com/DAWNCR0W/affine-mcp-server)) solo trabaja con espacios alojados en un servidor de AFFiNE. En esta fase, Claude te da el resumen del mes leyendo la hoja y tú lo pegas en AFFiNE.

## Pasar la hoja a AFFiNE

La hoja de Google Sheets sigue siendo el motor y AFFiNE es el panel y el diario. No conviene copiar todos los movimientos a AFFiNE: sus bases de datos tienen columnas de número, fecha, selección y casilla, pero aún no tienen fórmulas ni relaciones entre tablas (figuran como «próximamente» en su documentación). Los totales, el presupuesto y los saldos dejarían de calcularse.

Qué llevar a AFFiNE y cómo:

| En AFFiNE | Qué contiene | De dónde sale | Cada cuánto |
|---|---|---|---|
| Página «Revisión de (mes)» | Saldo libre, tasa de ahorro, categorías pasadas de presupuesto, patrimonio y las decisiones del mes | Pestaña Resumen y Presupuesto | Una vez al mes |
| Base «Objetivos» | Objetivo, importe, fecha, estado | Pestaña Objetivos | Al revisar el mes |
| Base «Fijos» | Concepto, importe, frecuencia, próximo cobro, activo | Pestaña Fijos | Al revisar el trimestre |
| Base «Deudas» | Deuda, tipo, saldo pendiente, cuota, orden de pago | Pestaña Deudas | Al revisar el mes |

Los movimientos se quedan solo en la hoja.

### Plantilla de la página de revisión

```
# Revisión de (mes y año)

## Números del mes
- Saldo libre:
- Tasa de ahorro (objetivo):
- Patrimonio neto y cambio frente al mes anterior:
- Fondo de emergencia (meses cubiertos):

## Presupuesto
- Categorías por encima del 100 %:
- Previsión anual frente a presupuesto anual:

## Deudas y objetivos
- Saldo pendiente total y deuda prioritaria:
- Avance de cada objetivo:

## Decisión del mes
- Qué cambio y por qué:
```

### Con la app de escritorio (fase 1)

Claude no puede escribir en un espacio local, así que el paso es manual pero corto:

1. Pide a Claude «prepárame la revisión de este mes para AFFiNE». Claude lee la hoja y te devuelve el texto de la página y las tablas en Markdown.
2. En AFFiNE, pega el texto en una página nueva. Para las tablas, pégalas en la página o usa *Importar → Markdown*; después puedes convertir una tabla en base de datos para filtrarla y agruparla.
3. Revisa los números y añade tus notas.

### Con AFFiNE autoalojado (fase 2)

Con el servidor en tu ordenador y el MCP conectado (ver la fase 2, más abajo), Claude puede hacer el paso entero: lee la hoja con el conector de Google Sheets, crea la página de revisión del mes y actualiza las filas de las bases de Objetivos, Fijos y Deudas en AFFiNE. Se puede dejar como una tarea programada a principio de mes.

## Fase 2 (opcional): AFFiNE autoalojado en tu ordenador

Solo si quieres que Claude escriba en AFFiNE por ti. Sigue siendo local: el servidor corre en tu máquina, en `localhost`.

1. Instala Docker Desktop (o Docker Engine en Linux).
2. Sigue la guía oficial de autoalojamiento (https://docs.affine.pro/self-host-affine) para descargar el `docker-compose.yml` y el fichero `.env` de la última versión, en una carpeta fuera de este repo (por ejemplo `~/affine`). El compose está en `https://github.com/toeverything/affine/releases/latest/download/docker-compose.yml`.
3. Revisa `.env` (rutas de datos, contraseña de la base de datos) y arranca con `docker compose up -d`.
4. Abre http://localhost:3010, crea tu usuario administrador y un espacio «RN Finance». Si ya tenías el espacio local, puedes exportarlo e importarlo.
5. Conecta Claude Code con el MCP:
   ```bash
   npm install -g affine-mcp-server
   AFFINE_ALLOW_INSECURE_HTTP=true affine-mcp login   # URL http://localhost:3010
   affine-mcp doctor
   ```
   y añade el servidor `affine` (comando `affine-mcp`) a la configuración MCP de Claude Code.

El puerto 3010 es el habitual; compruébalo en la guía oficial porque puede cambiar entre versiones.

Nada de la carpeta `~/affine` ni las credenciales del MCP debe acabar en este repositorio.
