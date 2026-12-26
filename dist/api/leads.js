// GET /api/leads?key=LEADS_KEY  -> private list of saved leads (newest first). No key, no data.
import { list, get } from '@vercel/blob';
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// File names start with the time, so sorting by name gives newest first.
async function fromDisk(dir) {
  const names = (await readdir(dir).catch(() => [])).filter(n => n.endsWith('.json')).sort().reverse();
  const rows = [];
  for (const n of names.slice(0, 200)) {
    try { rows.push(JSON.parse(await readFile(join(dir, n), 'utf8'))); } catch (e) {}
  }
  return rows;
}

async function fromBlob() {
  const { blobs } = await list({ prefix: 'leads/', limit: 500 });
  blobs.sort((a, b) => (a.pathname < b.pathname ? 1 : -1));
  const rows = [];
  for (const b of blobs.slice(0, 200)) {
    try { const r = await get(b.pathname, { access: 'private' }); rows.push(JSON.parse(await new Response(r.stream).text())); } catch (e) {}
  }
  return rows;
}

export default async function handler(req, res) {
  const key = process.env.LEADS_KEY;
  if (!key || req.query.key !== key) return res.status(404).send('Not found');
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  const rows = process.env.LEADS_DIR ? await fromDisk(process.env.LEADS_DIR) : await fromBlob();
  if (req.query.format === 'json') return res.status(200).json(rows);
  const fmt = iso => new Date(iso).toLocaleString('he-IL', { timeZone: 'Asia/Jerusalem' });
  const tr = rows.map(l => `<tr><td>${esc(fmt(l.at))}</td><td>${esc(l.name)}</td><td><a href="tel:${esc(l.phone)}">${esc(l.phone)}</a><br><a href="https://wa.me/${esc(l.phone.replace(/^0/, '972'))}">וואטסאפ</a></td><td>${esc(l.car)}</td><td>${esc(l.service)}</td><td>${esc(l.plan)}${l.zones ? '<br>' + esc(l.zones) : ''}</td><td>${esc(l.msg)}</td><td>${esc(l.contact || '')}${l.when ? '<br>' + esc(l.when) : ''}</td><td>${esc(l.area || '')}</td><td>${esc(l.page)}${l.utm ? '<br><small>' + esc(l.utm) + '</small>' : ''}${l.ref ? '<br><small>' + esc(l.ref) + '</small>' : ''}</td></tr>`).join('');
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.status(200).send(`<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>לידים · Nexus Art</title>
<style>body{font-family:system-ui,sans-serif;background:#0b0b0b;color:#eee;margin:0;padding:16px}h1{color:#ffd400;font-size:22px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #333;padding:8px;text-align:right;vertical-align:top}th{color:#ffd400}a{color:#ffd400}
@media(max-width:700px){thead{display:none}tr{display:block;border:1px solid #333;border-radius:10px;margin-bottom:12px;padding:6px}td{display:block;border:0;padding:3px 6px}}</style>
<h1>לידים מהאתר (${rows.length})</h1><table><thead><tr><th>מתי</th><th>שם</th><th>טלפון</th><th>רכב</th><th>שירות</th><th>המלצה / אזורים</th><th>הודעה</th><th>חזרה</th><th>אזור</th><th>עמוד / מקור</th></tr></thead><tbody>${tr || '<tr><td colspan="10">עוד אין לידים</td></tr>'}</tbody></table></html>`);
}
