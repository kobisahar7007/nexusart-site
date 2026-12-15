"""Animated inline logo for the home hero: tag-style build, drips, film sheen, idle glitch."""
import re, os
_s = open(os.path.join(os.path.dirname(__file__), 'static', 'logo.svg'), encoding='utf-8').read()
_P = {f: d for f, d in re.findall(r'<path fill="([^"]+)" d="([^"]+)"', _s)}

def _subs(d):
    out = []
    for p in ['M' + x for x in d.split('M') if x.strip()]:
        n = list(map(float, re.findall(r'-?\d+\.?\d*', p)))
        out.append((p.strip(), min(n[0::2]), min(n[1::2])))
    return out

def _group(color):
    g = {}
    for p, x0, y0 in _subs(_P[color]):
        if color == '#ffd400':
            k = 'n' if x0 < 300 else ('sm' if y0 < 600 else 'a')
        else:
            k = ('dash' if x0 < 400 else 'e' if x0 < 600 else 'u' if (x0 < 1100 and y0 < 600) else 's' if x0 > 1150
                 else 'line' if y0 < 700 else 'r' if x0 < 1000 else 't')
        g.setdefault(k, []).append(p)
    return {k: ' '.join(v) for k, v in g.items()}

Y, W = _group('#ffd400'), _group('#ffffff')
# order of the "tag": N, smiley, EXUS, underline, A, dash, R, T
SEQ = [('y', 'n', .10), ('y', 'sm', .30), ('w', 'e', .50), ('w', 'u', .62), ('w', 's', .74), ('w', 'line', .86),
       ('y', 'a', .95), ('w', 'dash', 1.05), ('w', 'r', 1.12), ('w', 't', 1.22)]
DRIPS = [('y', 548, 1243, 0), ('y', 185, 1071, 1.3), ('y', 776, 478, 2.1), ('y', 792, 1240, 3.2),
         ('w', 876, 1126, .7), ('w', 1120, 1123, 2.6), ('w', 1221, 674, 1.8)]

def logo_anim(alt):
    pieces = []
    for c, k, t in SEQ:
        d = (Y if c == 'y' else W).get(k)
        if not d: continue
        extra = ' lg-smile' if k == 'sm' else ''
        pieces.append(f'<path class="lg-p lg-{c}{extra}" pathLength="1" style="--t:{t}s" d="{d}"/>')
    drops = ''.join(f'<ellipse class="lg-drop lg-{c}" cx="{x}" cy="{y}" rx="13" ry="18" style="--dd:{dl}s"/>' for c, x, y, dl in DRIPS)
    return f'''<svg class="mark lg" viewBox="154 77 1281 1240" role="img" aria-label="{alt}">
<defs><linearGradient id="lgSheen" x1="0" x2="1" y1="0" y2=".35"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset=".65" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="lgMask" maskUnits="userSpaceOnUse" x="154" y="77" width="1281" height="1240"><use href="#lgCol"/></mask></defs>
<path class="lg-sil" d="{_P['#0b0b0b']}"/>
<g id="lgCol" class="lg-col">{''.join(pieces)}</g>
<g class="lg-drops">{drops}</g>
<g mask="url(#lgMask)"><rect class="lg-sheen" x="-400" y="0" width="700" height="1400" fill="url(#lgSheen)"/></g>
</svg>'''
