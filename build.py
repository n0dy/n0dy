import base64, io, re, os
from fontTools import subset
from fontTools.ttLib import TTFont

# Edit the text below and commit: GitHub Actions rebuilds the images in /assets.

FONT = 'node_modules/@fontsource/press-start-2p/files/press-start-2p-latin-400-normal.woff2'
ICONS = 'node_modules/pixelarticons/svg/'
RED, BG, GREY, LIGHT, WHITE, LINE = '#c81414', '#121214', '#bdbdb8', '#a9a9a5', '#f2f2ee', '#3a3a3e'
os.makedirs('assets', exist_ok=True)


def font_css(text):
    f = TTFont(FONT)
    s = subset.Subsetter()
    s.populate(text=''.join(sorted(set(text))) + ' ')
    s.subset(f)
    f.flavor = 'woff2'
    b = io.BytesIO(); f.save(b)
    data = base64.b64encode(b.getvalue()).decode()
    return f"<style>@font-face{{font-family:P;src:url(data:font/woff2;base64,{data}) format('woff2')}}text{{font-family:P,monospace}}</style>"


def icon(name, x, y, size=24, color=RED):
    src = open(ICONS + name + '.svg').read()
    paths = ''.join(re.findall(r'<path[^>]*/>', src))
    k = size / 24
    return f'<g transform="translate({x} {y}) scale({k})" fill="{color}">{paths}</g>'


def svg(w, h, body, texts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{font_css(texts)}{body}</svg>')


def save(name, s):
    open('assets/' + name, 'w').write(s)
    print(name, len(s))


# ---------- header ----------
t = []
def T(x, y, s, size, color, extra=''):
    t.append(s)
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{s}</text>'

scan = ''.join(f'<rect x="46" y="{40+i*4}" width="156" height="2" fill="#000" opacity=".35"/>' for i in range(27))
body = f'''
<rect width="830" height="220" fill="{BG}"/>
<rect x="24" y="20" width="200" height="160" fill="{GREY}"/>
<rect x="24" y="20" width="200" height="6" fill="#d6d6d1"/>
<rect x="24" y="174" width="200" height="6" fill="#8f8f8a"/>
<rect x="38" y="32" width="172" height="124" fill="#2a2a2a"/>
<rect x="46" y="40" width="156" height="108" fill="#0b0b0c"/>
{T(58, 76, 'N0DY/OS', 14, RED)}
{T(58, 100, 'LOADING...', 8, LIGHT)}
<rect x="58" y="110" width="132" height="10" fill="none" stroke="{LIGHT}" stroke-width="2"/>
<rect x="61" y="113" width="0" height="4" fill="{RED}"><animate attributeName="width" values="0;126;126" keyTimes="0;.7;1" dur="3s" repeatCount="indefinite"/></rect>
{T(58, 140, 'READY_', 8, RED)}
{scan}
<rect x="186" y="162" width="10" height="6" fill="{RED}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></rect>
<rect x="96" y="180" width="56" height="12" fill="#8f8f8a"/>
<rect x="72" y="192" width="104" height="8" fill="{GREY}"/>
{T(264, 70, 'DINO BATA', 30, WHITE)}
{T(266, 104, 'SOFTWARE ENGINEER', 12, LIGHT)}
{T(266, 128, 'AI &amp; CLOUD // SERBIA', 12, LIGHT)}
<rect x="266" y="150" width="190" height="34" fill="{RED}"/>
<rect x="266" y="180" width="190" height="4" fill="#7a0d0d"/>
{T(282, 172, 'PRESS START', 12, WHITE)}
<rect x="470" y="160" width="12" height="14" fill="{RED}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect>
'''
save('header.svg', svg(830, 220, body, ''.join(t).replace('&amp;', '&')))

# ---------- cards: status + settings ----------
t = []
def card(x, title, rows):
    h = 56 + 8 * 34 + 10
    out = f'''<rect x="{x}" y="0" width="405" height="{h}" fill="{GREY}"/>
<rect x="{x+6}" y="6" width="393" height="{h-12}" fill="{BG}"/>
<rect x="{x+6}" y="6" width="393" height="34" fill="{RED}"/>
{T(x+20, 29, title, 12, WHITE)}'''
    return out, h

status_rows = [('user', 'PLAYER', 'DINO BATA'), ('gamepad', 'CLASS', 'SOFTWARE ENG.'), ('zap', 'SPEC', 'AI &amp; CLOUD'),
               ('map-pin', 'REGION', 'SERBIA'), ('trophy', 'SINCE', '2011'), ('code', 'MAIN', 'TS / PYTHON'),
               ('smartphone', 'PLATFORM', 'WEB + MOBILE'), ('heart', 'SIDE QUEST', 'REPTILES')]
c1, h = card(0, 'STATUS', status_rows)
for i, (ic, k, v) in enumerate(status_rows):
    y = 56 + i * 34
    c1 += icon(ic, 20, y, 20) + T(52, y + 15, k, 9, LIGHT) + T(176, y + 15, v, 9, WHITE)

set_rows = [('WEB APPS', 1), ('MOBILE APPS', 1), ('AI PIPELINES', 1), ('AWS CLOUD', 1), ('BACKEND &amp; API', 1),
            ('E-COMMERCE', 1), ('AUTOMATION', 1), ('BORING SITES', 0)]
c2, _ = card(425, 'SETTINGS', set_rows)
for i, (k, on) in enumerate(set_rows):
    y = 56 + i * 34
    c2 += T(445, y + 15, k, 9, WHITE if on else LIGHT)
    bx = 735
    c2 += f'<rect x="{bx}" y="{y}" width="56" height="20" fill="{RED if on else "#2a2a2e"}"/>'
    c2 += f'<rect x="{bx + (34 if on else 4)}" y="{y+4}" width="18" height="12" fill="{WHITE if on else LIGHT}"/>'
    c2 += T(bx - 40, y + 15, 'ON' if on else 'OFF', 8, RED if on else LIGHT)
save('cards.svg', svg(830, h, c1 + c2, ''.join(t).replace('&amp;', '&')))

# ---------- section headers ----------
for fname, ic, label in [('h-inventory.svg', 'archive', 'INVENTORY'), ('h-sidequest.svg', 'flag', 'SIDE QUEST'),
                         ('h-stats.svg', 'chart-bar-big', 'STATS'), ('h-continue.svg', 'power', 'CONTINUE?')]:
    t = []
    tw = len(label) * 14
    body = icon(ic, 0, 8, 24) + T(36, 30, label, 14, RED) + f'<rect x="{36 + tw + 16}" y="19" width="{830 - (36 + tw + 16)}" height="4" fill="{LINE}"/>'
    save(fname, svg(830, 40, body, ''.join(t)))

# ---------- note dialog ----------
t = []
l1 = 'Coding since 2011. Started with CS 1.6 mods and SA-MP servers,'
l2 = 'now building web apps, mobile apps and AI pipelines on AWS.'
W, H = 830, 132
body = f'''
<defs>
<clipPath id="c1"><rect x="0" y="0" width="0" height="132"><animate attributeName="width" from="0" to="830" begin="0.3s" dur="2.4s" fill="freeze"/></rect></clipPath>
<clipPath id="c2"><rect x="0" y="0" width="0" height="132"><animate attributeName="width" from="0" to="830" begin="2.7s" dur="2.2s" fill="freeze"/></rect></clipPath>
</defs>
<rect x="0" y="16" width="{W}" height="{H-16}" fill="{GREY}"/>
<rect x="6" y="22" width="{W-12}" height="{H-28}" fill="{BG}"/>
<rect x="20" y="0" width="92" height="30" fill="{RED}"/>
<rect x="20" y="26" width="92" height="4" fill="#7a0d0d"/>
{T(34, 21, 'DINO', 12, WHITE)}
<g clip-path="url(#c1)">{T(30, 66, l1, 10, WHITE)}</g>
<g clip-path="url(#c2)">{T(30, 92, l2, 10, WHITE)}</g>
<polygon points="790,104 806,104 798,114" fill="{RED}" opacity="0"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="0.9s" begin="5s" repeatCount="indefinite"/></polygon>
'''
save('note.svg', svg(W, H, body, ''.join(t)))


# ---------- contribution stats (live from GitHub, refreshed daily) ----------
import json, urllib.request, datetime


def gql(query, variables):
    req = urllib.request.Request('https://api.github.com/graphql',
                                 data=json.dumps({'query': query, 'variables': variables}).encode(),
                                 headers={'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN']})
    return json.load(urllib.request.urlopen(req))['data']


def contributions(user):
    years = gql('query($u:String!){user(login:$u){contributionsCollection{contributionYears}}}',
                {'u': user})['user']['contributionsCollection']['contributionYears']
    total, days = 0, {}
    for y in years:
        cal = gql('query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t)'
                  '{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}',
                  {'u': user, 'f': f'{y}-01-01T00:00:00Z', 't': f'{y}-12-31T23:59:59Z'})['user']['contributionsCollection']['contributionCalendar']
        total += cal['totalContributions']
        for w in cal['weeks']:
            for d in w['contributionDays']:
                days[d['date']] = d['contributionCount']
    day = datetime.date.today()
    if not days.get(day.isoformat()):
        day -= datetime.timedelta(days=1)
    streak = 0
    while days.get(day.isoformat()):
        streak += 1
        day -= datetime.timedelta(days=1)
    return total, streak


if os.environ.get('GITHUB_TOKEN'):
    total, streak = contributions('n0dy')
else:
    total, streak = int(os.environ.get('TOTAL', 4976)), int(os.environ.get('STREAK', 2))

t = []
body = f'''<rect width="830" height="110" fill="{GREY}"/>
<rect x="6" y="6" width="818" height="98" fill="{BG}"/>
<rect x="414" y="24" width="2" height="62" fill="{LINE}"/>
{icon('git-commit', 30, 31, 48)}
{T(98, 56, f'{total:,}', 22, WHITE)}
{T(98, 80, 'TOTAL CONTRIBUTIONS', 9, LIGHT)}
{icon('fire', 444, 31, 48)}
{T(512, 56, str(streak), 22, WHITE)}
{T(512, 80, 'DAY STREAK', 9, LIGHT)}
'''
save('stats.svg', svg(830, 110, body, ''.join(t)))
