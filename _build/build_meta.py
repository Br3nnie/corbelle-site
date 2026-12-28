"""Adds description, canonical, Open Graph / Twitter tags and favicon to every page.
Usage: python3 tools/build_meta.py <site dir>"""
import re, os, sys, glob, html
os.chdir(sys.argv[1])
SITE = 'https://www.corbelle.ai'
A = 'assets/'
OG_IMG = SITE + '/assets/og-corbelle.jpg'

DESC = {
 'index.html': 'Corbelle helps UK owner-led businesses find the hours lost to manual work and give them back. Fixed price, people first, no new system you don\'t need.',
 'ai-adoption.html': 'Practical AI for owner-led businesses. Fix the process first, then use AI where it saves time, with simple rules your team understands.',
 'about.html': 'Corbelle is a London-based business optimisation practice founded by Brendan Ellis, ACCA Fellow and former Head of Data.',
 'enquiry-sent.html': 'Thanks for getting in touch with Corbelle. You will hear back within one working day.',
}

for f in sorted(glob.glob('*.html')):
    s = open(f).read()
    if 'redesign.css' not in s or f == '404.html':  # 404 is built by build_404.py, never canonical
        continue  # leave the older standalone tool pages alone
    head_end = s.index('</head>')
    head = s[:head_end]
    # strip anything we manage, then re-add
    m = re.search(r'<meta name="description" content="([^"]*)"\s*/?>', head)
    desc = DESC.get(f) or (html.unescape(m.group(1)) if m else 'Corbelle: business optimisation for UK owner-led businesses.')
    head = re.sub(r'\n?<!-- meta:start -->.*?<!-- meta:end -->', '', head, flags=re.S)
    head = re.sub(r'\s*<meta name="description"[^>]*>', '', head)
    title = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
    url = SITE + '/' + ('' if f == 'index.html' else f)
    e = lambda x: html.escape(x, quote=True)
    block = f'''
<!-- meta:start -->
<meta name="description" content="{e(desc)}" />
<link rel="canonical" href="{url}" />
<link rel="icon" href="{A}favicon.svg" type="image/svg+xml" />
<meta name="theme-color" content="#163A5F" />
<meta property="og:type" content="{'article' if 'byline' in s else 'website'}" />
<meta property="og:site_name" content="Corbelle" />
<meta property="og:title" content="{e(title)}" />
<meta property="og:description" content="{e(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE + '/assets/insights/' + f.replace('.html','.jpg') if os.path.exists('assets/insights/' + f.replace('.html','.jpg')) else OG_IMG}" />
<meta name="twitter:card" content="summary_large_image" />
<!-- meta:end -->'''
    head = head.replace('</title>', '</title>' + block, 1)
    s = head + s[head_end:]
    open(f, 'w').write(s)
print('meta added to', sum('redesign.css' in open(x).read() for x in glob.glob('*.html')), 'pages')
