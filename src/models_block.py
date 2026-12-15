from build import rel, e
def models_html(title='בחרו את הרכב שלכם', kicker='לפי דגם'):
    from content_guides import GBY
    from guides_d import MODELS
    items = ''.join(f'<a class="model" href="{rel("/guides/"+m)}"><b>{e(GBY[m]["short"])}</b><span>מה לכסות ←</span></a>' for m in MODELS if m in GBY)
    return f'<section class="models-sec"><div class="wrap"><div class="sec-head"><div class="kicker">{kicker}</div><h2 class="d">{title}</h2><p class="lede">איפה כל דגם נפגע בפועל, ומה הגיוני לכסות בו. לא מצאתם את שלכם? שלחו תמונה ונגיד.</p></div><div class="models">{items}<a class="model other" href="{rel("/send-car-photos")}"><b>רכב אחר</b><span>שלחו תמונה ←</span></a></div></div></section>'
