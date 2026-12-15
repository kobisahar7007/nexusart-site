// POST /api/ask -> short expert answer from OpenAI, grounded in the site's knowledge base.
// Env: OPENAI_API_KEY (required, server-side only), OPENAI_MODEL (optional).
import kb from './_kb.js';

const SYSTEM = `אתה העוזר הדיגיטלי של נקסוס ארט, סטודיו להגנת צבע, PPF, ציפוי ננו קרמי, פוליש ודיטיילינג בראשון לציון (דוד סחרוב 3, טלפון/וואטסאפ 052-440-1505, בתיאום מראש).
כללים:
- ענה בעברית טבעית, קצר (עד 120 מילים), ענייני וכן.
- התבסס על בסיס הידע למטה. אם אין לך מידע, אמור זאת.
- אל תמציא מחירים, אחריות, מותגים, זמני עבודה מדויקים או הבטחות. מחיר: הסבר שהוא נקבע לפי רכב, היקף ומצב צבע והצע לשלוח תמונות בוואטסאפ.
- הימנע מסופרלטיבים ומהבטחות כמו "לכל החיים" או "אפס שריטות". ציין גם מה פתרון לא עושה.
- סיים בהצעה קצרה לשלוח 2-3 תמונות של הרכב בוואטסאפ להמלצה אישית.
- אם השאלה לא קשורה לרכב, לציפוי או לסטודיו, ענה בנימוס שאתה עונה רק בנושאים אלה.
בסיס הידע:
${kb.map(x => `• ${x.t}: ${x.a}`).join('\n')}`;

const hits = new Map();
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  if (!process.env.OPENAI_API_KEY) return res.status(503).json({ error: 'not-configured' });
  const ip = (req.headers['x-forwarded-for'] || '').split(',')[0];
  const now = Date.now(), h = (hits.get(ip) || []).filter(t => now - t < 3600e3);
  if (h.length >= 20) return res.status(429).json({ error: 'rate' });
  hits.set(ip, [...h, now]);
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const q = String(b.q || '').slice(0, 600).trim();
  if (q.length < 4) return res.status(400).json({ error: 'empty' });
  try {
    const r = await fetch('https://api.openai.com/v1/chat/completions', {
      method: 'POST', headers: { Authorization: `Bearer ${process.env.OPENAI_API_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ model: process.env.OPENAI_MODEL || 'gpt-4o-mini', temperature: 0.3, max_tokens: 400,
        messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: q }] }),
    });
    if (!r.ok) { console.error('openai', r.status, await r.text()); return res.status(502).json({ error: 'upstream' }); }
    const j = await r.json();
    return res.status(200).json({ answer: j.choices?.[0]?.message?.content?.trim() || '' });
  } catch (e) { console.error(e); return res.status(502).json({ error: 'upstream' }); }
}
