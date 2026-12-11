---
title: RN Finance
description: Plantilla y guías para llevar las finanzas personales con Google Sheets y AFFiNE en local. Sin datos.
---
<div class="hero">
  <img src="assets/brujula-oscuro.svg" alt="Brújula">
  <div>
    <span class="pill">Plantilla abierta · sin datos · v0.1</span>
    <h1>RN Finance</h1>
    <p class="lead">Un sistema sencillo para llevar tus finanzas personales: apuntas en una hoja de Google Sheets que solo ves tú, revisas el mes en AFFiNE en tu ordenador, y aquí tienes la plantilla y las guías.</p>
    <div class="flow" aria-label="Cómo fluyen los datos">
      <span>Movimientos</span><i>→</i><span>Hoja privada</span><i>→</i><span>Resumen</span><i>→</i><span>AFFiNE</span><i>→</i><span>Decidir</span>
    </div>
  </div>
</div>

<div class="cards">
  <a class="card" href="plantilla/estructura.html"><b>Estructura de la hoja</b><small>Las 9 pestañas, sus columnas, qué escribes tú y qué son fórmulas.</small></a>
  <a class="card" href="plantilla/formulas.html"><b>Fórmulas</b><small>Resumen, Presupuesto, Anual, cuentas, objetivos y deudas, listas para copiar.</small></a>
  <a class="card" href="docs/uso.html"><b>Cómo usarla</b><small>Primeros pasos, cómo apuntar gastos, ahorro e inversión, y la revisión mensual.</small></a>
  <a class="card" href="docs/affine.html"><b>AFFiNE en local</b><small>La app de escritorio con un espacio local y, si quieres, autoalojado con Docker.</small></a>
  <a class="card" href="docs/decisiones.html"><b>Decisiones</b><small>Por qué AFFiNE y no Notion, por qué los datos no están aquí.</small></a>
</div>

## Empezar

1. Crea una hoja nueva en Google Sheets con las pestañas de la [estructura](plantilla/estructura.html).
2. Pega las cabeceras de [`plantilla/cabeceras/`](https://github.com/littleGreen73/RN-FINANCE/tree/main/plantilla/cabeceras) y las categorías por defecto.
3. Copia las [fórmulas](plantilla/formulas.html) en las pestañas de cálculo.
4. Sigue la [guía de uso](docs/uso.html) y monta tu espacio de [AFFiNE](docs/affine.html).

## Qué tiene

- **Hoja de Google Sheets**: movimientos, cuentas, categorías con presupuesto, objetivos y deudas, más resumen del mes, presupuesto por categoría y vista anual calculados solos.
- **AFFiNE en local**: notas, objetivos y revisión mensual, sin nube.
- **Claude**: te ayuda a apuntar y a revisar leyendo tu hoja con el conector de Google Sheets.

## Reglas de la casa

- Este repositorio es público y **no guarda ningún dato financiero**: ni importes, ni cuentas, ni enlaces a la hoja.
- Una comprobación automática en cada cambio bloquea hojas de cálculo, importes e IBAN.
- Tus datos viven solo en tu hoja privada de Google Drive y en tu AFFiNE local.
