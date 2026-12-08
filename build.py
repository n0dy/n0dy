import base64, io, re, os
from fontTools import subset
from fontTools.ttLib import TTFont

# Edit the text below and commit: GitHub Actions rebuilds the images in /assets.

FONT = 'node_modules/@fontsource/press-start-2p/files/press-start-2p-latin-400-normal.woff2'
ICONS = 'node_modules/pixelarticons/svg/'
# Run twice: `python build.py` (dark) and `THEME=light python build.py` (light, files end in -light.svg).
THEME = os.environ.get('THEME', 'dark')
RED, ONRED, GREY = '#c81414', '#ffffff', '#bdbdb8'
if THEME == 'light':
    BG, LIGHT, WHITE, LINE, TRACK, SUFFIX = '#f4f4ef', '#6b6b66', '#1a1a1c', '#d6d6d1', '#d6d6d1', '-light'
else:
    BG, LIGHT, WHITE, LINE, TRACK, SUFFIX = '#121214', '#a9a9a5', '#f2f2ee', '#3a3a3e', '#2a2a2e', ''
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
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">'
            f'{font_css(texts)}{body}</svg>')


def save(name, s):
    name = name.replace('.svg', SUFFIX + '.svg')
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
{T(58, 100, 'LOADING...', 8, '#a9a9a5')}
<rect x="58" y="110" width="132" height="10" fill="none" stroke="#a9a9a5" stroke-width="2"/>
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
{T(282, 172, 'PRESS START', 12, ONRED)}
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
{T(x+20, 29, title, 12, ONRED)}'''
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
    c2 += f'<rect x="{bx}" y="{y}" width="56" height="20" fill="{RED if on else TRACK}"/>'
    c2 += f'<rect x="{bx + (34 if on else 4)}" y="{y+4}" width="18" height="12" fill="{ONRED if on else LIGHT}"/>'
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
{T(34, 21, 'DINO', 12, ONRED)}
<g clip-path="url(#c1)">{T(30, 66, l1, 10, WHITE)}</g>
<g clip-path="url(#c2)">{T(30, 92, l2, 10, WHITE)}</g>
<polygon points="790,104 806,104 798,114" fill="{RED}" opacity="0"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="0.9s" begin="5s" repeatCount="indefinite"/></polygon>
'''
save('note.svg', svg(W, H, body, ''.join(t)))

# ---------- github stats (live, refreshed daily) ----------
import json, urllib.request

USER = 'n0dy'


def gql(query, variables):
    req = urllib.request.Request('https://api.github.com/graphql',
                                 data=json.dumps({'query': query, 'variables': variables}).encode(),
                                 headers={'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN']})
    return json.load(urllib.request.urlopen(req))['data']['user']


def rest(path):
    req = urllib.request.Request('https://api.github.com' + path,
                                 headers={'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN']})
    return json.load(urllib.request.urlopen(req))


def github_stats(user):
    u = gql('query($u:String!){user(login:$u){contributionsCollection{contributionYears} '
            'repositories(ownerAffiliations:OWNER,first:100){nodes{languages(first:10){edges{size node{name}}}}}}}', {'u': user})
    years = u['contributionsCollection']['contributionYears']
    total, best = 0, 0
    for y in years:
        c = gql('query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t)'
                '{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}',
                {'u': user, 'f': f'{y}-01-01T00:00:00Z', 't': f'{y}-12-31T23:59:59Z'})
        cal = c['contributionsCollection']['contributionCalendar']
        total += cal['totalContributions']
        best = max([best] + [d['contributionCount'] for w in cal['weeks'] for d in w['contributionDays']])
    langs = {}
    for repo in u['repositories']['nodes']:
        for e in repo['languages']['edges']:
            langs[e['node']['name']] = langs.get(e['node']['name'], 0) + e['size']
    top = TOP_LANGUAGE or (max(langs, key=langs.get) if langs else '-')
    return [('git-commit', f'{total:,}', 'CONTRIBUTIONS'),
            ('calendar', str(len(years)), 'YEARS ON GITHUB'),
            ('users', str(ORGANIZATIONS or len(rest(f'/users/{user}/orgs'))), 'ORGANIZATIONS'),
            ('code', top.upper(), 'TOP LANGUAGE'),
            ('trophy', str(best), 'BEST DAY')]


# Your public repos are mostly old C# projects, so this is set by hand.
# Set to None to compute it from your public repos instead.
TOP_LANGUAGE = 'TypeScript'

# Your org memberships are private, so GitHub reports 0. Set to None to count public ones.
ORGANIZATIONS = 7

if os.environ.get('GITHUB_TOKEN'):
    stats = github_stats(USER)
else:  # local preview
    stats = [('git-commit', '4,987', 'CONTRIBUTIONS'), ('calendar', '9', 'YEARS ON GITHUB'),
             ('users', '7', 'ORGANIZATIONS'), ('code', 'TYPESCRIPT', 'TOP LANGUAGE'), ('trophy', '48', 'BEST DAY')]

t = []
body = f'<rect width="830" height="100" fill="{GREY}"/><rect x="6" y="6" width="818" height="88" fill="{BG}"/>'
cw = 818 / len(stats)
for i, (ic, v, label) in enumerate(stats):
    x = 6 + i * cw
    if i:
        body += f'<rect x="{x:.0f}" y="24" width="2" height="52" fill="{LINE}"/>'
    body += icon(ic, x + 12, 40, 20) + T(x + 40, 52, v, 12, WHITE) + T(x + 40, 70, label, 7, LIGHT)
save('stats.svg', svg(830, 100, body, ''.join(t)))

# ---------- side quest: NS Reptiles runner ----------
LIZARD = [
    '..................XXXX...',
    '.................XXXXXX..',
    '................XXXX.XXXX',
    'XX.........XXXXXXXXXXXXX.',
    '.XXX....XXXXXXXXXXXXXX...',
    '...XXXXXXXXXXXXXXXXXX....',
    '.....XXXXXXXXXXXXX.......',
]
LEGS_A = ['......XX......XX.........', '.....XX........XX........']
LEGS_B = ['.......XX....XX..........', '........XX....XX.........']
PLANT = ['..X..', '.XX.X', 'X.XXX', '.XXX.', '..X..', '..X..', '.XXX.']


def pixels(rows, color, px=4, dy=0):
    return ''.join(f'<rect x="{c*px}" y="{(r+dy)*px}" width="{px}" height="{px}" fill="{color}"/>'
                   for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == 'X')


t = []
GROUND = 156
D = 3  # seconds per loop
body = f'''<defs><clipPath id="in"><rect x="6" y="6" width="818" height="172"/></clipPath></defs>
<rect width="830" height="184" fill="{GREY}"/>
<rect x="6" y="6" width="818" height="172" fill="{BG}"/>
<g clip-path="url(#in)">
{T(26, 40, 'NS REPTILES', 16, RED)}
{T(26, 60, 'BREEDING REPTILES + CUSTOM TERRARIUMS', 8, LIGHT)}
{T(700, 40, 'HI 02011', 10, LIGHT)}
<rect x="6" y="{GROUND}" width="818" height="2" fill="{LIGHT}"/>
<g fill="{LINE}">{''.join(f'<rect x="{x}" y="{GROUND+8}" width="{6 + x % 3 * 4}" height="2"/>' for x in range(0, 1700, 46))}
<animateTransform attributeName="transform" type="translate" from="0 0" to="-874 0" dur="{D}s" repeatCount="indefinite"/></g>
<g transform="translate(830 {GROUND - 28})">{pixels(PLANT, '#7a8a5a')}
<animateTransform attributeName="transform" type="translate" values="830 {GROUND-28};-40 {GROUND-28}" dur="{D}s" repeatCount="indefinite"/></g>
<g>
<animateTransform attributeName="transform" type="translate" values="80 {GROUND-36};80 {GROUND-36};80 {GROUND-80};80 {GROUND-36};80 {GROUND-36}"
 keyTimes="0;.72;.8;.88;1" dur="{D}s" repeatCount="indefinite"/>
{pixels(LIZARD, WHITE)}
<rect x="80" y="8" width="4" height="4" fill="{RED}"/>
<g>{pixels(LEGS_A, WHITE, dy=7)}<animate attributeName="opacity" values="1;0" calcMode="discrete" dur=".24s" repeatCount="indefinite"/></g>
<g opacity="0">{pixels(LEGS_B, WHITE, dy=7)}<animate attributeName="opacity" values="0;1" calcMode="discrete" dur=".24s" repeatCount="indefinite"/></g>
</g>
</g>
'''
save('sidequest.svg', svg(830, 184, body, ''.join(t)))
