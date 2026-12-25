#!/usr/bin/env python3
"""Static site generator for nexusart.co.il. Run: python3 build.py  -> ../dist"""
import os, re, json, shutil, html, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DIST = os.path.join(HERE, '..', 'dist')
SITE = dict(
    name='Nexus Art', he='נקסוס ארט', domain='https://nexusart.co.il',
    phone='052-440-1505', tel='+972524401505', wa='972524401505',
    street='דוד סחרוב 3', area='חניון מגדלי סטוצ\'י', city='ראשון לציון',
    street_en='David Saharov 3', city_en='Rishon LeZion',
    maps='https://www.google.com/maps/search/?api=1&query=Magdlei+Stutchi+David+Saharov+3+Rishon+LeZion+Israel',
    instagram='https://www.instagram.com/nv_nexus_studio/',
    facebook='https://www.facebook.com/profile.php?id=61582059851954',
    hours='בתיאום מראש בלבד', updated='2026-12-14',
)
TODAY = SITE['updated']
e = html.escape

ICON = {
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>',
 'tel': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 'cam': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2Z"/><circle cx="12" cy="13" r="4"/></svg>',
 'arr': '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
 'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/></svg>',
}
LOGO = '''<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 4a26 26 0 1 0 25.6 30.4c-.6 3 .2 9 1.8 9s1.6-6 1.2-10A26 26 0 0 0 32 4Z" fill="#ffd400"/><path d="M14 52c0 4 1 9 2.4 9S18 56 18 53M44 55c0 3 .8 7 2 7s1.6-4 1.4-7" stroke="#ffd400" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M19 20l8 8m0-8-8 8M37 20l8 8m0-8-8 8" stroke="#111" stroke-width="3.6" stroke-linecap="round"/><path d="M18 36c4 9 24 9 28 0" stroke="#111" stroke-width="3.6" stroke-linecap="round" fill="none"/></svg>'''
DRIP = '<svg class="drip" viewBox="0 0 1200 46" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 0h1200v10c-20 0-22 30-34 30s-10-24-26-24-10 12-30 12-14-14-40-14-18 32-32 32-12-30-40-30-30 8-60 8-20-6-44-6-12 26-26 26-10-26-36-26-40 10-70 10-24-8-50-8-14 34-28 34-12-34-40-34-30 6-58 6-26-6-50-6-12 20-26 20-10-20-34-20-44 10-74 10-20-8-42-8-14 30-28 30-14-30-40-30-36 8-64 8-22-8-46-8-14 24-28 24-12-24-38-24-34 10-60 10-26-8-50-8-12 28-26 28S88 12 64 12 32 18 0 10Z"/></svg>'

# ---------- links ----------
CUR = {'path': '/'}
def rel(p):
    if p.startswith(('http', 'mailto:', 'tel:', '#')): return p
    anchor = ''
    if '#' in p: p, anchor = p.split('#', 1); anchor = '#' + anchor
    depth = CUR['path'].strip('/').count('/') if CUR['path'] != '/' else 0
    pre = '../' * depth
    if p in ('', '/'): return (pre + 'index.html') + anchor
    return pre + p.strip('/') + '.html' + anchor
def wa(text):
    import urllib.parse
    return 'https://wa.me/%s?text=%s' % (SITE['wa'], urllib.parse.quote(text))

# ---------- mini markdown ----------
def inline(s):
    s = e(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: '<a href="%s">%s</a>' % (rel(m.group(2)), m.group(1)), s)
    return s
def md(text):
    out, lines, i = [], text.strip('\n').split('\n'), 0
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip(): i += 1; continue
        if l.startswith('### '): out.append('<h3>%s</h3>' % inline(l[4:])); i += 1; continue
        if l.startswith('## '):
            t = l[3:]; out.append('<h2 id="%s">%s</h2>' % (slugify(t), inline(t))); i += 1; continue
        if l.startswith('[[cta'):
            m = re.match(r'\[\[cta(?::(.+?))?\]\]', l); out.append(inline_cta(m.group(1))); i += 1; continue
        if l.startswith('!!'):
            out.append('<p class="answer"><b>התשובה הקצרה</b>%s</p>' % inline(l[2:].strip())); i += 1; continue
        if l.startswith('>') or l.startswith('!>'):
            cls = ' class="warn"' if l.startswith('!>') else ''
            buf = []
            while i < len(lines) and (lines[i].startswith('>') or lines[i].startswith('!>')):
                buf.append(lines[i].lstrip('!').lstrip('>').strip()); i += 1
            out.append('<blockquote%s><p>%s</p></blockquote>' % (cls, inline(' '.join(buf)))); continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in cells): rows.append(cells)
                i += 1
            h = '<tr>' + ''.join('<th>%s</th>' % inline(c) for c in rows[0]) + '</tr>'
            b = ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in rows[1:])
            out.append('<div class="scroll"><table class="stack"><thead>%s</thead><tbody>%s</tbody></table></div>' % (h, b)); continue
        if re.match(r'^(- |\d+\. )', l):
            ordered = bool(re.match(r'^\d+\. ', l)); items = []
            while i < len(lines) and re.match(r'^(- |\d+\. )', lines[i]):
                items.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            tag = 'ol' if ordered else 'ul'
            out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % inline(x) for x in items), tag)); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|>|!|\||- |\d+\. |\[\[)', lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(buf)))
    return '\n'.join(out)
def slugify(t):
    import zlib
    return 's-' + str(zlib.crc32(t.encode()) % 10**6)
def toc(text):
    return [(slugify(l[3:]), l[3:]) for l in text.split('\n') if l.startswith('## ')]

# ---------- components ----------
def inline_cta(t=None):
    t = t or 'לא בטוחים מה מתאים לרכב שלכם?'
    return f'''<aside class="inl"><div><strong>{e(t)}</strong><p>שלחו תמונה של הרכב, דגם ושנתון, ונחזור עם המלצה מקצועית. בלי התחייבות.</p></div><div class="row"><a class="btn btn-y" data-loc="inline-cta" href="{wa('היי נקסוס ארט, קראתי באתר ואשמח להמלצה לרכב שלי: ')}">{ICON['wa']}שלחו תמונה בוואטסאפ</a></div></aside>'''

SERVICE_OPTS = ['PPF שקוף', 'PPF צבעוני / מט', 'ציפוי ננו קרמי', 'פוליש ותיקון צבע', 'דיטיילינג', 'עטיפת ויניל', 'עוד לא יודע/ת, תמליצו לי']
LF = {'n': 0}
def lead_form(title='בואו נתאים לרכב שלכם הגנה', sub=None, service=None, band='band-y', area=''):
    LF['n'] += 1; fid = f'lf{LF["n"]}'
    sub = sub or 'השאירו פרטים או שלחו תמונה בוואטסאפ. נבין מה מצב הרכב, איך הוא משמש אתכם ומה חשוב לכם, ונחזור עם המלצה והצעה. בלי לחץ ובלי התחייבות.'
    opts = ''.join('<option%s>%s</option>' % (' selected' if o == service else '', o) for o in SERVICE_OPTS)
    return f'''<section class="{band}" id="lead"><div class="wrap lead">
<div><div class="kicker">ייעוץ והצעת מחיר</div><h2 class="d" style="margin-top:14px">{e(title)}</h2><p class="lede" style="color:inherit;opacity:.85;margin-top:18px">{e(sub)}</p>
<div class="nap"><a href="{wa('היי נקסוס ארט, אשמח לייעוץ לרכב שלי')}" data-loc="lead-nap">{ICON['wa']}וואטסאפ: {SITE['phone']}</a><a href="tel:{SITE['tel']}" data-loc="lead-nap">{ICON['tel']}{SITE['phone']}</a><a href="{SITE['maps']}">{ICON['pin']}{SITE['area']}, {SITE['street']}, {SITE['city']}</a><span>{ICON['clock']}{SITE['hours']}</span></div></div>
<form class="form" novalidate aria-label="טופס פנייה">
<label>שם<input name="name" autocomplete="name" required aria-required="true" aria-describedby="{fid}-e-name"><small class="fe" id="{fid}-e-name"></small></label>
<label>טלפון<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-required="true" aria-describedby="{fid}-e-phone" placeholder="05X-XXXXXXX" dir="ltr"><small class="fe" id="{fid}-e-phone"></small></label>
<label>דגם ושנתון<input name="car" placeholder="למשל: טסלה Model Y 2025"></label>
<label>מה מעניין אתכם?<select name="service">{opts}</select></label>
<fieldset class="full pref"><legend>איך נוח שנחזור אליכם?</legend><label class="pill"><input type="radio" name="contact" value="וואטסאפ" checked><span>וואטסאפ</span></label><label class="pill"><input type="radio" name="contact" value="שיחה"><span>שיחה</span></label>
<select name="when" aria-label="מתי נוח"><option value="">מתי נוח? (לא חובה)</option><option>בוקר</option><option>צהריים</option><option>ערב</option></select></fieldset>
<label class="full">משהו שחשוב שנדע? (לא חובה)<textarea name="msg" placeholder="רכב חדש שמגיע בשבוע הבא, הרבה נסיעות בכביש 6…"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="area" value="{area}"><p class="err full" role="alert"></p>
<button class="btn btn-y full" type="submit"><span class="bt">שלחו ונחזור אליכם</span></button>
<p class="fine full">הפרטים משמשים רק לחזרה אליכם בנוגע לפנייה. <a href="{rel('/privacy')}">מדיניות פרטיות</a></p>
<div class="ok" aria-live="polite" tabindex="-1"><h3 class="ok-t"></h3><p style="color:var(--mute);margin:10px 0 16px">הכי מהיר: לשלוח לנו 2-3 תמונות של הרכב בוואטסאפ. ככה ההמלצה מדויקת יותר.</p><a class="btn btn-wa ok-wa" data-loc="form-success" href="#">{ICON['wa']}המשך בוואטסאפ עם התמונות</a></div>
</form></div></section>'''

def faq_html(faqs, band=''):
    return '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><div class="a">{md(a)}</div></details>' for q, a in faqs) + '</div>'

NAV_SERV = [('/services/ppf', 'ציפוי PPF', 'הגנה פיזית מחצץ ושריטות'), ('/services/color-ppf', 'PPF צבעוני ומט', 'שינוי מראה עם הגנה'),
            ('/services/ceramic-coating', 'ציפוי ננו קרמי', 'ברק, דחיית מים, תחזוקה קלה'), ('/services/paint-correction', 'פוליש ותיקון צבע', 'הסרת שריטות שטחיות והולוגרמות'),
            ('/services/detailing', 'דיטיילינג', 'ניקוי עומק פנים וחוץ'), ('/services/vinyl-wrap', 'עטיפת ויניל', 'שינוי צבע ומיתוג'),
            ('/services/new-car-protection', 'הגנה לרכב חדש', 'מה לעשות לפני הכביש'), ('/services/electric-car-protection', 'רכב חשמלי וטסלה', 'התאמה לדגם ולצבע'),
            ('/services/luxury-car-protection', 'רכבי יוקרה וספורט', 'כיסוי מלא וגימור ברמה גבוהה')]

def header():
    serv = ''.join(f'<a href="{rel(p)}">{t}<small>{s}</small></a>' for p, t, s in NAV_SERV)
    cur = CUR['path']
    def nl(p, t):
        ac = ' aria-current="page"' if cur == p or (p != '/' and cur.startswith(p + '/')) else ''
        return f'<a href="{rel(p)}"{ac}>{t}</a>'
    return f'''<a class="skip" href="#main">דילוג לתוכן</a><header class="top"><div class="wrap">
<a class="logo" href="{rel('/')}" aria-label="נקסוס ארט, לדף הבית"><img src="{asset('logo.svg')}" alt="Nexus Art" width="70" height="64"></a>
<button class="burger" aria-label="תפריט" aria-expanded="false"><svg viewBox="0 0 24 24" width="28" height="28" stroke="currentColor" stroke-width="2.2" fill="none"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
<nav class="nav" aria-label="ראשי"><div class="dd"><button aria-haspopup="true">שירותים</button><div class="menu">{serv}<a href="{rel('/services')}"><b>כל השירותים</b></a></div></div>
{nl('/guides','מרכז הידע')}{nl('/planner','איזה ציפוי מתאים לי?')}{nl('/pricing','מחירים')}{nl('/gallery','עבודות')}{nl('/about','הסטודיו')}{nl('/contact','צור קשר')}
<a class="btn btn-y" data-loc="header" href="{wa('היי נקסוס ארט, אשמח לשלוח תמונות של הרכב לייעוץ')}">{ICON['cam']}שלחו תמונות של הרכב</a></nav>
</div></header>'''

def footer():
    s = ''.join(f'<li><a href="{rel(p)}">{t}</a></li>' for p, t, _ in NAV_SERV[:6])
    from content_guides import GUIDES
    g = ''.join(f'<li><a href="{rel("/guides/"+x["slug"])}">{e(x["short"])}</a></li>' for x in GUIDES[:6])
    return f'''<footer><div class="wrap"><div class="cols">
<div><a class="logo" href="{rel('/')}"><img src="{asset('logo.svg')}" alt="Nexus Art" width="92" height="84" loading="lazy"></a><p style="margin-top:16px;max-width:34ch">סטודיו להגנת צבע, PPF, ציפוי ננו קרמי ודיטיילינג בראשון לציון. Customize your vision.</p>
<ul><li><a href="tel:{SITE['tel']}" data-loc="footer">{SITE['phone']}</a></li><li><a href="{SITE['maps']}">{SITE['area']}, {SITE['street']}, {SITE['city']}</a></li><li>{SITE['hours']}</li><li><a href="{SITE['instagram']}">אינסטגרם</a> · <a href="{SITE['facebook']}">פייסבוק</a></li></ul></div>
<div><h4>שירותים</h4><ul>{s}</ul></div>
<div><h4>מרכז הידע</h4><ul>{g}<li><a href="{rel('/guides')}"><b>כל המדריכים</b></a></li><li><a href="{rel('/glossary')}">מילון מונחים</a></li></ul></div>
<div><h4>הסטודיו</h4><ul><li><a href="{rel('/about')}">אודות</a></li><li><a href="{rel('/process')}">תהליך העבודה</a></li><li><a href="{rel('/gallery')}">עבודות</a></li><li><a href="{rel('/maintenance')}">הוראות תחזוקה</a></li><li><a href="{rel('/faq')}">שאלות נפוצות</a></li><li><a href="{rel('/send-car-photos')}">שליחת תמונות</a></li><li><a href="{rel('/areas')}">אזורי שירות</a></li><li><a href="{rel('/contact')}">צור קשר</a></li></ul></div>
</div><div class="legal"><span>© 2026 Nexus Art. כל הזכויות שמורות.</span><span><a href="{rel('/privacy')}">פרטיות</a> · <a href="{rel('/accessibility')}">הצהרת נגישות</a> · <a href="{rel('/terms')}">תנאי שימוש</a></span></div></div></footer>
<a class="fab" href="{wa('היי נקסוס ארט, אשמח לייעוץ')}" data-loc="fab" aria-label="וואטסאפ">{ICON['wa']}</a>
<nav class="mbar" aria-label="פנייה מהירה"><a class="wa" href="{wa('היי נקסוס ארט, אשמח לייעוץ לרכב שלי')}" data-loc="mbar">{ICON['wa']}וואטסאפ</a><a class="tel" href="tel:{SITE['tel']}" data-loc="mbar">{ICON['tel']}חייגו</a><a class="go" href="{rel('/planner')}">{ICON['shield']}מה מתאים לרכב?</a></nav>'''

def crumbs_html(cr):
    parts = [f'<a href="{rel("/")}">ראשי</a>'] + [f'<a href="{rel(p)}">{e(t)}</a>' if p else f'<span aria-current="page">{e(t)}</span>' for p, t in cr]
    return '<nav class="crumbs" aria-label="פירורי לחם">' + ''.join(parts) + '</nav>'

def crumbs_schema(cr):
    items = [('/', 'ראשי')] + [(p or CUR['path'], t) for p, t in cr]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": t, "item": SITE['domain'] + (p if p != '/' else '/')} for n, (p, t) in enumerate(items)]}

BUSINESS = {
 "@context": "https://schema.org", "@type": "AutoBodyShop", "@id": "https://nexusart.co.il/#business",
 "name": "Nexus Art | נקסוס ארט", "url": "https://nexusart.co.il/", "telephone": "+972-52-440-1505",
 "image": "https://nexusart.co.il/assets/studio-wall.jpg", "priceRange": "₪₪₪",
 "address": {"@type": "PostalAddress", "streetAddress": "David Saharov 3 (Migdalei Stuchi parking)", "addressLocality": "Rishon LeZion", "addressCountry": "IL"},
 "areaServed": ["ראשון לציון", "חולון", "בת ים", "נס ציונה", "רחובות", "תל אביב", "השפלה"],
 "sameAs": [SITE['instagram'], SITE['facebook']],
 "knowsLanguage": ["he", "ru", "en"],
 "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ["ציפוי PPF", "PPF צבעוני ומט", "ציפוי ננו קרמי", "פוליש ותיקון צבע", "דיטיילינג", "עטיפת ויניל"]],
}

def page(path, title, desc, body, crumbs=None, schema=None, og='assets/studio-wall.jpg', paper=False):
    CUR['path'] = path
    canon = SITE['domain'] + (path if path != '/' else '/')
    schemas = [BUSINESS] + ([crumbs_schema(crumbs)] if crumbs else []) + (schema or [])
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas)
    b = body() if callable(body) else body
    pre = rel('/').replace('index.html', '')
    doc = f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="אתר תדמית ולידים של סטודיו לציפויי רכב בעברית: הגנת צבע PPF, ציפוי ננו קרמי, פוליש ודיטיילינג. כולל מרכז ידע עם מדריכים, מתכנן הגנה אינטראקטיבי, מפת כיסוי, טפסי פנייה ווואטסאפ. עיצוב כהה בצהוב בהשראת סטודיו גרפיטי.">
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE['domain']}/{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0d0c"><link rel="icon" href="{pre}assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Hebrew:wght@400;600;700&family=Karantina:wght@700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/site.css">{ld}
</head><body>{INTRO if path == '/' else ''}{header()}<main id="main">{b}</main>{footer()}<script src="{pre}assets/site.js" defer></script></body></html>'''
    out = os.path.join(DIST, 'index.html' if path == '/' else path.strip('/') + '.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    PAGES.append((path, paper))

PAGES = []
INTRO = open(os.path.join(HERE, 'intro.html'), encoding='utf-8').read()

def phero(cr, h1, lede, img=None, cap=None, ctas=True, extra=''):
    im = f'<figure class="photo"><img src="{rel("/").replace("index.html","")}assets/{img}" alt="{e(cap or h1)}" loading="eager">{f"<figcaption>{e(cap)}</figcaption>" if cap else ""}</figure>' if img else ''
    c = f'''<div class="row"><a class="btn btn-y" data-loc="page-hero" href="{wa('היי נקסוס ארט, הגעתי מהעמוד "'+h1+'" ואשמח לייעוץ')}">{ICON['wa']}שלחו תמונה של הרכב</a><a class="btn btn-o" href="#lead">השאירו פרטים</a></div>''' if ctas else ''
    return f'<section class="phero{"" if img else " noimg"} hex"><img class="ghost" src="{asset("smiley.svg")}" alt="" aria-hidden="true"><div class="wrap"><div>{crumbs_html(cr)}<h1 class="d">{e(h1)}</h1><p class="lede">{e(lede)}</p>{c}{extra}</div>{im}</div></section>'

def asset(n): return rel('/').replace('index.html', '') + 'assets/' + n

def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, 'assets'))
    for f in os.listdir(os.path.join(HERE, 'static')): shutil.copy(os.path.join(HERE, 'static', f), os.path.join(DIST, 'assets', f))
    adir = os.path.join(HERE, '..', 'assets')
    for f in os.listdir(adir): shutil.copy(os.path.join(adir, f), os.path.join(DIST, 'assets', f))
    shutil.copy(os.path.join(HERE, 'static', 'smiley.svg'), os.path.join(DIST, 'assets', 'favicon.svg'))
    import pages_core, pages_services, pages_knowledge, pages_areas
    pages_core.build_all(); pages_services.build_all(); pages_knowledge.build_all(); pages_areas.build_all()
    # sitemap + robots
    urls = ''.join(f'<url><loc>{SITE["domain"]}{p if p != "/" else "/"}</loc><lastmod>{TODAY}</lastmod></url>' for p, _ in PAGES if p not in ('/thanks',))
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: {SITE["domain"]}/sitemap.xml\n')
    # api + vercel config
    shutil.copytree(os.path.join(HERE, 'api'), os.path.join(DIST, 'api'))
    from content_guides import G
    kb = [{'t': x['title'], 'a': next((l[2:].strip() for l in x['body'].split('\n') if l.startswith('!!')), x['desc'])} for x in G]
    open(os.path.join(DIST, 'api', '_kb.js'), 'w', encoding='utf-8').write('export default ' + json.dumps(kb, ensure_ascii=False) + ';\n')
    open(os.path.join(DIST, 'package.json'), 'w').write(json.dumps({'name': 'nexusart-site', 'private': True, 'type': 'module', 'dependencies': {'@vercel/blob': '^2.9.0'}}, indent=2))
    vc = {'cleanUrls': True, 'trailingSlash': False,
          'redirects': [{'source': '/articles/what-is-ppf{.html}?', 'destination': '/guides/ppf-guide', 'permanent': True},
                        {'source': '/articles/full-vs-partial-ppf{.html}?', 'destination': '/guides/full-front-vs-full-body', 'permanent': True},
                        {'source': '/articles/ppf-new-car{.html}?', 'destination': '/services/new-car-protection', 'permanent': True},
                        {'source': '/articles/ppf-finish-guide{.html}?', 'destination': '/guides/ppf-clear-matte-color', 'permanent': True},
                        {'source': '/articles/choosing-ppf-studio-rishon{.html}?', 'destination': '/guides/ppf-rishon-lezion', 'permanent': True},
                        {'source': '/index.html', 'destination': '/', 'permanent': True},
                        {'source': '/articles/index{.html}?', 'destination': '/guides', 'permanent': True},
                        {'source': '/articles', 'destination': '/guides', 'permanent': True}],
          'headers': [{'source': '/assets/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=604800'}]},
                      {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}
    open(os.path.join(DIST, 'vercel.json'), 'w').write(json.dumps(vc, indent=2))
    print(len(PAGES), 'pages')

if __name__ == '__main__':
    import build as _b
    _b.build()
