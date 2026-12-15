import guides_b, guides_c, guides_d
from guides_a import G
GBY = {x['slug']: x for x in G}
guides_b.GBY.clear(); guides_b.GBY.update(GBY)
GUIDES = G
CATS = ['PPF', 'ננו קרמי', 'פוליש ודיטיילינג', 'רכב חדש', 'יוקרה וחשמליים', 'תחזוקה', 'טעויות נפוצות', 'מחירים', 'לפי דגם']
# cross-link existing guides to the model pages
for _s, _add in {'tesla-coating': ['tesla-model-3-ppf', 'tesla-model-y-ppf'], 'ev-protection': ['byd-atto-3-ppf', 'ioniq-5-ppf', 'mg4-ppf', 'byd-seal-ppf'],
                 'luxury-coating': ['mercedes-ppf-ceramic'], 'black-car-care': ['mercedes-ppf-ceramic'], 'front-only': ['corolla-cross-ppf']}.items():
    if _s in GBY: GBY[_s]['related'] = GBY[_s]['related'] + [a for a in _add if a not in GBY[_s]['related']]
