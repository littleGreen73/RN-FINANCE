// Pruebas del montaje de la web de documentación: node --test docs-site/build.test.js
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const cargar = () => import('./build.mjs');
const RAIZ = path.resolve(__dirname, '..');

test('todas las guías publicadas existen', async () => {
  const { GUIDES } = await cargar();
  for (const g of GUIDES) assert.ok(fs.existsSync(path.join(RAIZ, g)), 'falta ' + g);
});

test('el título sale del primer encabezado', async () => {
  const { titleOf } = await cargar();
  assert.equal(titleOf('texto\n# Guía de uso\n## Otro', 'x'), 'Guía de uso');
  assert.equal(titleOf('sin encabezado', 'respaldo'), 'respaldo');
});

test('cada guía queda protegida de Liquid y con su origen', async () => {
  const { wrapGuide } = await cargar();
  const out = wrapGuide('﻿# Hola\r\n{{ no es liquid }}\r\n', 'docs/HOLA.md');
  assert.match(out, /^---\ntitle: "Hola"\nsource_path: "docs\/HOLA.md"\n---\n\{% raw %\}\n# Hola\n\{\{ no es liquid \}\}\n\{% endraw %\}\n$/);
  assert.throws(() => wrapGuide('{% endraw %}', 'x.md'));
});

test('el montaje copia diseño y guías, y nada más del repositorio', async () => {
  const { build, GUIDES } = await cargar();
  const destino = fs.mkdtempSync(path.join(os.tmpdir(), 'web-'));
  build(destino);
  for (const f of ['_config.yml', '_layouts/default.html', 'assets/site.css', 'assets/brujula-oscuro.svg', 'assets/icono.svg', 'index.md', ...GUIDES]) {
    assert.ok(fs.existsSync(path.join(destino, f)), 'falta ' + f);
  }
  for (const f of ['build.mjs', 'build.test.js', 'scripts', 'plantilla/cabeceras', '.github']) {
    assert.ok(!fs.existsSync(path.join(destino, f)), 'no debería estar ' + f);
  }
  const hojas = [];
  const recorrer = d => fs.readdirSync(d, { withFileTypes: true }).forEach(e => {
    const p = path.join(d, e.name);
    if (e.isDirectory()) recorrer(p); else if (/\.(xlsx?|xlsm|ods|csv|numbers)$/i.test(e.name)) hojas.push(p);
  });
  recorrer(destino);
  assert.deepEqual(hojas, [], 'la web no puede llevar hojas de cálculo ni CSV');
  fs.rmSync(destino, { recursive: true, force: true });
});

test('no se puede montar encima del repositorio', async () => {
  const { build } = await cargar();
  assert.throws(() => build(RAIZ));
});
