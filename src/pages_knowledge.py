from build import *
from content_guides import G, GBY, CATS

GLOSS = [
 ('PPF', 'Paint Protection Film', 'פילם הגנה שקוף או צבעוני מ-TPU שמודבק על הצבע ומגן עליו פיזית מחצץ ושריטות. [המדריך המלא](/guides/ppf-guide)'),
 ('TPU', 'Thermoplastic Polyurethane', 'החומר שממנו עשויים רוב פילמי ה-PPF המודרניים. גמיש, עמיד, נמתח על קימורים וחוזר לצורתו.'),
 ('ריפוי עצמי', 'Self-Healing', 'תכונה של השכבה העליונה ב-PPF: שריטות עדינות נעלמות בחום של שמש או מים חמים.'),
 ('Top Coat', 'שכבה עליונה', 'השכבה החיצונית של ה-PPF, אחראית על ברק, דחיית מים וריפוי עצמי.'),
 ('עטיפת שוליים', 'Wrapped Edges', 'קיפול הפילם מסביב לקצה החלק, כך שקו הפילם לא נראה ולכלוך לא נכנס מתחתיו.'),
 ('חיתוך ממוחשב', 'Pre-cut / Plotter', 'חיתוך הפילם לפי תבנית דיגיטלית של הדגם, לפני ההתקנה.'),
 ('Bulk', 'התקנה מגליל', 'התקנה מיריעה שלמה עם התאמה ידנית על הרכב, מאפשרת עטיפת שוליים רחבה יותר.'),
 ('Full Front', 'חזית מלאה', 'כיסוי PPF של פגוש, מכסה מנוע מלא, כנפיים קדמיות ומראות. [השוואה](/guides/full-front-vs-full-body)'),
 ('Full Body', 'כיסוי מלא', 'כיסוי PPF של כל החלקים הצבועים ברכב.'),
 ('ציפוי ננו קרמי', 'Ceramic Coating', 'שכבה שקופה דקה על בסיס SiO2 שנקשרת ללכה ומעניקה ברק, דחיית מים ועמידות כימית. [המדריך](/guides/ceramic-guide)'),
 ('SiO2', 'סיליקון דו-חמצני', 'החומר הפעיל העיקרי ברוב הציפויים הקרמיים.'),
 ('9H', 'דרגת קשיות', 'מדד מבחן עפרונות שמופיע בפרסום ציפויים. לא אומר שהציפוי עמיד בשריטות בעולם האמיתי. [למה](/guides/ceramic-scratches)'),
 ('הידרופוביות', 'Hydrophobic', 'תכונת דחיית מים: מים מתגלגלים בטיפות במקום להתפזר.'),
 ('Beading', 'טיפות', 'צורת הטיפות העגולות על צבע מצופה, סימן לציפוי פעיל.'),
 ('Sheeting', 'החלקת מים', 'מים שמחליקים מהמשטח ביריעה, עוד סימן לציפוי פעיל.'),
 ('סילנט', 'Sealant', 'שכבת הגנה סינתטית שמחזיקה חודשים. בין וקס לציפוי קרמי.'),
 ('וקס', 'Wax', 'שעווה שמעניקה ברק חם והגנה קלה לשבועות. [קרמי מול וקס](/guides/ceramic-vs-wax)'),
 ('Topper', 'ספריי תחזוקה', 'מוצר שמחדש את דחיית המים מעל ציפוי קרמי.'),
 ('לכה', 'Clear Coat', 'השכבה השקופה העליונה בצבע הרכב. רוב השריטות שרואים הן בה.'),
 ('פריימר', 'Primer', 'שכבת יסוד מתחת לצבע. שריטה שהגיעה אליה דורשת תיקון צבע.'),
 ('פוליש', 'Polishing / Paint Correction', 'הסרת שכבה דקה מהלכה כדי ליישר פגמים. [מתי צריך](/guides/when-to-polish)'),
 ('הולוגרמות', 'Holograms / Swirls', 'שריטות עדינות מעגליות שנראות בשמש כמו קורי עכביש. נוצרות בעיקר משטיפה לא נכונה.'),
 ('Compound', 'תרכובת חיתוך', 'משחת פוליש אגרסיבית לשלב הראשון בתיקון צבע.'),
 ('Finishing', 'גימור', 'שלב הפוליש העדין שמחזיר בהירות אחרי חיתוך.'),
 ('דואל אקשן', 'Dual Action (DA)', 'מכונת פוליש שמסתובבת ומתנדנדת, בטוחה יחסית ונפוצה בתיקון צבע.'),
 ('רוטרית', 'Rotary', 'מכונת פוליש בסיבוב ישיר, חזקה ודורשת ניסיון.'),
 ('קליי', 'Clay Bar', 'חומר דמוי פלסטלינה שמסיר מזהמים שנדבקו ללכה ולא יורדים בשטיפה.'),
 ('דקונטמינציה', 'Decontamination', 'הסרת מזהמים כימית ומכנית: ברזל, זפת, קליי.'),
 ('מזהמי ברזל', 'Iron Fallout', 'חלקיקי מתכת מבלמים ומסילות שננעצים בצבע. מוסרים בחומר שמגיב איתם.'),
 ('IPA', 'Isopropyl Alcohol', 'אלכוהול לניקוי שמנים ושאריות פוליש לפני ציפוי.'),
 ('מד עובי צבע', 'Paint Depth Gauge', 'מכשיר שמודד עובי צבע ומגלה חלקים שנצבעו מחדש.'),
 ('שיטת שני דליים', 'Two Bucket Method', 'שטיפה עם דלי שמפו ודלי מים לשטיפת הכפפה, כדי לא להחזיר לכלוך לצבע.'),
 ('pH ניטרלי', 'pH Neutral', 'שמפו עדין שלא פוגע בציפויים ובוקס.'),
 ('Etching', 'חריטה', 'סימן קבוע בלכה מלשלשת ציפורים, שרף או כתמי מים שנצרבו. [לשלשת ציפורים](/guides/bird-droppings)'),
 ('Orange Peel', 'קליפת תפוז', 'מרקם גלי בצבע המפעל. קיים כמעט בכל רכב ברמה כלשהי.'),
 ('ויניל', 'Vinyl Wrap', 'פילם PVC לשינוי צבע ומיתוג. הגנה מוגבלת לעומת PPF. [עטיפת ויניל](/services/vinyl-wrap)'),
 ('Chrome Delete', 'השחרת כרום', 'כיסוי חלקי כרום בפילם שחור או בגוון אחר.'),
 ('Piano Black', 'שחור פסנתר', 'פלסטיק שחור מבריק בפנים ובחוץ, נשרט בקלות רבה.'),
 ('צ\'יפ', 'Stone Chip', 'פגיעת אבן קטנה שמסירה צבע עד הפריימר או המתכת.'),
 ('Touch-up', 'מילוי נקודתי', 'מילוי צ\'יפ בצבע תואם לפני PPF או לשיפור מראה.'),
 ('Rockers', 'אדנים', 'החלק התחתון שבין הגלגלים, נפגע מחצץ במיוחד ברכבים חשמליים.'),
]

def guide_page(x):
    def body():
        cr = [('/guides', 'מרכז הידע'), (None, x['short'])]
        t = toc(x['body'])
        hero = f'<section class="phero noimg hex"><div class="wrap"><div>{crumbs_html(cr)}<div class="kicker">{e(x["cat"])}</div><h1 class="d" style="margin-top:14px;font-size:clamp(44px,6.5vw,84px)">{e(x["title"].split(":")[0] if len(x["title"])>60 else x["title"])}</h1><p class="lede">{e(x["desc"])}</p><div class="byline"><span>עודכן: 14.12.2026</span><span>זמן קריאה: {x["mins"]} דקות</span><span>נכתב ונבדק בסטודיו נקסוס ארט</span></div></div></div></section>'
        rel_cards = ''.join(card(GBY[r]) for r in x['related'] if r in GBY)
        fq = f'<h2>שאלות נוספות</h2>' + faq_html(x['faqs']) if x['faqs'] else ''
        art = f'''<section class="band-paper"><div class="wrap art"><article class="prose">{md(x["body"])}{fq}</article><aside class="side">{('<div class="box"><h4>בעמוד הזה</h4><ol>' + ''.join(f'<li><a href="#{a}">{e(b)}</a></li>' for a, b in t) + '</ol></div>') if t else ''}<div class="box dark"><h4>שאלה על הרכב שלכם?</h4><p>שלחו תמונה ודגם, נענה עם המלצה אישית.</p><a class="btn btn-wa" style="width:100%" data-loc="guide-side" href="{wa("היי נקסוס ארט, קראתי את המדריך \""+x["short"]+"\" ויש לי שאלה: ")}">{ICON["wa"]}שאלו בוואטסאפ</a><a class="btn btn-o" style="width:100%;margin-top:10px" href="{rel("/planner")}">איזה ציפוי מתאים לי?</a></div></aside></div></section>'''
        more = f'<section><div class="wrap"><div class="sec-head"><div class="kicker">להמשך קריאה</div><h2 class="d">מדריכים קשורים</h2></div><div class="cards">{rel_cards}</div></div></section>' if rel_cards else ''
        return hero + art + more + lead_form()
    plain = lambda s: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": x['title'][:110], "description": x['desc'], "inLanguage": "he", "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@type": "Organization", "name": "Nexus Art"}, "publisher": {"@id": "https://nexusart.co.il/#business"}, "mainEntityOfPage": SITE['domain'] + '/guides/' + x['slug'], "articleSection": x['cat']}]
    if x['faqs']:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in x['faqs']]})
    tt = x['title'] if len(x['title']) <= 52 else (x['title'].split(':')[0] if len(x['title'].split(':')[0]) <= 52 else x['short'])
    page('/guides/' + x['slug'], tt + ' | Nexus Art', x['desc'], body, crumbs=[('/guides', 'מרכז הידע'), (None, x['short'])], schema=schema, paper=True)

def card(x):
    return f'<a class="card" data-cat="{e(x["cat"])}" href="{rel("/guides/"+x["slug"])}"><span class="cat">{e(x["cat"])}</span><h3>{e(x["title"])}</h3><p>{e(x["desc"])}</p><span class="meta">{x["mins"]} דקות קריאה</span></a>'

PLANNER = '''<div class="planner" id="planner"><div class="pl-prog"></div><div class="pl-body" aria-live="polite"></div></div>'''

def build_all():
    for x in G: guide_page(x)
    # hub
    def hub():
        chips = '<button class="chip" data-c="all" aria-pressed="true">הכל</button>' + ''.join(f'<button class="chip" data-c="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in CATS)
        start = ''.join(card(GBY[s]) for s in ['ppf-vs-ceramic', 'ppf-guide', 'ceramic-guide'])
        return (phero([(None, 'מרכז הידע')], 'מרכז הידע לציפוי והגנת רכב', f'{len(G)} מדריכים מקצועיים, מילון מונחים וכלים אינטראקטיביים. כתוב בגובה העיניים, בלי סיסמאות, כולל מה כל פתרון לא עושה. כדי שתחליטו נכון, גם אם לא תבחרו בנו.', ctas=False,
                      extra=f'<div class="row" style="margin-top:26px"><a class="btn btn-y" href="{rel("/planner")}">מתכנן ההגנה</a><a class="btn btn-o" href="{rel("/glossary")}">מילון מונחים</a><a class="btn btn-o" href="{rel("/maintenance")}">הוראות תחזוקה</a></div>')
                + f'<section class="band-paper"><div class="wrap"><div class="sec-head"><div class="kicker">מתחילים כאן</div><h2 class="d">שלושת המדריכים שכדאי לקרוא ראשונים</h2></div><div class="cards">{start}</div>'
                + f'<div class="sec-head" style="margin-top:72px"><div class="kicker">כל המדריכים</div><h2 class="d">חפשו לפי נושא</h2></div><input class="search" id="gq" type="search" placeholder="חיפוש: PPF, טסלה, שטיפה…" aria-label="חיפוש מדריכים"><div class="chips mt" id="gfilter">{chips}</div><div class="cards mt">{"".join(card(x) for x in G)}</div></div></section>'
                + ask_box() + lead_form())
    page('/guides', 'מרכז הידע: מדריכים לציפוי PPF, ננו קרמי ודיטיילינג | Nexus Art', f'{len(G)} מדריכים מקצועיים על PPF, ציפוי ננו קרמי, פוליש, תחזוקה ומחירים. מרכז הידע של נקסוס ארט, ראשון לציון.', hub, crumbs=[(None, 'מרכז הידע')],
         schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "מרכז הידע", "hasPart": [{"@type": "Article", "headline": x['title'], "url": SITE['domain'] + '/guides/' + x['slug']} for x in G]}])
    # glossary
    def gl():
        items = ''.join(f'<dt data-term id="t{n}">{e(a)}<small>{e(b)}</small></dt><dd>{inline_md(c)}</dd>' for n, (a, b, c) in enumerate(sorted(GLOSS, key=lambda t: t[0])))
        return phero([('/guides', 'מרכז הידע'), (None, 'מילון מונחים')], 'מילון מונחי ציפוי ודיטיילינג', f'{len(GLOSS)} מונחים שתשמעו בכל סטודיו, מ-PPF ועד קליפת תפוז, בהסבר של שורה או שתיים.', ctas=False) + f'<section class="band-paper"><div class="wrap"><input class="search" id="glq" type="search" placeholder="חפשו מונח…" aria-label="חיפוש מונח"><dl class="gloss prose">{items}</dl></div></section>' + lead_form()
    page('/glossary', 'מילון מונחים: PPF, ציפוי קרמי, פוליש ודיטיילינג | Nexus Art', 'מילון מונחי ציפוי רכב בעברית: PPF, TPU, ריפוי עצמי, 9H, הולוגרמות, קליי, Etching ועוד. הסבר קצר וברור לכל מונח.', gl, crumbs=[('/guides', 'מרכז הידע'), (None, 'מילון מונחים')],
         schema=[{"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "מילון מונחי ציפוי רכב", "hasDefinedTerm": [{"@type": "DefinedTerm", "name": a, "alternateName": b, "description": re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', c)} for a, b, c in GLOSS]}])
    # planner
    def pl():
        return phero([(None, 'איזה ציפוי מתאים לי?')], 'איזה ציפוי מתאים לרכב שלכם?', 'ארבע שאלות, פחות מדקה, והמלצה ראשונית מבוססת על איך שאתם באמת משתמשים ברכב. אחר כך אפשר לשלוח לנו תמונה להמלצה מדויקת.', ctas=False) + f'<section><div class="wrap">{PLANNER}</div></section>' + f'<section class="band-coal"><div class="wrap"><div class="sec-head"><div class="kicker">איך אנחנו חושבים</div><h2 class="d">לא כל רכב צריך את אותו טיפול</h2><p class="lede">המתכנן מבוסס על אותן שאלות שאנחנו שואלים בסטודיו. <a href="{rel("/guides/custom-protection")}">קראו איך מתאימים הגנה לפי שימוש</a>.</p></div></div></section>' + lead_form('רוצים המלצה מדויקת?')
    page('/planner', 'איזה ציפוי מתאים לרכב שלי? בדיקת התאמה | Nexus Art', 'ענו על ארבע שאלות על הרכב והשימוש בו, וקבלו המלצה ראשונית: PPF, ציפוי ננו קרמי, פוליש או שילוב. בחינם ובלי התחייבות.', pl, crumbs=[(None, 'איזה ציפוי מתאים לי?')])
    # maintenance
    MT = '''## בשבוע הראשון
- **PPF**: לא שוטפים כשבוע. בועות מים קטנות וכתמים חלביים נעלמים מעצמם. לא לוחצים עליהם.
- **ציפוי קרמי**: לא חושפים למים בזמן שהציפוי מתקשה, לפי ההנחיה שתקבלו במסירה. לא שוטפים בחומרים בשבועות הראשונים.

## שטיפה שוטפת
1. בצל, על צבע קר.
2. שטיפה מקדימה במים או קצף.
3. שיטת שני דליים עם שמפו pH ניטרלי.
4. כפפת מיקרופייבר, מלמעלה למטה.
5. ייבוש במגבת מיקרופייבר עבה או במפוח.

## מה אסור
- שטיפה אוטומטית עם מברשות.
- חומרים אלקליים חזקים, ממסים ומדללים.
- מכונת לחץ מקרוב או בכיוון שולי הפילם.
- פוליש וליטוש על PPF מט או על ציפוי.

## לכלוך מיוחד
- **לשלשת ציפורים, שרף וחרקים**: מנקים כמה שיותר מהר. [איך](/guides/bird-droppings)
- **אבק וחמסין**: לא מנגבים יבש. [איך](/guides/dust-storms)
- **כתמי מים**: מייבשים מיד, לא שוטפים בשמש. [איך](/guides/water-spots)

## כל כמה חודשים
- ספריי תחזוקה לציפוי.
- בדיקה אצלנו אם משהו נראה לא תקין: קצה מתרומם, כתם שלא יורד, ירידה בדחיית המים.

[[cta:משהו לא נראה תקין? שלחו תמונה]]
'''
    def mt():
        return phero([('/guides', 'מרכז הידע'), (None, 'הוראות תחזוקה')], 'איך שומרים על הרכב אחרי ציפוי', 'הוראות התחזוקה שלנו ל-PPF ולציפוי קרמי, במקום אחד. שמרו את העמוד, ותחזרו אליו לפני השטיפה הבאה.', ctas=False) + f'<section class="band-paper"><div class="wrap art"><article class="prose">{md(MT)}</article><aside class="side"><div class="box"><h4>מדריכים מפורטים</h4><ol><li><a href="{rel("/guides/wash-ceramic-car")}">שטיפת רכב מצופה</a></li><li><a href="{rel("/guides/ppf-care")}">שמירה על PPF</a></li><li><a href="{rel("/guides/matte-care")}">רכב מט</a></li><li><a href="{rel("/guides/wrong-washing")}">טעויות שטיפה</a></li></ol></div></aside></div></section>' + lead_form()
    page('/maintenance', 'איך שומרים על הרכב אחרי ציפוי PPF או קרמי | Nexus Art', 'הוראות תחזוקה אחרי PPF וציפוי ננו קרמי: השבוע הראשון, שטיפה נכונה, מה אסור ומה עושים עם לשלשת ציפורים, אבק וכתמי מים.', mt, crumbs=[('/guides', 'מרכז הידע'), (None, 'הוראות תחזוקה')])

def inline_md(s):
    from build import inline
    return inline(s)

def ask_box():
    return f'''<section class="band-coal"><div class="wrap split"><div><div class="kicker">שאלו את המומחה</div><h2 class="d" style="margin:14px 0">יש לכם שאלה שלא מצאתם?</h2><p class="lede">כתבו אותה כאן וקבלו תשובה מיידית מהעוזר הדיגיטלי שלנו, שמבוסס על מרכז הידע. לשאלה על הרכב הספציפי שלכם, הכי טוב לשלוח תמונה בוואטסאפ.</p></div>
<div class="ask" id="ask"><label for="askq" style="font-weight:700">השאלה שלכם</label><textarea id="askq" placeholder="למשל: יש לי רכב לבן בן שנתיים ואני נוסע כל יום לתל אביב, מה כדאי?"></textarea><button class="btn btn-y" type="button">קבלו תשובה</button><div class="out" aria-live="polite"></div><p class="note">תשובות העוזר הן מידע כללי. ההמלצה הסופית ניתנת אחרי בדיקת הרכב.</p></div></div></section>'''
