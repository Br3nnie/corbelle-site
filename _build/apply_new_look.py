"""Puts the articles, the article list and the legal pages into the current design.

Usage: python3 _build/apply_new_look.py .
Run it after build_articles.py, build_legal.py, or build_meta.py, which
still write the old layout. Pages already converted get the current menu and footer.
The menu and footer come from contact.html, so edit them there.
"""
import os, re, sys
os.chdir(sys.argv[1] if len(sys.argv) > 1 else '.')

ARTICLES = ['five-manual-jobs', 'tuesday-strategy', 'busy-is-a-symptom', 'chatgpt-padded-quote', 'who-sees-the-ai-bill']
PAGES = ARTICLES + ['insights', 'privacy', 'terms', 'cookies']
CAL = 'https://cal.com/brennie/30min'
contact = open('contact.html', encoding='utf-8').read()
TOP = contact[contact.index('<div class="Q">'):contact.index('<main')].replace(' aria-current="page"', '')
END = contact[contact.index('</main>'):contact.index('</body>')]
FONTS = re.search(r'<link href="https://fonts[^>]*>', contact)[0]
ASSETS = re.search(r'<link rel="stylesheet" href="site\.css[^>]*>\n<script src="site\.js[^>]*></script>', contact)[0]

HELP = f'''<aside class="aside">
      <h2>Got a decision like this?</h2>
      <p>Bring it to a 30-minute call. We'll work out if the problem is worth fixing.</p>
      <a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a 30-minute call</a>
      <a class="tl" href="proof.html">See the proof</a>
    </aside>'''
CLOSE = f'''<section class="bye sm"><div class="w"><h2>Rather talk it through?</h2><p class="ld">Thirty minutes. Tell us the problem and who it’s hurting.</p><p class="act"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a 30-minute call</a><a class="tl" href="contact.html">Send a message</a></p></div></section>'''


def posts(b):
    """Article links as plain rows: title, one line, date. No stock photos."""
    rows = re.findall(r'<a class="post" href="([^"]+)">.*?<div class="meta"><span class="tag">(.*?)</span>(.*?)</div><h([23])>(.*?)</h[23]><p>(.*?)</p>', b, flags=re.S)
    return '<div class="posts">' + ''.join(
        f'<a class="post" href="{u}"><h{n}>{t}</h{n}><div><p>{d}</p><span class="meta">{tag} · {when}</span></div></a>' for u, tag, when, n, t, d in rows) + '</div>'


def convert(name, b):
    """Turns the layout written by build_articles.py, build_legal.py or the old design into the current one."""
    b = re.sub(r' style="[^"]*"', '', b)
    b = re.sub(r'\s*<p class="eyebrow">.*?</p>', '', b)
    b = b.replace('<header class="page-hero">', '<section class="page-hero">').replace('</header>', '</section>')
    b = b.replace('<p class="sub">', '<p class="ld">').replace('class="wrap', 'class="w')
    hero = re.search(r'<section class="page-hero">(.*?)</section>', b, flags=re.S)[1]
    if name in ARTICLES:
        hero = re.sub(r'<p class="crumbs">.*?</p>', '<p class="crumbs"><a href="insights.html">All articles</a></p>', hero, flags=re.S)
    else:
        hero = re.sub(r'\s*<p class="crumbs">.*?</p>', '', hero, flags=re.S)
    if name in ARTICLES:
        hero = hero.replace('<h1>', '<h1 class="lg">')
    out = f'<section class="ph">{hero}</section>\n\n'
    if name == 'insights':
        hero = re.sub(r'<p class="ld">.*?</p>', '<p class="ld">Short reads on buying technology, fixing the problem first and knowing what it costs.</p>', out, flags=re.S)
        lst = posts(b).replace('<h3>', '<h2>').replace('</h3>', '</h2>')
        return hero + f'<section class="sec"><div class="w">{lst}</div></section>\n\n' + CLOSE
    art = re.search(r'<article class="article.*?</article>', b, flags=re.S)[0]
    art = re.sub(r'<figure class="article-figure">.*?</figure>\s*', '', art, flags=re.S)
    if name not in ARTICLES:
        return out + f'<section class="sec"><div class="w">\n{art}\n</div></section>'
    art = art.replace('a free time audit is for', 'a 30-minute call is for')
    more = b[b.index('Keep reading'):]
    return out + f'<section class="sec"><div class="w read">\n{art}\n    {HELP}\n</div></section>\n\n<section class="sec pale"><div class="w"><h2>Keep reading</h2>{posts(more)}<a class="tl" href="insights.html">All articles</a></div></section>'


def body_of(name, s):
    if '<main id="main">' in s:
        body = s[s.index('<main id="main">') + len('<main id="main">'):s.index('</main>')].strip()
        if 'class="page-hero"' not in body:
            return body          # already in the current look
        return convert(name, body)
    start = s.index('</script>', s.index('</nav>')) + len('</script>')
    return convert(name, s[start:s.index('<footer>')].strip())


for name in PAGES:
    f = name + '.html'
    s = open(f, encoding='utf-8').read()
    body = body_of(name, s)
    head = s[:s.index('</head>')]
    head = re.sub(r'<link href="https://fonts\.googleapis[^>]*>', lambda _: FONTS, head)
    head = re.sub(r'<link rel="stylesheet" href="(redesign|site)\.css[^>]*>(\n<script src="site\.js[^>]*></script>)?', lambda _: ASSETS, head)
    head = re.sub(r'(name="theme-color" content=")#\w+', r'\1#0B181C', head)
    open(f, 'w', encoding='utf-8').write(f'{head}</head>\n<body>\n{TOP}<main id="main">\n{body}\n{END}</body>\n</html>\n')
print('new look applied to', len(PAGES), 'pages')

# Pages served from another address (/aicost, /thankyou, any missing page) need links from the site root.
STANDALONE = ['tools.html', 'aicost.html', 'costofinaction.html', 'performance_ceiling.html', 'thankyou/index.html', '404.html']
root = lambda t: re.sub(r'(href|src)="(?![a-z]+:|/|#)([^"]+)"', r'\1="/\2"', t)
for f in STANDALONE:
    s = open(f, encoding='utf-8').read()
    for name, part in (('top', TOP + '<main id="main">'), ('end', END.strip())):
        s = re.sub(f'<!-- {name}:start -->.*?<!-- {name}:end -->', lambda _: f'<!-- {name}:start -->{root(part)}<!-- {name}:end -->', s, flags=re.S)
    s = re.sub(r'/site\.css\?v=\d+', '/' + re.search(r'site\.css\?v=\d+', ASSETS)[0], s)
    s = re.sub(r'/site\.js\?v=\d+', '/' + re.search(r'site\.js\?v=\d+', ASSETS)[0], s)
    open(f, 'w', encoding='utf-8').write(s)
print('menu and footer on', len(STANDALONE), 'standalone pages')
