// RN Finance · dashboard solo visual. Lee el JSON del contrato rn-finance/dashboard@1
// (window.RN_DATOS en la demo, o /api/finanzas con el servidor local) y lo pinta.
(() => {
  'use strict';

  const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto',
    'septiembre', 'octubre', 'noviembre', 'diciembre'];
  const MES_CORTO = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
  const eur = new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0, useGrouping: 'always' });
  const eur2 = new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR', useGrouping: 'always' });
  const pct = new Intl.NumberFormat('es-ES', { style: 'percent', maximumFractionDigits: 1 });
  const $ = (s, r = document) => r.querySelector(s);
  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fecha = iso => iso ? new Date(iso + 'T00:00:00').toLocaleDateString('es-ES', { day: 'numeric', month: 'short' }) : '';
  const signo = (v, f = eur) => `<span class="${v >= 0 ? 'pos' : 'neg'}">${v > 0 ? '+' : ''}${f.format(v)}</span>`;

  let D = null;
  let vista = 'resumen';

  // ---------- tema ----------
  const raiz = document.documentElement;
  try { const t = localStorage.getItem('rnfin-tema'); if (t) raiz.dataset.theme = t; } catch (_) { /* sin almacenamiento */ }
  if (raiz.dataset.theme !== 'light' && raiz.dataset.theme !== 'dark') raiz.dataset.theme = 'dark';
  $('#tema').addEventListener('click', () => {
    raiz.dataset.theme = raiz.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('rnfin-tema', raiz.dataset.theme); } catch (_) { /* sin almacenamiento */ }
  });

  // ---------- tooltip ----------
  const tip = $('#tip');
  document.addEventListener('mousemove', e => {
    const el = e.target.closest('[data-tip]');
    if (!el) { tip.hidden = true; return; }
    tip.innerHTML = el.getAttribute('data-tip');
    tip.hidden = false;
    const w = tip.offsetWidth, h = tip.offsetHeight;
    let x = e.clientX + 14, y = e.clientY + 14;
    if (x + w > innerWidth - 8) x = e.clientX - w - 14;
    if (y + h > innerHeight - 8) y = e.clientY - h - 14;
    tip.style.left = x + 'px'; tip.style.top = y + 'px';
  });

  // ---------- utilidades de gráficos (SVG a mano, sin dependencias) ----------
  function escala(max) {
    if (max <= 0) return { max: 1, pasos: [0, 1] };
    const bruto = max / 4, mag = Math.pow(10, Math.floor(Math.log10(bruto)));
    const paso = [1, 2, 2.5, 5, 10].map(m => m * mag).find(p => p >= bruto);
    const tope = Math.ceil(max / paso) * paso;
    const pasos = [];
    for (let v = 0; v <= tope + 1e-9; v += paso) pasos.push(v);
    return { max: tope, pasos };
  }
  const k = v => Math.abs(v) >= 1000 ? (v / 1000).toLocaleString('es-ES', { maximumFractionDigits: 1 }) + ' k' : v.toLocaleString('es-ES');

  // Barras verticales agrupadas: categorias = etiquetas eje X, series = [{nombre, color, valores}]
  function barrasAgrupadas({ categorias, series, alto = 240, objetivo = null, formato = eur, ejeFmt = k, vacios = [] }) {
    const W = 720, H = alto, m = { t: 12, r: 8, b: 24, l: 44 };
    const iw = W - m.l - m.r, ih = H - m.t - m.b;
    const max = Math.max(objetivo ?? 0, ...series.flatMap(s => s.valores.map(v => v ?? 0)));
    const sc = escala(max);
    const y = v => m.t + ih - (Math.max(v, 0) / sc.max) * ih;
    const banda = iw / categorias.length, gap = 2;
    const anchoGrupo = Math.min(banda * 0.72, 18 * series.length + gap * (series.length - 1));
    const bw = (anchoGrupo - gap * (series.length - 1)) / series.length;
    let s = `<svg class="graf" viewBox="0 0 ${W} ${H}" role="img">`;
    sc.pasos.forEach(p => {
      s += `<line class="${p === 0 ? 'base' : 'grid'}" x1="${m.l}" x2="${W - m.r}" y1="${y(p)}" y2="${y(p)}"/>`;
      s += `<text x="${m.l - 6}" y="${y(p) + 4}" text-anchor="end">${ejeFmt(p)}</text>`;
    });
    categorias.forEach((c, i) => {
      const x0 = m.l + banda * i + (banda - anchoGrupo) / 2;
      s += `<text x="${m.l + banda * i + banda / 2}" y="${H - 6}" text-anchor="middle">${esc(c)}</text>`;
      if (vacios.includes(i)) return;
      series.forEach((se, j) => {
        const v = se.valores[i] ?? 0, x = x0 + j * (bw + gap), yy = y(v), h = m.t + ih - yy;
        if (h > 0.5) s += `<path d="${barra(x, yy, bw, h)}" fill="${se.color}"/>`;
      });
      const filas = series.map(se => `<div><i style="display:inline-block;width:8px;height:8px;border-radius:2px;background:${se.color};margin-right:6px"></i>${esc(se.nombre)}: ${formato.format(se.valores[i] ?? 0)}</div>`).join('');
      s += `<rect class="hit" x="${m.l + banda * i}" y="${m.t}" width="${banda}" height="${ih}" data-tip="${esc(`<b>${esc(c)}</b>${filas}`)}"/>`;
    });
    if (objetivo != null) s += `<line class="marca-obj" x1="${m.l}" x2="${W - m.r}" y1="${y(objetivo)}" y2="${y(objetivo)}"/>`;
    return s + '</svg>';
  }
  // Barra con las esquinas superiores redondeadas (4px) y apoyada en la base.
  function barra(x, y, w, h) {
    const r = Math.min(4, w / 2, h);
    return `M${x} ${y + h}V${y + r}Q${x} ${y} ${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h}Z`;
  }

  // Barras horizontales con marca de referencia opcional (presupuesto).
  function barrasH(items, { color = 'var(--s1)', formato = eur, alto = 28, W = 420, et = 140 } = {}) {
    const valW = 72, iw = W - et - valW - 8;
    const max = Math.max(...items.map(i => Math.max(i.valor, i.ref ?? 0)), 1);
    const H = items.length * alto;
    let s = `<svg class="graf" viewBox="0 0 ${W} ${H}" role="img">`;
    items.forEach((it, i) => {
      const y = i * alto, bw = Math.max(0, it.valor / max * iw), bh = 12, by = y + (alto - bh) / 2;
      s += `<text x="${et - 8}" y="${y + alto / 2 + 4}" text-anchor="end" style="fill:var(--text)">${esc(it.nombre)}</text>`;
      s += `<rect x="${et}" y="${by}" width="${iw}" height="${bh}" rx="4" fill="var(--track)"/>`;
      if (bw > 0.5) s += `<rect x="${et}" y="${by}" width="${bw}" height="${bh}" rx="4" fill="${it.color || color}"/>`;
      if (it.ref) s += `<line x1="${et + it.ref / max * iw}" x2="${et + it.ref / max * iw}" y1="${by - 4}" y2="${by + bh + 4}" stroke="var(--text)" stroke-width="2"/>`;
      s += `<text class="valor" x="${W - 2}" y="${y + alto / 2 + 4}" text-anchor="end">${formato.format(it.valor)}${it.marca || ''}</text>`;
      s += `<rect class="hit" x="0" y="${y}" width="${W}" height="${alto}" data-tip="${esc(it.tip || `<b>${esc(it.nombre)}</b>${formato.format(it.valor)}`)}"/>`;
    });
    return s + '</svg>';
  }

  function anillo(valor, { tam = 72, texto = pct.format(valor), color = 'var(--accent)' } = {}) {
    const r = tam / 2 - 6, c = 2 * Math.PI * r, v = Math.max(0, Math.min(valor, 1));
    return `<svg class="ring" width="${tam}" height="${tam}" viewBox="0 0 ${tam} ${tam}" aria-label="${esc(texto)}">
      <circle class="track" cx="${tam / 2}" cy="${tam / 2}" r="${r}"/>
      <circle class="bar" cx="${tam / 2}" cy="${tam / 2}" r="${r}" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - v)}" style="stroke:${color}"/>
      <text x="${tam / 2}" y="${tam / 2}" style="font-size:${tam / 5.6}px">${esc(texto)}</text></svg>`;
  }

  function usoBarra(uso, tipo) {
    const gasto = tipo.startsWith('Gasto');
    const cls = gasto && uso > 1 ? 'pasado' : tipo === 'Gasto variable' && uso > 0.85 ? 'alto' : '';
    const ancho = Math.min(uso, 1.25) / 1.25 * 100;
    return `<div class="uso-wrap"><div class="uso" style="flex:1"><span class="${cls}" style="width:${ancho}%"></span><em style="left:${100 / 1.25}%"></em></div><span class="pct small">${pct.format(uso)}</span></div>`;
  }
  const estadoUso = (uso, tipo) => {
    if (tipo === 'Ahorro' || tipo === 'Inversión' || tipo === 'Ingreso') return uso >= 1 ? '<span class="chip ok">✓ Cumplido</span>' : '<span class="chip">Pendiente</span>';
    if (uso > 1) return '<span class="chip bad">▲ Pasado</span>';
    return uso > 0.85 && tipo === 'Gasto variable' ? '<span class="chip warn">● Cerca</span>' : '<span class="chip ok">✓ Bien</span>';
  };

  // ---------- vistas ----------
  const tipoDe = n => D.resumen.tipos.find(t => t.tipo === n) || { real: 0, presupuesto: 0, diferencia: 0 };

  function vResumen() {
    const r = D.resumen, ing = tipoDe('Ingreso');
    const gasto = tipoDe('Gasto fijo').real + tipoDe('Gasto variable').real;
    const gastoPres = tipoDe('Gasto fijo').presupuesto + tipoDe('Gasto variable').presupuesto;
    const obj = D.ajustes.objetivo_ahorro, fondoObj = D.ajustes.fondo_meses_objetivo;
    const mesAct = D.periodo.mes;
    const kpis = `<div class="kpis">
      <div class="card kpi-card"><div class="label">Ingresos del mes</div><div class="kpi">${eur.format(ing.real)}</div><div class="sub">Presupuesto ${eur.format(ing.presupuesto)} · ${signo(ing.diferencia)}</div></div>
      <div class="card kpi-card"><div class="label">Gastos del mes</div><div class="kpi">${eur.format(gasto)}</div><div class="sub">Presupuesto ${eur.format(gastoPres)} · ${signo(gastoPres - gasto)}</div></div>
      <div class="card kpi-card ${r.saldo_libre.real < 0 ? 'alert' : ''}"><div class="label">Saldo libre</div><div class="kpi">${eur.format(r.saldo_libre.real)}</div><div class="sub">Tras gastos, ahorro e inversión</div></div>
      <div class="card kpi-card"><div class="kpi-fila"><div><div class="label">Tasa de ahorro</div><div class="sub">Objetivo ${pct.format(obj)}</div>
        <div class="sub">${r.tasa_ahorro >= obj ? '<span class="chip ok">✓ En objetivo</span>' : '<span class="chip warn">● Por debajo</span>'}</div></div>${anillo(r.tasa_ahorro / Math.max(obj, 0.0001) >= 1 ? 1 : r.tasa_ahorro / Math.max(obj, 0.0001), { texto: pct.format(r.tasa_ahorro) })}</div></div>
      <div class="card kpi-card"><div class="label">Patrimonio neto</div><div class="kpi">${eur.format(r.patrimonio)}</div><div class="sub">Cuentas ${eur.format(r.saldo_cuentas)} · Deudas ${eur.format(r.deudas)}</div></div>
      <div class="card kpi-card ${r.fondo_meses < fondoObj ? '' : ''}"><div class="label">Fondo de emergencia</div><div class="kpi">${r.fondo_meses.toLocaleString('es-ES', { maximumFractionDigits: 1 })} meses</div>
        <div class="mini"><span style="width:${Math.min(r.fondo_meses / fondoObj, 1) * 100}%"></span></div><div class="sub">Objetivo ${fondoObj} meses de gasto</div></div>
    </div>`;

    const A = D.anual;
    const vacios = A.map((a, i) => i).filter(i => i + 1 > mesAct);
    const series = [
      { nombre: 'Ingresos', color: 'var(--s1)', valores: A.map(a => a.ingreso) },
      { nombre: 'Gastos', color: 'var(--s2)', valores: A.map(a => a.gasto_fijo + a.gasto_variable) },
      { nombre: 'Ahorro e inversión', color: 'var(--s3)', valores: A.map(a => a.ahorro + a.inversion) },
    ];
    const ley = series.map(s => `<span><i style="background:${s.color}"></i>${s.nombre}</span>`).join('');
    const anual = `<div class="card"><div class="cab"><div><h2>Ingresos, gastos y ahorro por mes</h2><div class="sub">Año ${D.periodo.anio} · pestaña Anual</div></div></div>
      <div class="leyenda">${ley}</div>${barrasAgrupadas({ categorias: MES_CORTO, series, vacios })}</div>`;

    const gastos = D.presupuesto.filter(p => p.tipo.startsWith('Gasto') && p.real > 0)
      .sort((a, b) => b.real - a.real).slice(0, 10);
    const items = gastos.map(p => ({
      nombre: p.categoria, valor: p.real, ref: p.presupuesto || null, marca: p.uso > 1 ? ' ▲' : '',
      tip: `<b>${esc(p.categoria)}</b>Gastado ${eur2.format(p.real)}<br>Presupuesto ${eur2.format(p.presupuesto)}<br>Uso ${pct.format(p.uso)}`,
    }));
    const cat = `<div class="card"><div class="cab"><div><h2>Gasto del mes por categoría</h2><div class="sub">La raya es el presupuesto · ▲ pasado</div></div></div>${items.length ? barrasH(items) : '<div class="vacio">Sin gastos este mes</div>'}</div>`;

    const tasa = `<div class="card"><div class="cab"><div><h2>Tasa de ahorro por mes</h2><div class="sub">(Ahorro + inversión) / ingresos</div></div></div>
      <div class="leyenda"><span><i style="background:var(--s3)"></i>Tasa del mes</span><span><i class="linea"></i>Objetivo ${pct.format(obj)}</span></div>
      ${barrasAgrupadas({ categorias: MES_CORTO, series: [{ nombre: 'Tasa de ahorro', color: 'var(--s3)', valores: A.map(a => a.tasa_ahorro) }], objetivo: obj, formato: pct, ejeFmt: v => pct.format(v), vacios, alto: 180 })}</div>`;

    const proximos = D.fijos.filter(f => f.activo && f.tipo === 'Gasto').sort((a, b) => a.proximo_cobro.localeCompare(b.proximo_cobro)).slice(0, 5);
    const fij = `<div class="card"><div class="cab"><div><h2>Próximos cargos</h2><div class="sub">Fijos ${eur.format(r.fijos_mes)} al mes · cuotas ${pct.format(r.cuotas_sobre_ingresos)} de los ingresos</div></div></div>
      <ul class="list">${proximos.map(f => `<li><span class="dot wip"></span><span style="flex:1">${esc(f.concepto)}<div class="sub">${esc(f.frecuencia)} · ${fecha(f.proximo_cobro)}</div></span><span class="num">${eur2.format(f.importe)}</span></li>`).join('') || '<li class="muted">Sin fijos</li>'}</ul></div>`;

    return kpis + `<div class="dos">${anual}${cat}</div><div class="dos">${tasa}${fij}</div>`;
  }

  function vPresupuesto() {
    const filas = t => D.presupuesto.filter(p => p.tipo === t);
    const bloque = (titulo, tipo) => {
      const fs = filas(tipo);
      if (!fs.length) return '';
      return `<tr><th colspan="6" class="eyebrow" style="padding-top:16px">${titulo}</th></tr>` + fs.map(p => `<tr>
        <td>${esc(p.categoria)}</td><td class="num">${eur2.format(p.presupuesto)}</td><td class="num">${eur2.format(p.real)}</td>
        <td class="num">${signo(p.diferencia, eur2)}</td><td style="min-width:200px">${p.presupuesto ? usoBarra(p.uso, tipo) : '<span class="muted small">Sin presupuesto</span>'}</td>
        <td>${p.presupuesto ? estadoUso(p.uso, tipo) : ''}</td></tr>`).join('');
    };
    const mes = `<div class="card scroll"><div class="cab"><div><h2>${esc(MESES[D.periodo.mes - 1])} ${D.periodo.anio}: real contra presupuesto</h2><div class="sub">Pestaña Presupuesto, columnas A a F. La diferencia es positiva cuando vas bien.</div></div></div>
      <table class="t"><thead><tr><th>Categoría</th><th class="num">Presupuesto</th><th class="num">Real</th><th class="num">Diferencia</th><th>% usado</th><th>Estado</th></tr></thead><tbody>
      ${bloque('Ingresos', 'Ingreso')}${bloque('Gastos fijos', 'Gasto fijo')}${bloque('Gastos variables', 'Gasto variable')}${bloque('Ahorro', 'Ahorro')}${bloque('Inversión', 'Inversión')}</tbody></table></div>`;

    const anuales = D.presupuesto.filter(p => p.tipo.startsWith('Gasto') && p.presupuesto_anual).sort((a, b) => a.margen_anual - b.margen_anual);
    const items = anuales.slice(0, 8).map(p => ({
      nombre: p.categoria, valor: p.prevision_anual, ref: p.presupuesto_anual,
      color: p.margen_anual < 0 ? 'var(--s2)' : 'var(--s1)', marca: p.margen_anual < 0 ? ' ▲' : '',
      tip: `<b>${esc(p.categoria)}</b>Real del año ${eur2.format(p.real_anio)}<br>Previsión ${eur2.format(p.prevision_anual)}<br>Presupuesto anual ${eur2.format(p.presupuesto_anual)}<br>Margen ${eur2.format(p.margen_anual)}`,
    }));
    const anio = `<div class="card"><div class="cab"><div><h2>Previsión anual de gasto</h2><div class="sub">Lo gastado al ritmo de los meses que van, llevado a 12 meses. Raya: presupuesto anual. Naranja y ▲: se pasará.</div></div></div>${barrasH(items, { W: 900, et: 190 })}</div>`;
    return mes + `<div style="height:12px"></div>` + anio;
  }

  function vPatrimonio() {
    const r = D.resumen;
    const kp = `<div class="kpis">
      <div class="card kpi-card"><div class="label">Saldo en cuentas</div><div class="kpi">${eur.format(r.saldo_cuentas)}</div></div>
      <div class="card kpi-card"><div class="label">Deudas pendientes</div><div class="kpi">${eur.format(r.deudas)}</div><div class="sub">Cuotas ${eur.format(r.cuotas_mes)} al mes</div></div>
      <div class="card kpi-card next-card"><div class="label">Patrimonio neto</div><div class="kpi">${eur.format(r.patrimonio)}</div></div></div>`;
    const cuentas = [...D.cuentas].sort((a, b) => b.saldo - a.saldo);
    const ct = `<div class="card"><div class="cab"><div><h2>Cuentas</h2><div class="sub">Saldo actual · pestaña Cuentas</div></div></div>
      ${barrasH(cuentas.map(c => ({ nombre: c.cuenta, valor: c.saldo, tip: `<b>${esc(c.cuenta)}</b>${esc(c.tipo)}<br>${eur2.format(c.saldo)}` })))}</div>`;
    const dd = `<div class="card"><div class="cab"><div><h2>Deudas</h2><div class="sub">Orden avalancha: primero el interés más alto</div></div></div>
      ${D.deudas.length ? [...D.deudas].sort((a, b) => (a.orden_avalancha ?? 99) - (b.orden_avalancha ?? 99)).map(d => `
        <div style="padding:8px 0;border-top:1px solid var(--line)"><div class="kpi-fila"><b>${esc(d.deuda)}</b><span class="chip">${d.orden_avalancha ? '#' + esc(d.orden_avalancha) + ' avalancha' : 'Pagada'}</span></div>
        <div class="mini"><span style="width:${Math.min(d.pagado, 1) * 100}%"></span></div>
        <div class="sub">Pagado ${pct.format(d.pagado)} · quedan ${eur2.format(d.pendiente)} · ${pct.format(d.interes)} TAE · cuota ${eur2.format(d.cuota)}</div></div>`).join('') : '<div class="vacio">Sin deudas</div>'}</div>`;
    const ob = `<div class="card"><div class="cab"><div><h2>Objetivos de ahorro</h2><div class="sub">Pestaña Objetivos</div></div></div><div class="objetivos">
      ${D.objetivos.map(o => `<div class="objetivo">${anillo(o.progreso, { tam: 64, color: 'var(--s3)' })}<div><b>${esc(o.objetivo)}</b>
        <div class="sub">${eur.format(o.actual)} de ${eur.format(o.objetivo_importe)}</div><div class="sub">${o.meses_restantes ? 'Faltan ' + esc(o.meses_restantes) + ' meses a ' + eur.format(o.aportacion_mensual) + '/mes' : '✓ Conseguido'}</div></div></div>`).join('') || '<div class="vacio">Sin objetivos</div>'}</div></div>`;
    return kp + `<div class="mitad">${ct}${dd}</div>` + ob;
  }

  function vFijos() {
    const hoy = new Date(); hoy.setHours(0, 0, 0, 0);
    const dias = iso => Math.round((new Date(iso + 'T00:00:00') - hoy) / 864e5);
    const fs = [...D.fijos].sort((a, b) => a.proximo_cobro.localeCompare(b.proximo_cobro));
    const gasto = fs.filter(f => f.activo && f.tipo === 'Gasto');
    const prox30 = gasto.filter(f => dias(f.proximo_cobro) <= 30).reduce((s, f) => s + f.importe, 0);
    const kp = `<div class="kpis">
      <div class="card kpi-card"><div class="label">Fijos de gasto al mes</div><div class="kpi">${eur.format(D.resumen.fijos_mes)}</div><div class="sub">Equivalente mensual</div></div>
      <div class="card kpi-card"><div class="label">Próximos 30 días</div><div class="kpi">${eur.format(prox30)}</div></div>
      <div class="card kpi-card"><div class="label">Al año</div><div class="kpi">${eur.format(D.resumen.fijos_mes * 12)}</div></div></div>`;
    const tb = `<div class="card scroll"><table class="t"><thead><tr><th>Concepto</th><th>Categoría</th><th>Frecuencia</th><th>Próximo cobro</th><th class="num">Importe</th><th class="num">Al mes</th><th>Estado</th></tr></thead><tbody>
      ${fs.map(f => { const d = dias(f.proximo_cobro); return `<tr><td>${esc(f.concepto)}</td><td>${esc(f.categoria)}</td><td>${esc(f.frecuencia)}</td>
        <td>${fecha(f.proximo_cobro)} <span class="muted small">${d === 0 ? 'hoy' : d > 0 ? 'en ' + d + ' d' : ''}</span></td>
        <td class="num">${f.tipo === 'Ingreso' ? '+' : ''}${eur2.format(f.importe)}</td><td class="num">${eur2.format(f.equivalente_mensual)}</td>
        <td>${!f.activo ? '<span class="chip">Inactivo</span>' : d <= 7 ? '<span class="chip warn">● Esta semana</span>' : '<span class="chip ok">✓ Activo</span>'}</td></tr>`; }).join('')}</tbody></table></div>`;
    return kp + tb;
  }

  let filtroTipo = 'Todos', filtroTexto = '';
  function vMovimientos() {
    const tipos = ['Todos', 'Gasto', 'Ingreso', 'Traslado'];
    const t = filtroTexto.toLowerCase();
    const ms = D.movimientos.filter(m => (filtroTipo === 'Todos' || m.tipo === filtroTipo) &&
      (!t || `${m.concepto} ${m.categoria} ${m.cuenta}`.toLowerCase().includes(t)));
    const chip = { Gasto: '', Ingreso: 'ok', Traslado: 'wip' };
    return `<div class="filtros"><div class="tabs" role="tablist">${tipos.map(x => `<button class="tab" role="tab" data-filtro="${x}" aria-selected="${x === filtroTipo}">${x}</button>`).join('')}</div>
      <input type="text" id="buscar" placeholder="Buscar concepto, categoría o cuenta" value="${esc(filtroTexto)}"><span class="muted small">${ms.length} movimientos</span></div>
      <div class="card scroll"><table class="t"><thead><tr><th>Fecha</th><th>Tipo</th><th>Concepto</th><th>Categoría</th><th>Cuenta</th><th class="num">Importe</th></tr></thead><tbody>
      ${ms.map(m => `<tr><td>${fecha(m.fecha)}</td><td><span class="chip ${chip[m.tipo] || ''}">${esc(m.tipo)}</span></td><td>${esc(m.concepto)}</td><td>${esc(m.categoria)}</td>
        <td>${esc(m.cuenta)}${m.cuenta_destino ? ' → ' + esc(m.cuenta_destino) : ''}</td>
        <td class="num ${m.tipo === 'Ingreso' ? 'pos' : ''}">${m.tipo === 'Ingreso' ? '+' : m.tipo === 'Gasto' ? '−' : ''}${eur2.format(m.importe)}</td></tr>`).join('') || '<tr><td colspan="6" class="vacio">Nada que mostrar</td></tr>'}</tbody></table></div>`;
  }

  const VISTAS = { resumen: vResumen, presupuesto: vPresupuesto, patrimonio: vPatrimonio, fijos: vFijos, movimientos: vMovimientos };
  const TITULOS = { resumen: 'Resumen', presupuesto: 'Presupuesto', patrimonio: 'Patrimonio', fijos: 'Fijos y recibos', movimientos: 'Movimientos' };

  function pintar() {
    $('#titulo').textContent = `${TITULOS[vista]} · ${MESES[D.periodo.mes - 1]} ${D.periodo.anio}`;
    $('#vista').innerHTML = VISTAS[vista]();
    document.querySelectorAll('.nav a').forEach(a => a.toggleAttribute('aria-current', a.dataset.vista === vista));
    document.querySelectorAll('.nav a[aria-current]').forEach(a => a.setAttribute('aria-current', 'page'));
    const b = $('#buscar');
    if (b) b.addEventListener('input', e => { filtroTexto = e.target.value; const pos = e.target.selectionStart; pintar(); const n = $('#buscar'); n.focus(); n.setSelectionRange(pos, pos); });
  }

  document.addEventListener('click', e => {
    const a = e.target.closest('.nav a[data-vista]');
    if (a) { vista = a.dataset.vista; location.hash = vista; pintar(); return; }
    const f = e.target.closest('[data-filtro]');
    if (f) { filtroTipo = f.dataset.filtro; pintar(); }
  });

  function iniciar(datos) {
    D = datos;
    const ejemplo = D.origen === 'ejemplo';
    $('#origen').className = 'chip ' + (ejemplo ? 'warn' : 'ok');
    $('#origen').textContent = ejemplo ? 'Datos de ejemplo' : 'Datos de la hoja';
    $('#pie').innerHTML = `Actualizado ${new Date(D.generado).toLocaleString('es-ES', { dateStyle: 'short', timeStyle: 'short' })}<br>Solo lectura · la hoja manda`;
    if (ejemplo) $('#aviso').innerHTML = '<div class="card alert aviso small"><b>Datos inventados.</b> Esto es un prototipo: ninguna cifra es real. Con <code>python3 finanzas.py exportar</code> se pinta tu hoja.</div>';
    const h = location.hash.slice(1);
    if (VISTAS[h]) vista = h;
    pintar();
  }

  addEventListener('hashchange', () => { const h = location.hash.slice(1); if (D && VISTAS[h] && h !== vista) { vista = h; pintar(); } });

  if (window.RN_DATOS) iniciar(window.RN_DATOS);
  else fetch('/api/finanzas', { cache: 'no-store' })
    .then(r => r.ok ? r.json() : r.json().then(j => Promise.reject(new Error(j.error))))
    .then(iniciar)
    .catch(err => { $('#titulo').textContent = 'Sin datos'; $('#vista').innerHTML = `<div class="card alert">${esc(err.message)}</div>`; });
})();
