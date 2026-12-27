// POST /api/lead  -> forwards a lead to the configured destinations.
// Env (set in Vercel, never in the browser):
//   LEAD_WEBHOOK_URL  optional: Make/Zapier/Google Apps Script/CRM webhook (JSON POST)
//   RESEND_API_KEY + LEAD_EMAIL_TO (+ LEAD_EMAIL_FROM)  optional: email via Resend
//   TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID  optional: instant Telegram alert
//   LEADS_DIR  on our own server: every lead is saved as a private file there, instead of Blob
//   BLOB_READ_WRITE_TOKEN  set by the connected private Blob store: every lead is also saved there (view at /api/leads?key=LEADS_KEY)
// If no destination is configured the endpoint answers 503, and the site sends the visitor to WhatsApp instead.
import { put } from '@vercel/blob';
import { mkdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
const clean = (v, n = 300) => String(v ?? '').replace(/[<>]/g, '').trim().slice(0, n);

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const lead = {
    name: clean(b.name, 80), phone: clean(b.phone, 20).replace(/[^\d+]/g, ''), car: clean(b.car, 80),
    service: clean(b.service, 60), msg: clean(b.msg, 1000), plan: clean(b.plan, 120), zones: clean(b.zones, 300),
    page: clean(b.page, 120), contact: clean(b.contact, 20), when: clean(b.when, 20), area: clean(b.area, 40),
    utm: clean(b.utm, 400), ref: clean(b.ref, 160), at: new Date().toISOString(), ua: clean(req.headers['user-agent'], 160),
  };
  if (lead.name.length < 2 || !/^(\+?972|0)\d{8,9}$/.test(lead.phone)) return res.status(400).json({ ok: false, error: 'invalid' });
  if (b.website) return res.status(200).json({ ok: true }); // honeypot

  const text = `ליד חדש מהאתר\nשם: ${lead.name}\nטלפון: ${lead.phone}\nרכב: ${lead.car}\nשירות: ${lead.service}\n${lead.plan ? 'המלצת מתכנן: ' + lead.plan + '\n' : ''}${lead.zones ? 'אזורי כיסוי: ' + lead.zones + '\n' : ''}${lead.area ? 'אזור: ' + lead.area + '\n' : ''}חזרה: ${lead.contact || '-'}${lead.when ? ' (' + lead.when + ')' : ''}\nהודעה: ${lead.msg}\nעמוד: ${lead.page}${lead.utm ? '\nקמפיין: ' + lead.utm : ''}`;
  let stored = false;
  const file = `${lead.at.replace(/[:.]/g, '-')}-${Math.random().toString(36).slice(2, 8)}.json`;
  if (process.env.LEADS_DIR) {
    try {
      await mkdir(process.env.LEADS_DIR, { recursive: true, mode: 0o700 });
      await writeFile(join(process.env.LEADS_DIR, file), JSON.stringify(lead), { mode: 0o600, flag: 'wx' });
      stored = true;
    } catch (e) { console.error('LEAD file save failed', e?.message); }
  } else if (process.env.BLOB_READ_WRITE_TOKEN) {
    try {
      await put(`leads/${file}`, JSON.stringify(lead), { access: 'private', contentType: 'application/json', addRandomSuffix: false });
      stored = true;
    } catch (e) { console.error('LEAD blob save failed', e?.message); }
  }
  const jobs = [];
  if (process.env.LEAD_WEBHOOK_URL) jobs.push(fetch(process.env.LEAD_WEBHOOK_URL, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(lead) }));
  if (process.env.RESEND_API_KEY && process.env.LEAD_EMAIL_TO) jobs.push(fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: process.env.LEAD_EMAIL_FROM || 'Nexus Art <onboarding@resend.dev>', to: process.env.LEAD_EMAIL_TO.split(','), subject: `ליד חדש: ${lead.name} · ${lead.service}`, text }),
  }));
  if (process.env.TELEGRAM_BOT_TOKEN && process.env.TELEGRAM_CHAT_ID) jobs.push(fetch(`https://api.telegram.org/bot${process.env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ chat_id: process.env.TELEGRAM_CHAT_ID, text }),
  }));
  if (!jobs.length) { console.log('LEAD (no destination configured)', stored ? 'stored as ' + file : JSON.stringify(lead)); return res.status(503).json({ ok: false, stored, error: 'no-destination' }); }
  const r = await Promise.allSettled(jobs);
  const ok = r.some(x => x.status === 'fulfilled' && x.value.ok);
  if (!ok) console.error('LEAD delivery failed', stored ? 'stored as ' + file : JSON.stringify(lead));
  return res.status(ok ? 200 : 502).json({ ok, stored });
}
