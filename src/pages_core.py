from logo_anim import logo_anim
from models_block import models_html
from build import *
from content_guides import G, GBY
from pages_services import S, process_steps, STEPS, COVERAGE
from pages_knowledge import card, PLANNER, ask_box

HOME_FAQ = [
 ('מה ההבדל בין PPF לציפוי ננו קרמי?', 'PPF הוא פילם פיזי שסופג חצץ ושריטות. ציפוי ננו קרמי הוא שכבה כימית דקה שנותנת ברק, דחיית מים ושטיפה קלה, אבל לא מגן מחצץ. הרבה לקוחות משלבים: PPF בחזית וקרמי על השאר. [ההשוואה המלאה](/guides/ppf-vs-ceramic)'),
 ('כמה זה עולה?', 'תלוי ברכב, בהיקף ובמצב הצבע. שלחו לנו דגם ושנתון ו-2-3 תמונות, ונחזור עם הצעה מפורטת שמסבירה בדיוק על מה אתם משלמים. [מה משפיע על המחיר](/pricing)'),
 ('כמה זמן הרכב נשאר אצלכם?', 'ציפוי קרמי: בדרך כלל יום עד שלושה. PPF לחזית: יום עד יומיים. כיסוי מלא: כמה ימים. נגיד לכם מראש לפי העבודה.'),
 ('אילו מוצרים אתם מתקינים?', 'אנחנו שותפים של PURE PPF ומתקינים את הפילמים שלהם. על ציפויים ומוצרים נוספים נפרט בייעוץ, כולל שם המוצר והמפרט.'),
 ('איפה אתם נמצאים?', 'בחניון מגדלי סטוצ\'י, דוד סחרוב 3, ראשון לציון. מגיעים בתיאום מראש. לקוחות מגיעים מכל המרכז והשפלה.'),
 ('אתם מדברים רוסית ואנגלית?', 'כן. אפשר לפנות אלינו בעברית, ברוסית ובאנגלית.'),
]

def home():
    svc_rows = ''.join(f'<a href="{rel(s["path"])}"><h3>{e(s["short"])}</h3><p>{e(s["lede"].split(".")[0])}.</p><div class="no"><b>מה זה לא</b>{e(s["no"][0])}</div><span class="arr">{ICON["arr"]}</span></a>' for s in S[:6])
    cmp_rows = [('הגנה מחצץ', 92, 'סופג פגיעות', 8, 'לא מגן'), ('שריטות עדינות', 80, 'ריפוי עצמי', 30, 'מפחית מעט'), ('ברק ועומק', 70, 'טוב', 92, 'מצוין'), ('שטיפה קלה', 70, 'טובה', 90, 'מצוינת'), ('השקעה', 85, 'גבוהה, לפי היקף', 45, 'בינונית')]
    cmp = ''.join(f'<div class="r"><span class="k">{k}</span><div class="bars"><div class="bar ppf" style="width:{a}%">PPF · {at}</div><div class="bar cer" style="width:{max(b,40)}%">קרמי · {bt}</div></div></div>' for k, a, at, b, bt in cmp_rows)
    guides = ''.join(card(GBY[s]) for s in ['ppf-vs-ceramic', 'ceramic-scratches', 'ppf-cost', 'new-car-checklist', 'tesla-coating', 'black-car-care'])
    who = [('רכב חדש', 'הזמן הכי טוב להגן, לפני הקילומטר הראשון.', '/services/new-car-protection'), ('חשמלי וטסלה', 'צבע רך, חצץ על האדנים, התאמה לדגם.', '/services/electric-car-protection'), ('יוקרה וספורט', 'עטיפת שוליים ורמת גימור בלי פשרות.', '/services/luxury-car-protection'), ('רכב ותיק', 'פוליש שמחזיר ברק, וציפוי שנועל אותו.', '/services/paint-correction')]
    who_html = ''.join(f'<a class="card" href="{rel(p)}"><h3 class="d" style="font-size:40px">{t}</h3><p>{d}</p><span class="meta">לפרטים ←</span></a>' for t, d, p in who)
    A = asset
    def sm(f):
        b = f.replace('.jpg', '')
        return b + '-sm.jpg' if os.path.exists(os.path.join(HERE, '..', 'assets', b + '-sm.jpg')) else f
    imgs = {'/services/ceramic-coating': 'ppf-squeegee.jpg', '/services/color-ppf': 'studio-wall.jpg', '/services/detailing': 'tesla-team.jpg', '/services/vinyl-wrap': 'studio-detailer.jpg'}
    posters = ''.join(f'<a class="poster" href="{rel(s["path"])}"><div class="ph"><img src="{A(sm(imgs.get(s["path"], s["img"])))}" alt="{e(s["cap"])}" loading="lazy"></div><h3>{e(s["short"])}</h3><p>{e(s["lede"].split(".")[0])}.</p><div class="stamp"><b>מה זה לא עושה</b>{e(s["no"][0])}</div></a>' for s in S[:6])
    marquee = lambda words, cls='': f'<div class="tape {cls}" aria-hidden="true"><div class="run">' + ''.join(f'<span>{w}</span>' for w in words*4) + '</div></div>'
    return f'''<section class="hero2"><div class="bg"><img src="{A('studio-wall-xl.jpg')}" alt="" fetchpriority="high"></div><div class="wrap">
<div><div class="kicker">סטודיו להגנת צבע · ראשון לציון</div>
<h1 class="d" style="margin-top:22px"><span style="display:block">הגנת צבע,</span><span class="y" style="display:block">PPF וציפוי קרמי</span><span class="l2" style="display:block;font-size:.62em;margin-top:.12em">בראשון לציון</span></h1>
<p class="lede">סטודיו שמתחיל באבחון ולא במכירה. בודקים את הצבע, שומעים איך אתם נוסעים, ומתאימים PPF, ננו קרמי, פוליש או שילוב. ואומרים לכם גם מה כל פתרון לא עושה.</p>
<div class="row"><a class="btn btn-y" data-loc="hero" href="{wa('היי נקסוס ארט, אשמח לשלוח תמונות של הרכב ולקבל המלצה')}">{ICON['wa']}שלחו תמונה של הרכב</a><a class="btn btn-o" style="color:#fff" href="{rel('/planner')}">איזה ציפוי מתאים לי? 60 שניות</a></div>
<div class="facts"><span>{ICON['shield']}שותפים של PURE PPF</span><span>{ICON['pin']}דוד סחרוב 3, ראשון לציון</span><span>{ICON['clock']}בתיאום מראש</span><span>עברית · русский · English</span></div></div>
{logo_anim("הלוגו של נקסוס ארט: סמיילי צהוב מטפטף וכיתוב גרפיטי")}
</div></section>
{marquee(['PPF שקוף','PPF מט וצבעוני','ציפוי ננו קרמי','פוליש ותיקון צבע','דיטיילינג','עטיפת ויניל'])}
{marquee(['CUSTOMIZE YOUR VISION','PURE PPF PARTNER','RISHON LEZION'],'k')}

<section class="statement"><img class="ghost" src="{A('smiley.svg')}" alt="" aria-hidden="true"><div class="wrap split"><div><p>לא כל רכב צריך <span class="brush">את אותו</span> טיפול.</p><p class="lede mt" style="font:400 19px/1.6 var(--body);transform:none;max-width:46ch">רכב שנוסע כל יום בכביש 6 ורכב שחונה בחניון בתל אביב צריכים הגנה אחרת. ענו על ארבע שאלות וקבלו המלצה ראשונית. אחר כך נבדוק יחד את הרכב. כבר יודעים מה רוצים? <a href="{rel('/services/ppf')}#coverage">סמנו אזורי כיסוי במפה</a>.</p></div>{PLANNER}</div></section>

<section class="band-coal hex"><div class="wrap"><div class="sec-head"><div class="kicker">השירותים</div><h2 class="d">מה אנחנו עושים, <span class="y">ומה זה לא עושה</span></h2><p class="lede">על כל שירות כתבנו גם את הגבולות שלו. ככה בוחרים לפי מה שהרכב צריך, ולא לפי מה שנשמע טוב.</p></div><div class="wall">{posters}</div><div class="row" style="margin-top:56px"><a class="btn btn-y" href="{rel('/services')}">כל השירותים</a></div></div></section>

<section class="band-paper"><div class="wrap split"><div><div class="kicker">ההשוואה שכולם שואלים</div><h2 class="d" style="margin:18px 0 14px">PPF או ציפוי ננו קרמי?</h2><p class="lede" style="color:var(--ink-2)">PPF הוא מגן פיזי. ציפוי קרמי הוא שכבת גימור. שניהם משפרים מראה, רק אחד מהם סופג אבנים. הרבה לקוחות בוחרים שילוב: PPF בחזית, קרמי על השאר.</p><div class="row mt"><a class="btn btn-k" href="{rel('/guides/ppf-vs-ceramic')}">להשוואה המלאה</a></div></div>
<div><div class="legend"><span><i style="background:var(--yellow)"></i>PPF</span><span><i style="background:var(--ink)"></i>ציפוי ננו קרמי</span></div><div class="cmp">{cmp}</div><p class="note mt" style="color:var(--ink-2)">השוואה איכותית כללית. הביצועים בפועל תלויים במוצר, בהתקנה ובתחזוקה.</p></div></div></section>

<section><div class="wrap split rev"><figure class="sticker"><video muted loop playsinline preload="none" poster="{A('ppf-install-poster.jpg')}" data-src="{A('ppf-install.mp4')}" aria-label="התקנת PPF על מרצדס GLE בסטודיו"></video><figcaption>PURE PPF על GLE, מהסטודיו</figcaption></figure><div><div class="kicker">איך זה עובד</div><h2 class="d" style="margin:18px 0 26px">מאבחון <span class="y">ועד מסירה</span></h2><ol class="steps" style="grid-template-columns:1fr;border-top:0;border-inline-start:3px solid var(--yellow)">{''.join(f"<li style='padding:0 26px 22px 0'><b>{t}</b><p>{d}</p></li>" for t,d in STEPS)}</ol></div></div></section>
''' + rest(guides, who_html)

def rest(guides, who_html):
    A = asset
    return f'''
<section class="band-coal" data-strip><div class="wrap"><div class="sec-head" style="display:flex;justify-content:space-between;align-items:end;max-width:none;flex-wrap:wrap"><div><div class="kicker">מהסטודיו</div><h2 class="d" style="margin-top:14px">עבודות אמיתיות, צילום שלנו</h2></div><div class="strip-nav"><button data-dir="prev" aria-label="הקודם">→</button><button data-dir="next" aria-label="הבא">←</button></div></div>
<div class="strip">
<figure><img src="{A('studio-wall-sm.jpg')}" alt="מרצדס GLE ירוקה בהתקנת PPF מול קיר הגרפיטי של נקסוס ארט" loading="lazy"><figcaption>מרצדס GLE, הכנה ל-PPF</figcaption></figure>
<figure class="wide"><img src="{A('tesla-team.jpg')}" alt="צוות נקסוס ארט מתקין PPF על טסלה לבנה" loading="lazy"><figcaption>טסלה, התקנת PPF בחזית</figcaption></figure>
<figure><img src="{A('ppf-edge.jpg')}" alt="התאמת PPF סביב פנס קדמי" loading="lazy"><figcaption>עבודת שוליים סביב הפנס</figcaption></figure>
<figure><img src="{A('studio-detailer-sm.jpg')}" alt="איש צוות עובד על מכסה המנוע בסטודיו" loading="lazy"><figcaption>הכנת צבע לפני התקנה</figcaption></figure>
<figure><img src="{A('green-gle-front-sm.jpg')}" alt="מרצדס GLE ירוקה בסטודיו נקסוס ארט" loading="lazy"><figcaption>אחרי ההתקנה</figcaption></figure>
<figure><img src="{A('ppf-squeegee.jpg')}" alt="החלקת פילם PPF על מכסה מנוע במגב" loading="lazy"><figcaption>החלקת הפילם</figcaption></figure>
</div><div class="row mt"><a class="btn btn-o" href="{rel('/gallery')}">לכל העבודות</a><a class="btn btn-o" href="{SITE['instagram']}">באינסטגרם</a></div></div></section>

<section><div class="wrap"><div class="sec-head"><div class="kicker">למי זה מתאים</div><h2 class="d">כל רכב מתחיל משאלה אחרת</h2></div><div class="cards">{who_html}</div></div></section>{models_html()}

<section class="band-paper"><div class="wrap"><div class="sec-head"><div class="kicker">מרכז הידע</div><h2 class="d">לפני שמחליטים, קוראים</h2><p class="lede" style="color:var(--ink-2)">{len(G)} מדריכים, מילון מונחים וכלים. כתבנו אותם כדי שתבינו מה אתם קונים, גם אם בסוף לא תבחרו בנו.</p></div><div class="cards">{guides}</div><div class="row mt"><a class="btn btn-k" href="{rel('/guides')}">לכל המדריכים</a><a class="btn btn-o" style="color:var(--ink)" href="{rel('/glossary')}">מילון מונחים</a></div></div></section>

<section><div class="wrap split"><div><div class="kicker">שאלות נפוצות</div><h2 class="d" style="margin-top:14px">מה שואלים אותנו הכי הרבה</h2><p class="lede mt">לא מצאתם? <a href="{rel('/faq')}">כל השאלות</a> או שאלו אותנו בוואטסאפ.</p></div>{faq_html(HOME_FAQ)}</div></section>
{lead_form()}'''

def about():
    A = asset
    return phero([(None, 'הסטודיו')], 'נקסוס ארט: סטודיו להגנת צבע ודיטיילינג', 'סטודיו בוטיק בראשון לציון, עם קירות גרפיטי, תקרת משושים מוארת ורצפה אדומה מבריקה. אבל מה שחשוב באמת קורה על הרכב: הכנה יסודית, התקנה מדויקת ושקיפות מלאה.', 'studio-wall.jpg', 'הסטודיו בראשון לציון') + f'''
<section class="band-paper"><div class="wrap split"><div class="prose"><h2>איך אנחנו עובדים</h2><p>נקסוס ארט לא בנויה כעוד מקום שמוכר ציפוי. אנחנו מתחילים מאבחון: מה מצב הצבע, איך הרכב משמש אתכם, איפה הוא חונה ומה חשוב לכם. רק אז ממליצים, ולפעמים ההמלצה היא לעשות פחות.</p><p>אנחנו שותפים של <strong>PURE PPF</strong> ומתקינים את הפילמים שלהם, לצד ציפויים קרמיים, פוליש, דיטיילינג ועטיפות.</p><h3>מה תמצאו אצלנו</h3><ul><li>סביבת עבודה סגורה ומוארת בתאורת משושים, שמראה כל פגם בצבע</li><li>הכנת צבע לפני כל ציפוי</li><li>הסבר כן על מה כל פתרון עושה ומה לא</li><li>הנחיות תחזוקה כתובות במסירה</li><li>שירות בעברית, ברוסית ובאנגלית</li></ul><h3>מה לא תמצאו</h3><ul><li>הבטחות של "לכל החיים" או "אפס שריטות"</li><li>חבילה אחת לכולם</li><li>ביקורות או תמונות שאינן שלנו</li></ul></div>
<figure class="photo" style="aspect-ratio:3/4"><img src="{A('studio-detailer.jpg')}" alt="איש צוות עובד על רכב בסטודיו נקסוס ארט" loading="lazy"></figure></div></section>
<section class="band-coal"><div class="wrap split rev"><figure class="photo" style="aspect-ratio:16/10"><img src="{A('tesla-team.jpg')}" alt="צוות הסטודיו בהתקנת PPF על טסלה" loading="lazy"></figure><div><div class="kicker">הגעה</div><h2 class="d" style="margin:14px 0">איך מגיעים</h2><p class="lede">{SITE['area']}, {SITE['street']}, {SITE['city']}. מגיעים בתיאום מראש, כדי שנוכל להקדיש לכם ולרכב את הזמן.</p><div class="row mt"><a class="btn btn-y" href="{SITE['maps']}">ניווט בגוגל מפות</a><a class="btn btn-o" href="tel:{SITE['tel']}">{SITE['phone']}</a></div></div></div></section>
{process_steps()}{lead_form('בואו לראות את הסטודיו')}'''

def process():
    detail = [('אבחון', 'בדיקת הצבע באור ובתאורה מקצועית, מד עובי צבע לפי הצורך, ושיחה על השימוש ברכב: כבישים, חניה, צבע, תוכניות. אם אתם שולחים תמונות, האבחון הראשוני מתחיל כבר בוואטסאפ.'),
              ('התאמה', 'המלצה מפורטת: מה לעשות, איפה, באיזה מוצר, ומה זה לא יעשה. הצעת מחיר שמפרטת את כל הגורמים.'),
              ('הכנה', 'שטיפה מקדימה, שני דליים, הסרת ברזל וזפת, קליי, פוליש לפי הצורך וניקוי שמנים. זה החלק הארוך, וזה החלק שקובע את התוצאה. [למה](/guides/paint-preparation)'),
              ('יישום', 'התקנת PPF או יישום ציפוי בסביבה סגורה, נקייה ומוארת. בפילם: עטיפת שוליים ככל שהחלק מאפשר.'),
              ('בקרת איכות', 'בדיקה בתאורה מכל הזוויות, תיקון נקודות, וזמן התייצבות לפני מסירה.'),
              ('מסירה', 'עוברים יחד על הרכב, מסבירים מה נעשה, ומוסרים [הוראות תחזוקה](/maintenance) כתובות.')]
    body = ''.join(f'<h2>{n+1}. {t}</h2><p>{inline(d)}</p>' for n, (t, d) in enumerate(detail))
    return phero([(None, 'תהליך העבודה')], 'כך מתבצע תהליך הציפוי בנקסוס ארט', 'שישה שלבים, אותו סטנדרט לכל רכב. כדי שתדעו מה קורה לרכב שלכם בכל רגע.', 'ppf-squeegee.jpg', 'החלקת PPF על מכסה מנוע') + f'<section class="band-paper"><div class="wrap art"><article class="prose">{body}</article><aside class="side"><div class="box dark"><h4>מתחילים באבחון</h4><p>שלחו 2-3 תמונות של הרכב והאבחון מתחיל עכשיו.</p><a class="btn btn-wa" style="width:100%" href="{wa("היי נקסוס ארט, אשמח לאבחון לרכב שלי")}">{ICON["wa"]}וואטסאפ</a></div></aside></div></section>' + lead_form()

def pricing():
    rows = [('ציפוי PPF', 'היקף כיסוי, גודל ומורכבות, סוג הפילם, עטיפת שוליים, הכנה', '/guides/ppf-cost'), ('PPF צבעוני ומט', 'היקף, גוון ומוצר, פתחי דלתות', '/services/color-ppf'), ('ציפוי ננו קרמי', 'מצב הצבע ושלבי פוליש, גודל, מוצר ושכבות, תוספות', '/guides/ceramic-cost'), ('פוליש ותיקון צבע', 'מספר שלבים, גודל, קשיות הלכה', '/services/paint-correction'), ('דיטיילינג', 'מצב הרכב, פנים/חוץ, תוספות', '/services/detailing'), ('עטיפת ויניל', 'היקף, סוג הוויניל, פתחים', '/services/vinyl-wrap')]
    tbl = '<div class="scroll"><table class="stack"><thead><tr><th>שירות</th><th>מה קובע את המחיר</th><th>להרחבה</th></tr></thead><tbody>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td><a href="{rel(c)}">קראו עוד</a></td></tr>' for a, b, c in rows) + '</tbody></table></div>'
    MD = '''## למה אין כאן מחירון
כי מחירון אחד לא יכול להיות נכון גם לרכב חדש קטן וגם ל-SUV בן חמש עם הולוגרמות. מחירון קבוע מאלץ לבחור: לגבות ביתר מרכבים פשוטים, או לקצר בהכנה ברכבים מורכבים. אנחנו מעדיפים הצעה מדויקת.

## איך מקבלים הצעה מדויקת
1. שלחו בוואטסאפ דגם, שנתון וצבע.
2. צרפו 2-3 תמונות: חזית, צד, ופגם אם יש.
3. ספרו לנו איך הרכב משמש אתכם.
4. נחזור עם הצעה שמפרטת מוצר, אזורים, הכנה וזמן עבודה.

## איך משווים בין הצעות
הצעה זולה יותר היא לא תמיד אותה עבודה. [המדריך לבדיקת הצעת מחיר](/guides/quote-check) מסביר מה חייב להופיע בכל הצעה.

[[cta:שלחו דגם וקבלו הצעה מפורטת]]
'''
    return phero([(None, 'מחירים')], 'כמה עולה ציפוי לרכב?', 'המחיר נקבע לפי הרכב שלכם, לא לפי טבלה. כאן תמצאו מה בדיוק משפיע על המחיר בכל שירות, ואיך מקבלים הצעה מדויקת ומפורטת.') + f'<section class="band-paper"><div class="wrap"><div class="prose" style="max-width:none">{tbl}</div><div class="art mt"><article class="prose">{md(MD)}</article><aside class="side"><div class="box"><h4>מדריכי מחירים</h4><ol><li><a href="{rel("/guides/ppf-cost")}">כמה עולה PPF</a></li><li><a href="{rel("/guides/ceramic-cost")}">כמה עולה ציפוי קרמי</a></li><li><a href="{rel("/guides/quote-check")}">בדיקת הצעת מחיר</a></li></ol></div></aside></div></div></section>' + lead_form('רוצים הצעה מדויקת?')

def gallery():
    A = asset
    items = [('green-gle-front.jpg', 'מרצדס GLE · PPF', 'אחרי התקנת PURE PPF בחזית'), ('tesla-team.jpg', 'טסלה · PPF', 'צוות הסטודיו בהתקנה'), ('studio-wall.jpg', 'מרצדס GLE · הכנה', 'הכנת צבע מול קיר הגרפיטי'), ('ppf-edge.jpg', 'עבודת שוליים', 'התאמת פילם סביב הפנס'), ('studio-detailer.jpg', 'הכנה', 'עבודה על מכסה המנוע'), ('ppf-squeegee.jpg', 'התקנה', 'החלקת הפילם במגב'), ('pureppf-poster.jpg', 'PURE PPF', 'שותפים של PURE PPF')]
    figs = ''.join(f'<figure class="photo" style="aspect-ratio:4/5;margin:0"><img src="{A(f)}" alt="{e(t)}: {e(c)}" loading="lazy"><figcaption>{e(t)}</figcaption></figure>' for f, t, c in items)
    vid = f'<figure class="photo" style="aspect-ratio:9/16;margin:0;max-width:420px"><video controls muted playsinline preload="none" poster="{A("ppf-install-poster.jpg")}" src="{A("ppf-install.mp4")}" aria-label="סרטון התקנת PPF"></video></figure>'
    return phero([(None, 'עבודות')], 'עבודות מהסטודיו', 'תמונות וסרטונים אמיתיים מהעבודה שלנו, בלי סטוק ובלי הדמיות. עוד עבודות מתעדכנות באינסטגרם.', ctas=False, extra=f'<div class="row" style="margin-top:26px"><a class="btn btn-y" href="{SITE["instagram"]}">לאינסטגרם של הסטודיו</a></div>') + f'<section><div class="wrap"><div class="cards" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr))">{figs}</div><div class="split mt" style="margin-top:72px"><div><div class="kicker">וידאו</div><h2 class="d" style="margin:14px 0">התקנת PPF, מקרוב</h2><p class="lede">ככה נראית התקנה של פילם על מכסה מנוע: תמיסת התקנה, מיקום, החלקה במגב מהמרכז החוצה, ועבודת שוליים.</p><a class="btn btn-o mt" href="{rel("/guides/ppf-guide")}">מה זה PPF</a></div>{vid}</div></div></section>' + lead_form()

def faq():
    groups = [('כללי', HOME_FAQ)] + [(s['short'], s['faqs'][:4]) for s in S[:5]]
    body = ''.join(f'<h2 class="d" style="font-size:44px;margin:56px 0 18px">{e(t)}</h2>{faq_html(q)}' for t, q in groups)
    allq = [q for _, g in groups for q in g]
    return phero([(None, 'שאלות נפוצות')], 'שאלות ותשובות על ציפוי לרכב', 'כל השאלות שאנחנו שומעים בסטודיו, עם תשובות ישירות. לשאלה על הרכב שלכם, הכי מהיר לשלוח תמונה בוואטסאפ.', ctas=False) + f'<section class="band-paper"><div class="wrap">{body}</div></section>' + ask_box() + lead_form(), allq

def contact():
    return phero([(None, 'צור קשר')], 'צור קשר וקביעת ייעוץ בראשון לציון', 'הדרך המהירה: שלחו לנו בוואטסאפ דגם, שנתון ו-2-3 תמונות של הרכב. אפשר גם להתקשר או להשאיר פרטים, ונחזור אליכם.', ctas=False) + lead_form('דברו איתנו', band='band-y')

def send_photos():
    MD = '''## אילו תמונות לשלוח
1. **חזית** מזווית של 45 מעלות.
2. **צד** מלא.
3. **פגמים** אם יש: שריטה, צ'יפ, כתם. צלמו מקרוב ובאור יום, לא בשמש ישירה.
4. **אופציונלי**: תמונה של הצבע בשמש, אם אתם רואים הולוגרמות.

## ומה לכתוב
- דגם, שנתון וצבע
- חדש או משומש, וכמה קילומטרים
- איך נוסעים: עיר, כבישים מהירים, שילוב
- מה חשוב לכם: הגנה מאבנים, ברק, שינוי צבע, תיקון שריטות

## מה קורה אחרי
אנחנו מסתכלים על התמונות, שואלים אם צריך עוד משהו, וחוזרים עם המלצה ראשונית והערכת היקף. לפעמים נבקש לראות את הרכב בסטודיו לפני הצעה סופית.
'''
    return phero([(None, 'שליחת תמונות')], 'שלחו תמונות, קבלו המלצה', 'הדרך הכי מהירה לדעת מה הרכב שלכם צריך: 2-3 תמונות בוואטסאפ. בלי לנסוע, בלי התחייבות.', 'green-gle-front-sm.jpg', 'רכב בסטודיו') + f'<section class="band-paper"><div class="wrap art"><article class="prose">{md(MD)}</article><aside class="side"><div class="box dark"><h4>מוכנים?</h4><p>פתחו וואטסאפ עם הודעה מוכנה, והוסיפו את התמונות.</p><a class="btn btn-wa" style="width:100%" data-loc="send-photos" href="{wa("היי נקסוס ארט, שולח/ת תמונות של הרכב לייעוץ.\nדגם ושנתון: \nצבע: \nאיך אני נוסע/ת: \nמה חשוב לי: ")}">{ICON["wa"]}פתחו וואטסאפ</a></div></aside></div></section>' + lead_form('מעדיפים שנחזור אליכם?')

LEGAL = {
 '/privacy': ('מדיניות פרטיות', '''## איזה מידע נאסף
כשאתם ממלאים טופס באתר אנחנו מקבלים את הפרטים שמסרתם: שם, טלפון, דגם רכב, השירות שמעניין אתכם וההודעה. כשאתם פונים בוואטסאפ, הפנייה מתנהלת בוואטסאפ לפי תנאי השירות שלו.

## למה הוא משמש
רק לחזרה אליכם בנוגע לפנייה, למתן הצעה ולתיאום שירות. אנחנו לא מוכרים ולא מעבירים את הפרטים לצד שלישי למטרות שיווק.

## כלי מדידה
האתר עשוי להשתמש בכלי מדידה (כגון Google Analytics) כדי להבין איך משתמשים בו. ניתן לחסום עוגיות בהגדרות הדפדפן.

## עוזר דיגיטלי
שאלות שנשלחות לעוזר הדיגיטלי באתר מעובדות על ידי ספק בינה מלאכותית כדי לייצר תשובה. אל תכללו בשאלה פרטים אישיים.

## יצירת קשר
לכל בקשה בנוגע למידע שלכם, כולל עיון ומחיקה: ''' + SITE['phone'] + '''.

> טיוטה. מומלץ לבדוק מול יועץ משפטי לפני העלאה.
'''),
 '/accessibility': ('הצהרת נגישות', '''## מחויבות לנגישות
אנחנו פועלים כדי שהאתר יהיה נגיש לכלל המשתמשים, כולל אנשים עם מוגבלות, בהתאם לתקן הישראלי 5568 והנחיות WCAG 2.1 ברמה AA.

## מה עשינו
- מבנה כותרות היררכי וניווט במקלדת
- קישור "דילוג לתוכן"
- ניגודיות צבעים גבוהה
- טקסט חלופי לתמונות
- טפסים עם תוויות והודעות שגיאה
- התחשבות בהעדפת "הפחתת תנועה"

## נתקלתם בבעיה?
נשמח לשמוע ולתקן: ''' + SITE['phone'] + '''.

> טיוטה. יש להשלים את פרטי רכז הנגישות ותאריך הבדיקה לפני העלאה.
'''),
 '/terms': ('תנאי שימוש', '''## כללי
התוכן באתר, כולל המדריכים, הוא מידע כללי ואינו תחליף לבדיקה של הרכב שלכם. המלצה סופית ניתנת רק אחרי בדיקה.

## מחירים ואחריות
הצעות מחיר ניתנות באופן אישי. תנאי אחריות למוצרים ולעבודה נמסרים בכתב לפני ביצוע.

## קניין רוחני
התמונות, הסרטונים והתכנים באתר שייכים לנקסוס ארט, אלא אם צוין אחרת.

> טיוטה. מומלץ לבדוק מול יועץ משפטי לפני העלאה.
'''),
}

def build_all():
    page('/', 'ציפוי PPF, ננו קרמי ודיטיילינג בראשון לציון | Nexus Art', 'נקסוס ארט: סטודיו להגנת צבע בראשון לציון. PPF, ציפוי ננו קרמי, פוליש ודיטיילינג בהתאמה אישית, מרכז ידע עם עשרות מדריכים, ושליחת תמונות לייעוץ בוואטסאפ.', home,
         schema=[{"@context": "https://schema.org", "@type": "WebSite", "name": "Nexus Art", "url": "https://nexusart.co.il/", "inLanguage": "he"},
                 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a)}} for q, a in HOME_FAQ]}])
    page('/about', 'אודות נקסוס ארט | סטודיו לציפויי רכב בראשון לציון', 'הכירו את נקסוס ארט: סטודיו בוטיק להגנת צבע, PPF וציפוי קרמי בראשון לציון. שותפים של PURE PPF, עבודה בשקיפות ובלי הבטחות ריקות.', about, crumbs=[(None, 'הסטודיו')])
    page('/process', 'תהליך הציפוי בנקסוס ארט | מאבחון ועד מסירה', 'שישה שלבים בכל עבודה: אבחון, התאמה, הכנת צבע, יישום, בקרת איכות ומסירה עם הוראות תחזוקה.', process, crumbs=[(None, 'תהליך העבודה')])
    page('/pricing', 'כמה עולה ציפוי לרכב? מה קובע את המחיר | Nexus Art', 'מה משפיע על מחיר PPF, ציפוי ננו קרמי, פוליש ודיטיילינג, ואיך מקבלים הצעה מדויקת ומפורטת לרכב שלכם.', pricing, crumbs=[(None, 'מחירים')])
    page('/gallery', 'עבודות: PPF, ציפוי ודיטיילינג | Nexus Art ראשון לציון', 'תמונות וסרטונים אמיתיים מהסטודיו: התקנות PPF, הכנת צבע ועבודות על מרצדס, טסלה ועוד.', gallery, crumbs=[(None, 'עבודות')])
    fq = {}
    def fb():
        b, allq = faq(); fq['q'] = allq; return b
    CUR['path'] = '/faq'; body = fb()
    page('/faq', 'שאלות ותשובות על ציפוי לרכב | Nexus Art', 'שאלות נפוצות על PPF, ציפוי ננו קרמי, פוליש, דיטיילינג, מחירים וזמני עבודה, עם תשובות ישירות.', body, crumbs=[(None, 'שאלות נפוצות')],
         schema=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a)}} for q, a in fq['q']]}])
    page('/contact', 'צור קשר | נקסוס ארט ראשון לציון | 052-440-1505', 'צרו קשר עם נקסוס ארט: וואטסאפ וטלפון 052-440-1505, דוד סחרוב 3 ראשון לציון. ייעוץ והצעת מחיר בלי התחייבות.', contact, crumbs=[(None, 'צור קשר')])
    page('/send-car-photos', 'שלחו תמונות של הרכב לייעוץ | Nexus Art', 'שלחו 2-3 תמונות של הרכב בוואטסאפ וקבלו המלצה להגנת צבע: PPF, ציפוי קרמי או פוליש. בלי לנסוע ובלי התחייבות.', send_photos, crumbs=[(None, 'שליחת תמונות')])
    for p, (t, m) in LEGAL.items():
        page(p, t + ' | Nexus Art', t + ' של אתר נקסוס ארט.', lambda t=t, m=m, p=p: phero([(None, t)], t, 'עודכן: 14.12.2026', ctas=False) + f'<section class="band-paper"><div class="wrap"><article class="prose">{md(m)}</article></div></section>', crumbs=[(None, t)])
