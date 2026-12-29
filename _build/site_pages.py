"""The single list of www.corbelle.ai pages: public (sitemap + structured data) or hidden (noindex).
Add every new page here; build_seo.py fails if a page is missing."""

# file: (canonical path, title, description or None to keep the page's own)
# Redesign pages: build_meta.py manages description + canonical; only the title is set here.
REDESIGN = {
 'index.html':               ('/', 'Corbelle: good technology decisions for owners and partners'),
 'cfo-test.html':            ('/cfo-test.html', 'The CFO Test: is it worth the money? | Corbelle'),
 'proof.html':               ('/proof.html', 'Proof: what changed for our clients | Corbelle'),
 'contact.html':             ('/contact.html', 'Contact Corbelle'),
 'ai-adoption.html':         ('/ai-adoption.html', 'AI Activation, Executive Training and Adoption | Corbelle'),
 'about.html':               ('/about.html', 'About Brendan Ellis and Corbelle'),
 'insights.html':            ('/insights.html', 'Articles on technology, process and AI | Corbelle'),
 'tools.html':               ('/tools.html', 'Tools: put a number on it | Corbelle'),
 'five-manual-jobs.html':    ('/five-manual-jobs.html', '5 manual jobs every growing business still does — Corbelle'),
 'tuesday-strategy.html':    ('/tuesday-strategy.html', 'You need a Tuesday strategy, not an AI strategy — Corbelle'),
 'busy-is-a-symptom.html':   ('/busy-is-a-symptom.html', "Busy isn't a badge. It's a symptom. — Corbelle"),
 'chatgpt-padded-quote.html':('/chatgpt-padded-quote.html', 'Before you approve a ChatGPT-padded tech quote — Corbelle'),
 'who-sees-the-ai-bill.html':('/who-sees-the-ai-bill.html', 'Who sees the AI bill? — Corbelle'),
 'privacy.html':             ('/privacy.html', 'Privacy policy — Corbelle'),
 'terms.html':               ('/terms.html', 'Website terms — Corbelle'),
 'cookies.html':             ('/cookies.html', 'Cookie policy — Corbelle'),
}

# Older standalone pages and funnels: this script manages title, description, canonical, robots.
LEGACY = {
 'aicost.html': ('/aicost', 'AI Implementation Cost Validator — Corbelle', None),
 'costofinaction.html': ('/costofinaction', 'Cost of Inaction Diagnostic — Corbelle',
    'Put a board-level financial frame around deferring a technology investment, before operating drag, risk and lost growth force the decision.'),
 'magneticleadership.html': ('/magneticleadership', 'Magnetic Leadership tool — Corbelle',
    'A Corbelle tool for leaders who want to build trust, presence and influence with their team and board.'),
 'performance_ceiling.html': ('/performance-ceiling', 'The Performance Ceiling: research paper — Corbelle',
    "Why performance and fitness brands are about to repeat financial services' most expensive technology mistakes, and how to avoid them."),
 'programme/index.html': ('/programme/', 'The Leadership Credibility Programme — Corbelle',
    'A 90-day partnership for senior leaders who have the title and are ready to own it: board presentations, hard conversations and decisions.'),
}

# Hidden from search: noindex, never in the sitemap.
NOINDEX = {
 '404.html': 'noindex',                     # menu and footer from apply_new_look.py
 'enquiry-sent.html': 'noindex',            # thank-you page (tag already in page)
 'thankyou/index.html': 'noindex',
}
