# Dashboard de finanzas

Web local, **solo visual**, que pinta la hoja de Google Sheets con el kit de tema **Graphite Data**. La hoja sigue siendo el motor: ahí se apunta y se calcula todo. El dashboard solo lee.

Diseño, contrato de datos y fases: [`docs/dashboard.md`](../docs/dashboard.md).

## Probarlo con datos inventados

Solo necesita Python 3.10 o superior, sin instalar nada.

```bash
cd dashboard
python3 finanzas.py ejemplo     # crea datos/finanzas.json con cifras inventadas
python3 finanzas.py servir      # abre http://127.0.0.1:8765
```

`python3 finanzas.py demo demo.html` genera un único HTML con datos inventados para enseñarlo sin servidor.

## Conectarlo a tu hoja

1. En Google Cloud, crea un proyecto, activa la **Google Sheets API** y crea una **cuenta de servicio**. Descarga su clave JSON y guárdala **fuera del repo**, por ejemplo en `~/.config/rn-finance/cuenta-servicio.json`.
2. Comparte tu hoja con el correo de la cuenta de servicio en modo **lector**.
3. `pip install google-auth requests`
4. Copia `config.example.json` como `config.local.json` y pon el id de tu hoja y la ruta de la clave.
5. `python3 finanzas.py exportar` y después `python3 finanzas.py servir`.

Vuelve a ejecutar `exportar` cuando quieras refrescar (o prográmalo con cron o launchd).

## Qué nunca se sube

`datos/` (el JSON con tus cifras) y `config.local.json` están en `.gitignore`. La comprobación `scripts/comprobar_sin_datos.py` falla si se cuela algo con pinta de importe o un enlace a la hoja.

## Piezas

| Fichero | Qué hace |
|---|---|
| `finanzas.py` | Órdenes `ejemplo`, `exportar`, `servir` y `demo` |
| `rnfin/esquema.py` | Contrato del JSON (`rn-finance/dashboard@1`), validación y resumen corto |
| `rnfin/hoja.py` | Lee la hoja con la API de Sheets (solo lectura) y la pasa al contrato |
| `rnfin/ejemplo.py` | Genera datos inventados con las mismas reglas que las fórmulas de la hoja |
| `static/` | La web: `index.html`, `app.js` (gráficos SVG sin dependencias), `app.css` y el kit en `static/kit/` |
| `static/panel.json` | Ficha del panel para el centro de mando |
| `test_dashboard.py` | Pruebas: `python3 -m unittest discover dashboard` |

## API local

| Ruta | Devuelve |
|---|---|
| `GET /api/finanzas` | El JSON completo |
| `GET /api/resumen` | Cifras clave del mes, para una tarjeta en otro panel |
| `GET /panel.json` | Ficha del panel |
| `POST /api/movimientos` | 501 por ahora (fase 2) |

El servidor escucha solo en `127.0.0.1`.
