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

El dashboard entra en tu hoja **con tu propia cuenta de Google** y **solo para leer**. La primera vez se abre el navegador, eliges tu cuenta y aceptas; después ya no vuelve a preguntar.

### Una sola vez: crear tu «llave» en Google Cloud (unos 10 minutos)

Google exige que cada programa que lee tus hojas tenga una llave propia. Es gratis.

1. Entra en https://console.cloud.google.com con tu cuenta de Google y crea un proyecto nuevo (arriba, selector de proyectos → **Proyecto nuevo**). Llámalo, por ejemplo, `rn-finance`.
2. Activa la API de hojas: busca **Google Sheets API** en la barra de arriba y pulsa **Habilitar**.
3. Ve a **Google Auth Platform** (o «Pantalla de consentimiento de OAuth») y pulsa **Comenzar**:
   - Nombre de la aplicación: `RN Finance`; correo de asistencia: el tuyo.
   - Público: **Externo**.
   - Datos de contacto: tu correo. Acepta y crea.
4. En **Público** (Audience), pulsa **Publicar aplicación** y confirma. Así el permiso no caduca a los 7 días. Sigue siendo una app solo tuya: nadie más puede usarla sin tu llave.
5. En **Clientes**, pulsa **Crear cliente** → tipo de aplicación **App de escritorio** → nombre `dashboard` → **Crear**.
6. Pulsa **Descargar JSON**. Guarda ese fichero como `~/.config/rn-finance/cliente-oauth.json` (crea la carpeta si no existe). **No lo metas en el repo.**

### En tu ordenador

```bash
cd dashboard
pip install -r requirements.txt
cp config.example.json config.local.json   # y pega el id de tu hoja en "id_hoja"
python3 finanzas.py exportar               # se abre el navegador: elige tu cuenta y acepta
python3 finanzas.py servir
```

El id de la hoja es la parte larga de su enlace, entre `/d/` y `/edit`.

En el navegador verás un aviso de «Google no ha verificado esta aplicación»: es normal, porque la app es tuya. Pulsa **Avanzado → Ir a RN Finance** y acepta el permiso de **ver tus hojas de cálculo** (solo lectura).

Para refrescar los datos, vuelve a ejecutar `exportar` (sin navegador a partir de la segunda vez).

### Si dejaste la app «en prueba»

En modo prueba Google caduca el permiso a los 7 días. No se rompe nada: el siguiente `exportar` vuelve a abrir el navegador para que aceptes otra vez. Para que no pase, publica la app (paso 4).

### Quitar el permiso

`python3 finanzas.py desconectar` borra el token de tu ordenador. Para retirarlo también en Google: https://myaccount.google.com/permissions → RN Finance → Quitar acceso.

## Qué nunca se sube

`datos/` (el JSON con tus cifras) y `config.local.json` están en `.gitignore`. La llave (`cliente-oauth.json`) y el permiso (`token.json`) viven en `~/.config/rn-finance/`, fuera del repo. La comprobación `scripts/comprobar_sin_datos.py` falla si se cuela algo con pinta de importe o un enlace a la hoja.

## Piezas

| Fichero | Qué hace |
|---|---|
| `finanzas.py` | Órdenes `ejemplo`, `exportar`, `servir` y `demo` |
| `rnfin/esquema.py` | Contrato del JSON (`rn-finance/dashboard@1`), validación y resumen corto |
| `rnfin/hoja.py` | Pide permiso con tu cuenta de Google (OAuth, solo lectura), lee la hoja y la pasa al contrato |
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
