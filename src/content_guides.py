import guides_b, guides_c
from guides_a import G
GBY = {x['slug']: x for x in G}
guides_b.GBY.clear(); guides_b.GBY.update(GBY)
GUIDES = G
CATS = ['PPF', 'ננו קרמי', 'פוליש ודיטיילינג', 'רכב חדש', 'יוקרה וחשמליים', 'תחזוקה', 'טעויות נפוצות', 'מחירים']
