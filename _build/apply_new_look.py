"""Puts the articles, the article list and the legal pages into the new design.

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
ARROW = '<svg viewBox="0 0 28 14" width="28" height="14" aria-hidden="true"><path d="M0 7h26M20 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"></path></svg>'

contact = open('contact.html', encoding='utf-8').read()
TOP = contact[contact.index('<div class="E">'):contact.index('<main')].replace(' aria-current="page"', '')
END = contact[contact.index('</main>'):contact.index('</body>')]
FONTS = re.search(r'<link href="https://fonts[^>]*>', contact)[0]
ASSETS = re.search(r'<link rel="stylesheet" href="site\.css[^>]*>\n<script src="site\.js[^>]*></script>', contact)[0]

HELP = f'''<aside class="article-side">
      <div class="start-box">
        <h2>Got a decision like this?</h2>
        <p>Bring it to a 30-minute call. We'll work out if the problem is worth fixing.</p>
        <a class="bt k" href="{CAL}" target="_blank" rel="noopener">Book a 30-minute call</a>
        <a class="ln" href="proof.html">See the proof{ARROW}</a>
      </div>
    </aside>'''
CLOSE = f'''<section class="end"><div class="w"><h2>Rather talk it through?</h2><div class="tx"><p class="ld">Thirty minutes. Tell us the problem and who it's hurting.</p><a class="bt k" href="{CAL}" target="_blank" rel="noopener">Book a 30-minute call</a><p>Rather write? <a class="ml" href="contact.html">Send a message</a></p></div><div class="sh"><img loading="lazy" src="assets/site/cafe.jpg" width="768" height="1024" alt="Brendan Ellis in a café"></div></div></section>'''


def convert(name, s):
    """Old layout in, new body out."""
    start = s.index('</script>', s.index('</nav>')) + len('</script>')
    b = s[start:s.index('<footer>')].strip()
    b = re.sub(r' style="[^"]*"', '', b)
    b = re.sub(r'\s*<p class="eyebrow">.*?</p>', '', b)
    b = b.replace('<header class="page-hero">', '<section class="page-hero">').replace('</header>', '</section>')
    if name in ARTICLES:
        b = re.sub(r'<p class="crumbs">.*?</p>', '<p class="crumbs"><a href="insights.html">All articles</a></p>', b)
        b = re.sub(r'<aside class="article-side">.*?</aside>', lambda _: HELP, b, flags=re.S)
        b = b.replace('<section class="sand">', '<section class="more">')
        b = re.sub(r'<a class="link-arrow" href="insights.html">.*?</a>', lambda _: f'<a class="ln" href="insights.html">All articles{ARROW}</a>', b)
        b = b.replace('a free time audit is for', 'a 30-minute call is for')
    else:
        b = re.sub(r'\s*<p class="crumbs">.*?</p>', '', b)
    if name == 'insights':
        b = b[:b.index('<section class="tint">')].replace('<section>', '<section class="list">') + CLOSE
        b = re.sub(r'<p class="sub">.*?</p>', '<p class="sub">Short reads on buying technology, fixing the problem first and knowing what it costs.</p>', b)
        b = b.replace('<h3>', '<h2>').replace('</h3>', '</h2>')
    b = b.replace('<p class="sub">', '<p class="ld">')
    return re.sub(r'(<img src="assets/bren-headshot\.jpg")', r'\1 width="76" height="76"', b)


for name in PAGES:
    f = name + '.html'
    s = open(f, encoding='utf-8').read()
    if '<main id="main">' in s:
        body = s[s.index('<main id="main">') + len('<main id="main">'):s.index('</main>')].strip()
    else:
        body = convert(name, s)
    head = s[:s.index('</head>')]
    head = re.sub(r'<link href="https://fonts\.googleapis[^>]*>', lambda _: FONTS, head)
    head = re.sub(r'<link rel="stylesheet" href="(redesign|site)\.css[^>]*>(\n<script src="site\.js[^>]*></script>)?', lambda _: ASSETS, head)
    head = head.replace('content="#163A5F"', 'content="#0B3A43"')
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
