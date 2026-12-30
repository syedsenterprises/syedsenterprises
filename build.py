#!/usr/bin/env python3
"""Build the rebuilt syedsenterprises.org static site (Hallmark Studio).

Reads the 28 Nov deployed files in ~/workspace/hub-fix/ and the 28 Nov
about page in ~/workspace/hub-about/, and writes a full static site tree
into this directory (~/workspace/hub-redesign-2026-11-29/), ready to deploy
to repo syedsenterprises/syedsenterprises. No deployment happens here.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = Path.home() / "workspace" / "hub-fix"
ABOUT_SRC = Path.home() / "workspace" / "hub-about" / "about.html"

SITE = "https://syedsenterprises.org"
EMAIL = "syedsinterprises@gmail.com"
LASTMOD = "2026-12-03"

NAV = [
    ("Ventures", "/ventures/", "ventures"),
    ("Products", "/products/", "products"),
    ("Services", "/services/", "services"),
    ("Roadmap", "/roadmap/", "roadmap"),
    ("Founder", "/founder/", "founder"),
    ("About", "/about/", "about"),
    ("Research", "/research/", "research"),
    ("Contact", "/contact/", "contact"),
]

VENTURES = [
    ("Estate Path", "Florida real-estate guides written for buyers, sellers and first-time investors, with a mortgage calculator for working out real monthly costs. The site runs on Blogger and holds 49 posts, each one researched and written to answer a question a real buyer would ask, from loan limits and closing costs to neighbourhood guides. It is also the live proof behind the SEO content writing service: every post on it was written the same way a client article would be. Estate Path exists because buying a home in Florida is full of numbers that are hard to find in one place, and a clear guide with the sums shown is worth more than a sales pitch.",
     "Live, 49 posts", "https://www.estatepath.online", "Visit Estate Path"),
    ("LookForIt", "A Monday launch platform for AI tools: makers launch free with a badge, get community feedback and honest analytics, and every listing is checked before it goes live — no fake ratings. It also carries 91 verified tool pages, 20 free browser utilities and 57 articles that explain how to choose between tools and how to use them well. LookForIt runs on Vercel and is the venture that earned the company's first money: a $20 sponsored listing from Krea, sold on the strength of real visitors, not promises. It exists because the AI tool market grows faster than anyone can follow, and a short, honest list beats a long, paid one.",
     "Live, 91 verified tools, 57 articles", "https://lookforit.xyz", "Visit LookForIt"),
    ("Let Us Assume", "Ways to earn money online in India, written for students and first-time earners who have no budget and no team. The site holds 25 posts, and every one of them starts from the same rule: name the exact path, the exact numbers and what did not work, and skip anything that asks you to pay before you earn. It exists because most advice about earning online hides the fee, hides the date and rounds the number up until it sounds like a system. Let Us Assume does the opposite, and the first $20 story on this site came out of the same habit.",
     "Live", "https://www.letusassume.in", "Visit Let Us Assume"),
    ("RepRoaster", "Gym management software for independent gyms, built to handle memberships, sessions and day-to-day running without the cost of an enterprise system. RepRoaster is paused and its site is offline. The work stopped because the founder's time moved to the ventures that already had users and income, and a paused project is stated as paused rather than dressed up as live. It stays in the index because it happened, and because the work behind it may be picked up again when there is time to finish it properly.",
     "Paused, site offline", "", ""),
    ("Estate Path CRM", "Leads, listings and follow-ups for real-estate agencies, built to keep every enquiry and every follow-up in one place. The CRM is offline and a restart is pending. It is not linked as live proof of anything, and it should not be presented as a working product until it is back online and verified. It stays in the index because the work exists and the restart is a real plan, not because it is ready to show. When it returns, it returns as a tested tool, not as a promise.",
     "Offline, restart pending", "", ""),
    ("Web3User", "Off-chain policy checks for ERC-20 transfers, built so that a transfer can be checked against a policy before it happens, rather than argued about afterwards. Web3User is in development and 21 percent production-ready, and that number is stated plainly because a security tool that overstates its readiness is worse than no tool at all. The design uses an Ed25519-signed witness and is chain-agnostic across EVM chains. It exists because moving tokens without a check is the normal case today, and a small, verifiable check before a transfer is a real improvement on hoping nothing goes wrong.",
     "In development, 21% production-ready", "https://web3user.tech", "Visit Web3User"),
    ("Ampersent", "A YouTube channel on finance, AI, Web3 and skill-building, made by the founder in his own voice. Ampersent is the current channel, and it replaced the earlier gaming channel, Nano Ghost Gamer, which closed in November 2026. The videos cover the same ground as the rest of the company: how money works online, what AI tools can actually do, and which skills are worth building first. It exists because some ideas are easier to show than to write, and because a founder who builds in public should be visible, not just readable.",
     "Live", "https://www.youtube.com/@Ampersent", "Watch Ampersent"),
    ("Digital Products", "Real-estate exam packs, cheat sheets and workbooks, sold as digital downloads on Gumroad. The range covers the Florida real estate exam: a 150-question practice pack, a free 10-question sample, six quick-reference cheat-sheet cards, a math workbook with 72 worked problems, and bundles that put the full study set together. There are also two smaller products, a cat training guide and a one-page browser game. The store exists because the same research that fills Estate Path's guides can be packed into a form a student can study from, at a price a student can pay.",
     "Live on Gumroad", "https://syedventures.gumroad.com", "Visit the store"),
    ("Open Source", "Open-source tools published on GitHub under the name syedsenterprises, free for anyone to use and read. The repositories include neon-breaker, a browser game, a mortgage calculator, an equation visualizer, and a Blogger SEO toolkit that carries the fixes learned from running Estate Path. Everything is public by choice: the company is built in the open, the code is part of that, and a tool that only exists behind a paywall teaches nobody anything. The open-source work exists to be useful first, and to show the working behind the paid products second.",
     "Live on GitHub", "https://github.com/syedsenterprises", "Visit GitHub"),
    ("Agensi Skills", "Twenty-four workflow skills for sale on Agensi at $9 each, covering SEO writing, Blogger publishing, GA4, AdSense fixes, a free SEO toolkit and more. Each skill is a repeatable workflow, written down step by step so that someone else can run the same process and get the same result. They come from real work done on the company's own sites: the SEO fixes were tested on Estate Path, the publishing workflow ships posts to Blogger, and the analytics steps come from reading the company's own GA4 data. They exist because a good process should be sold once and used many times, not rebuilt from scratch every Monday.",
     "Live", "https://agensi.io/creators/syeds-enterprises", "Visit Agensi"),
    ("SEOForge", "An AI SEO platform that audits a site, finds its keywords, tracks its rankings and publishes through a Studio that posts to WordPress for real, with drafts, scheduling, categories and tags. SEOForge is live at version v2.14.0, with 239 automated tests green, and it is the flagship of the company: most of the building time goes here. It exists because SEO work is mostly repetition, checking the same pages, the same keywords and the same fixes, and a tool that does the repetition honestly leaves the human free to do the thinking. The platform is built in public, its version is stated on the page, and its limits are stated too.",
     "Live, v2.14.0", "https://seoforge.syedsenterprises.org/", "Visit SEOForge"),
]


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def typogr_str(s):
    """Typography for copy strings: no em/en dashes, curly quotes."""
    s = re.sub(r"(\d)\u2013(\d)", r"\1 to \2", s)
    s = s.replace(" \u2014 ", ", ").replace(" \u2013 ", ", ")
    s = s.replace("\u2014", ", ").replace("\u2013", ", ")
    s = s.replace(" -- ", ", ")
    s = re.sub(r"([A-Za-z])'([A-Za-z])", "\u2019".join(["\\1", "\\2"]), s)
    s = re.sub(r"([A-Za-z])'(?![A-Za-z])", "\\1\u2019", s)
    return s


def _typogr_text_node(m):
    s = m.group(1)
    s = typogr_str(s)
    s = s.replace("&mdash;", ", ").replace("&ndash;", ", ")
    # Straight double quotes: alternate open/close.
    out = []
    open_q = True
    for ch in s:
        if ch == '"':
            out.append("\u201c" if open_q else "\u201d")
            open_q = not open_q
        else:
            out.append(ch)
    return ">" + "".join(out) + "<"


def typogr_html(html):
    """Apply typogr_str to text nodes only; script/style blocks untouched."""
    parts = re.split(r"(<script.*?</script>|<style.*?</style>)", html, flags=re.S)
    out = []
    for part in parts:
        if part.startswith("<script") or part.startswith("<style"):
            out.append(part)
        else:
            out.append(re.sub(r">([^<]+)<", _typogr_text_node, part))
    return "".join(out)


def jsonld_script(obj):
    text = json.dumps(obj, indent=2, ensure_ascii=False)
    text = text.replace("</script>", "<\\/script>")
    text = typogr_str(text)
    return '<script type="application/ld+json">\n' + text + "\n</script>"


def head(rel, title, desc, canon, og_type="website", jsonld=None, image=None, noindex=False):
    title = typogr_str(title)
    desc = typogr_str(desc)
    jl = ("\n  " + jsonld_script(jsonld)) if jsonld else ""
    noindex_meta = '\n<meta name="robots" content="noindex, follow">' if noindex else ""
    og_img = ""
    if image:
        og_img = ('\n<meta property="og:image" content="' + SITE + image + '">'
                  '\n<meta name="twitter:card" content="summary_large_image">'
                  '\n<meta name="twitter:image" content="' + SITE + image + '">')
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>if(location.hostname==='www.syedsenterprises.org'){location.replace('https://syedsenterprises.org'+location.pathname+location.search+location.hash);}</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>""" + esc(title) + """</title>
<meta name="description" content=\"""" + esc(desc) + """\">""" + noindex_meta + """
<link rel="canonical" href=\"""" + canon + """\">
<meta property="og:title" content=\"""" + esc(title) + """\">
<meta property="og:description" content=\"""" + esc(desc) + """\">
<meta property="og:type" content=\"""" + og_type + """\">
<meta property="og:url" content=\"""" + canon + """\">""" + og_img + """
<meta name="theme-color" content="#f8f7f3">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href=\"""" + rel + """site.css\">""" + jl + """
</head>
<body>
"""


def site_header(active, rel):
    brand_href = rel if rel else "/"
    links = []
    for label, href, key in NAV:
        cur = ' aria-current="page"' if key == active else ""
        links.append('<a href="' + href + '"' + cur + ">" + label + "</a>")
    return """<header class="site-head"><div class="container"><div class="head-pill">
<a class="brand" href=\"""" + brand_href + """\" aria-label="Syed Enterprises, home">
<span class="brand-mark" aria-hidden="true">S</span>
<span><span class="brand-name">Syed Enterprises</span><br><span class="brand-sub">One company, many ventures</span></span>
</a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
<nav class="main-nav" id="main-nav" aria-label="Main">
""" + "\n".join(links) + """
</nav>
</div></div></header>
"""


def site_footer(rel):
    return """<footer class="site-foot"><div class="container">
<p class="foot-word">Syed Enterprises</p>
<div class="foot-grid">
<div class="foot-col"><p class="foot-head">Ventures</p><ul>
<li><a href="https://www.estatepath.online">Estate Path</a></li>
<li><a href="https://lookforit.xyz">LookForIt</a></li>
<li><a href="https://seoforge.syedsenterprises.org/">SEOForge</a></li>
<li><a href="https://web3user.tech">Web3User</a></li>
<li><a href="https://www.letusassume.in">Let Us Assume</a></li>
</ul></div>
<div class="foot-col"><p class="foot-head">More</p><ul>
<li><a href=\"""" + rel + """articles">Articles</a></li>
<li><a href=\"""" + rel + """research/">Research</a></li>
<li><a href=\"""" + rel + """roadmap/">Roadmap</a></li>
<li><a href=\"""" + rel + """products/">Products</a></li>
<li><a href=\"""" + rel + """services/">Services</a></li>
</ul></div>
<div class="foot-col"><p class="foot-head">Contact</p><ul>
<li><a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a></li>
<li><a href="https://github.com/syedsenterprises">GitHub</a></li>
<li><a href="https://www.linkedin.com/in/syedsenterprises">LinkedIn</a></li>
<li><a href="https://www.kaggle.com/letusassume">Kaggle</a></li>
<li><a href="https://www.youtube.com/@Ampersent">YouTube, Ampersent</a></li>
<li><a href="https://www.facebook.com/syed.shahed.273196">Facebook</a></li>
</ul></div>
</div>
<p class="foot-note">© 2026 Syed Enterprises. Founded by Syed Shahed, Hyderabad, India. Every figure on this site is stated as it is: no invented metrics, no borrowed logos, no testimonials. <a href=\"""" + rel + """privacy">Privacy policy</a> · <a href=\"""" + rel + """terms">Terms</a> · <a href=\"""" + rel + """disclaimer">Disclaimer</a>.</p>
</div></footer>
<button class="to-top" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script>
""" + SITE_JS + """</script>
</body>
</html>
"""


def doc(rel, active, title, desc, canon, body, jsonld=None, og_type="website", image=None, noindex=False):
    html = (head(rel, title, desc, canon, og_type, jsonld, image, noindex)
            + site_header(active, rel)
            + "<main>\n" + body + "\n</main>\n"
            + site_footer(rel))
    return typogr_html(html)


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print("wrote", path.relative_to(ROOT), len(content), "bytes")


def venture_rows():
    out = []
    for name, line, status, url, link_label in VENTURES:
        # Offline ventures have no URL: the row states the status and links nowhere.
        if url:
            line_html = line + ' <a href="' + url + '">' + link_label + "</a>"
        else:
            line_html = line
        out.append(
            '<article class="row"><div><h2>' + name + "</h2>"
            '<p class="row-meta">' + status + "</p></div>"
            '<div><p class="row-line">' + line_html + "</p></div></article>")
    return '<div class="rows">\n' + "\n".join(out) + "\n</div>"


def home_page():
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Syed Enterprises",
        "url": SITE + "/",
        "foundingDate": "2026-10",
        "founder": {
            "@type": "Person",
            "name": "Syed Shahed",
            "jobTitle": "Founder, Syed Enterprises",
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "St. Mary's College, Hyderabad"},
            "sameAs": [
                "https://github.com/syedsenterprises",
                "https://www.kaggle.com/letusassume",
                "https://www.linkedin.com/in/syedsenterprises",
                "https://x.com/syedShahid1433",
                "https://orcid.org/0009-0002-0723-0151",
            ],
        },
        "sameAs": [
            "https://github.com/syedsenterprises",
            "https://www.linkedin.com/in/syedsenterprises",
            "https://www.kaggle.com/letusassume",
            "https://www.facebook.com/syed.shahed.273196",
            "https://www.youtube.com/@Ampersent",
        ],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": "What is Syed Enterprises?",
             "acceptedAnswer": {"@type": "Answer", "text": "A one-founder company in Hyderabad, started in October 2026."}},
            {"@type": "Question", "name": "Who is the founder?",
             "acceptedAnswer": {"@type": "Answer", "text": "Syed Shahed, a final-year BSc Computer Science student at St. Mary's College, Hyderabad."}},
            {"@type": "Question", "name": "How do I reach him?",
             "acceptedAnswer": {"@type": "Answer", "text": "Email syedsinterprises@gmail.com, or find him on GitHub as syedsenterprises."}},
        ],
    }
    body = """<section class="hero proof"><div class="container">
<div class="mark-sheet crop"><img class="founder-photo" src="/founder-white-suit.jpg" alt="Syed Shahed, founder of Syed Enterprises, in a white suit">
<p class="mark-readout"><span>Fig. 1</span><span>The founder</span></p>
<p class="mark-cap">Syed Shahed, Founder, Syed Enterprises.</p></div>
<h1>One company, many ventures.</h1>
<p class="lead">Syed Enterprises is a one-founder company in Hyderabad, started in October 2026 by Syed Shahed, a final-year BSc Computer Science student at St. Mary's College. It builds software ventures and publishes the research behind them: an AI SEO platform, an off-chain permission tool for Web3, a Florida real-estate blog, an AI tools launch platform, and seven more ventures besides. Everything is built in public, the code is on GitHub, the papers are on Zenodo, and the numbers are stated as they are, including the first $20, earned from one sponsored listing on LookForIt and counted only because it came through the company's own website.</p>
<div class="cta-row"><a class="btn btn-primary" href="#ventures">See the ventures</a><a class="btn" href="/research/">Read the research</a></div>
<p class="small">Founded October 2026, built in public.</p>
</div></section>

<section class="section" id="ventures" aria-labelledby="ventures-h"><div class="container">
<div class="sec-head"><h2 id="ventures-h">The ventures</h2>
<p class="lead">Eleven ventures, each with its status.</p></div>
""" + venture_rows() + """
</div></section>

<section class="section" aria-labelledby="how-h"><div class="container">
<div class="sec-head"><h2 id="how-h">How the company works</h2>
<p class="lead">One founder, one method, eleven ventures.</p></div>
<p>Syed Enterprises runs on a single method, and it has not changed since the company started in October 2026. Build something small and useful, publish it, write down what happened, and build the next thing. There is no team, no office and no funding round behind any of it. There is one student, a laptop, and a habit of shipping.</p>
<p>Each venture starts from a real need the founder has felt himself. Estate Path started because Florida real-estate numbers are scattered and hard to check. LookForIt started because AI tools arrive faster than anyone can sort them. SEOForge started because SEO work is mostly repetition, and repetition is what software is for. If a venture does not solve a problem the founder can describe in one sentence, it does not get built.</p>
<p>The work is published as it happens. Code goes to GitHub, research goes to Zenodo, and articles on this site record the exact numbers, including the fees, the failures and the things that did not work. The first $20 came from a sponsored listing on LookForIt, and the article about it prints the PayPal fee next to the payment, because a number without its fee is not a number.</p>
<p>Money comes from four places, and each one is named on this site: sponsored listings on the directories, digital products sold on Gumroad, services such as SEO writing and web apps, and workflow skills sold on Agensi. Nothing is sold that does not already exist, and nothing is promised that has not been built. When a venture stops, it is labelled paused or offline on the ventures page, not quietly deleted.</p>
<p>That is the whole operation. Small things, shipped in public, counted honestly, and improved one fix at a time.</p>
</div></section>

<section class="section" aria-labelledby="flagships-h"><div class="container">
<div class="sec-head"><h2 id="flagships-h">The two flagships</h2>
<p class="lead">Most of the work goes into these two.</p></div>
<div class="grid-2">
<article class="card"><h2>SEOForge</h2>
<p>An SEO platform whose Studio publishes to WordPress for real: drafts, scheduling, categories and tags.</p>
<ul class="fact-list">
<li><span>Version</span><b>v2.14.0, 2 December 2026</b></li>
<li><span>Users</span><b>3, including the first real external user</b></li>
<li><span>Price</span><b>From $9 a month</b></li>
</ul>
<p class="visit"><a href="https://seoforge.syedsenterprises.org/">Visit SEOForge</a></p></article>
<article class="card"><h2>Web3User Permission Lab</h2>
<p>Off-chain permission and policy checks for ERC-20 transfers, with an Ed25519-signed witness. Chain-agnostic across EVM chains.</p>
<ul class="fact-list">
<li><span>Readiness</span><b>21% production-ready</b></li>
<li><span>Tests</span><b>996 passing</b></li>
<li><span>Users</span><b>0 paying customers yet</b></li>
</ul>
<p>Raising a $300,000 year-one plan. An Ethereum audit subsidy application went in on 29 November 2026.</p>
<p class="visit"><a href="https://web3user.tech">Visit Web3User</a></p></article>
</div></div></section>

<section class="section" aria-labelledby="research-h"><div class="container">
<div class="sec-head"><h2 id="research-h">Research</h2>
<p class="lead">Two papers and three Kaggle entries.</p></div>
<div class="rows">
<article class="row"><div><h2>Gemma 4 developer agent</h2><p class="row-meta">Paper, DOI 10.5281/zenodo.24538057</p></div>
<div><p class="row-line">A small-model coding agent design for Gemma 4 E4B, built under a 12-hour budget. <a href="/research/gemma-4-developer-agent">Read the paper page</a></p></div></article>
<article class="row"><div><h2>Hyderabad air quality, 2015–2020</h2><p class="row-meta">Paper, DOI 10.5281/zenodo.24538115</p></div>
<div><p class="row-line">Seasonal variation and a declining trend in the city's air quality, from five years of data. <a href="/research/hyderabad-aqi-2015-2020">Read the paper page</a></p></div></article>
<article class="row"><div><h2>Kaggle</h2><p class="row-meta">Competitions, as letusassume</p></div>
<div><p class="row-line">Quantum circuit compilation, v7 score 33.16365. Gemma 4 V3 scored 0.03, selected for final scoring. Two Humanity's First Exam tasks selected. <a href="https://www.kaggle.com/letusassume">Kaggle profile</a></p></div></article>
</div>
</div></section>

<section class="section" aria-labelledby="founder-h"><div class="container">
<div class="sec-head"><h2 id="founder-h">The founder</h2>
<p class="lead">Syed Shahed is a final-year BSc Computer Science student at St. Mary's College, Hyderabad. He founded Syed Enterprises in October 2026.</p>
<p><a href="/founder/">More about the founder</a></p></div>
</div></section>

<section class="section" aria-labelledby="faq-h"><div class="container">
<div class="sec-head"><h2 id="faq-h">Questions</h2></div>
<div class="faq-list">
<div class="faq-item"><button class="faq-btn" type="button" aria-expanded="false">What is Syed Enterprises?<span class="faq-icon" aria-hidden="true"></span></button><div class="faq-panel"><div class="faq-panel-in"><p>A one-founder company in Hyderabad, started in October 2026.</p></div></div></div>
<div class="faq-item"><button class="faq-btn" type="button" aria-expanded="false">Who is the founder?<span class="faq-icon" aria-hidden="true"></span></button><div class="faq-panel"><div class="faq-panel-in"><p>Syed Shahed, a final-year BSc Computer Science student at St. Mary's College, Hyderabad.</p></div></div></div>
<div class="faq-item"><button class="faq-btn" type="button" aria-expanded="false">How do I reach him?<span class="faq-icon" aria-hidden="true"></span></button><div class="faq-panel"><div class="faq-panel-in"><p>Email syedsinterprises@gmail.com, or find him on GitHub as syedsenterprises.</p></div></div></div>
</div></div></section>
"""
    return doc("", "", "Syed Enterprises: One Company, Many Ventures",
              "A one-founder company in Hyderabad building software ventures and publishing the research behind them. Eleven ventures, two papers.",
              SITE + "/", body, jsonld=[org, faq])


# ---------------------------------------------------------------- pages

def webpage_jsonld(url, name, desc):
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": name,
        "description": desc,
        "url": url,
    }


def person_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Syed Shahed",
        "jobTitle": "Founder, Syed Enterprises",
        "description": "Final-year BSc Computer Science student at St. Mary's College, Hyderabad. Founder of Syed Enterprises, a one-founder company building software ventures and publishing research.",
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "St. Mary's College, Hyderabad"},
        "knowsAbout": ["Search engine optimisation", "Web development", "Web3 permission systems", "Statistics", "Quantum computing"],
        "sameAs": [
            "https://github.com/syedsenterprises",
            "https://www.kaggle.com/letusassume",
            "https://www.linkedin.com/in/syedsenterprises",
            "https://x.com/syedShahid1433",
            "https://orcid.org/0009-0002-0723-0151",
        ],
    }


def about_page():
    body = """<section class="section"><div class="container">
<div class="split">
<div>
<h1>About Syed Shahed</h1>
<p class="lead">Syed Shahed is the founder of Syed Enterprises.</p>
<p>He started the company in October 2026, in his final year of a BSc in Computer Science at St. Mary's College, Yousufguda, Hyderabad. There was no funding, no team and no office. There was a laptop, a final-year timetable, and a decision to build in public and let the work speak for itself.</p>
<p>He builds software ventures and publishes the research behind them: an AI SEO platform called SEOForge, an off-chain permission tool for Web3 called Web3User, a Florida real-estate blog called Estate Path, an AI tools launch platform called LookForIt, and seven more ventures besides, eleven in all. The ventures are listed on this site with their status next to each one, live, in development, paused or offline, because a company that hides its paused work is not being honest about its live work.</p>
<p>His research is published on Zenodo, where he is the sole author of both papers. The first is a design for a small-model coding agent for Gemma 4 E4B, built under a 12-hour budget, and its companion Kaggle entry, V3, scored 0.03 and was selected for final scoring. The second is a statistics paper on Hyderabad's air quality from 2015 to 2020, which found a mean AQI of 109.21 and a declining trend of 12.96 per year. On Kaggle, under the name letusassume, he also competes in the Quantum Circuit Compilation challenge, where his v7 entry scored 33.16365. His ORCID is 0009-0002-0723-0151, and his code is on GitHub under the name syedsenterprises.</p>
<p>The company's first money came on 3 November 2026, when Krea paid $20 for a sponsored listing on LookForIt. After the $1.39 PayPal fee, $18.61 reached his account. He counts it toward a $500 goal because it came through his own website, and he counts only money that comes through his websites, because the goal is to prove the websites can earn. The article on this site about that first $20 prints the fee next to the payment, and that habit runs through everything he publishes.</p>
<p>He works in the open: the code is public, the numbers are stated as they are, and the next thing is always being built. Newer work sits outside the eleven-venture index for now, a company dashboard, the Cat Curriculum web app, demo websites for Milano Ice Cream and Fresh Subzi in Jubilee Hills, and an Indian Fresher Job Kit that is not yet listed, and each will join the index when it is ready. The method has not changed since October 2026: build something small and useful, publish it, write down what happened, and build the next thing.</p>
</div>
<div>
<div class="mark-sheet crop"><img class="founder-photo" src="/founder-white-suit.jpg" alt="Syed Shahed, founder of Syed Enterprises, in a white suit">
<p class="mark-readout"><span>Fig. 1</span><span>Syed Shahed</span></p>
<p class="mark-cap">Syed Shahed, Founder, Syed Enterprises.</p></div>
<ul class="fact-list">
<li><span>Based</span><b>Hyderabad, India</b></li>
<li><span>Study</span><b>BSc Computer Science, St. Mary's College</b></li>
<li><span>Company</span><b>Syed Enterprises, founded October 2026</b></li>
<li><span>GitHub</span><b>syedsenterprises</b></li>
<li><span>Kaggle</span><b>letusassume</b></li>
<li><span>ORCID</span><b>0009-0002-0723-0151</b></li>
</ul>
</div>
</div>
<div class="note-box"><h2>Also being built</h3>
<p>Newer work sits outside the eleven-venture index for now: a company dashboard, the Cat Curriculum web app, demo websites for Milano Ice Cream and Fresh Subzi in Jubilee Hills, and an Indian Fresher Job Kit that is not yet listed. They will join the index when they are ready.</p></div>
</div></section>
"""
    return doc("../", "about", "About Syed Shahed: Syed Enterprises",
              "Syed Shahed is the founder of Syed Enterprises, a one-founder company in Hyderabad building software ventures and publishing research.",
              SITE + "/about/", body, jsonld=person_jsonld())


def ventures_page():
    elements = []
    for i, (name, _line, _status, url, _label) in enumerate(VENTURES):
        item = {"@type": "WebSite", "name": name}
        if url:
            item["url"] = url
        elements.append({"@type": "ListItem", "position": i + 1, "item": item})
    itemlist = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Syed Enterprises ventures",
        "itemListElement": elements,
    }
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Ventures</h1>
<p class="lead">Eleven ventures, built by one founder.</p>
<p>Each row states what it is and where it stands.</p></div>
""" + venture_rows() + """
<div class="note-box"><h2>Paused and closed</h3>
<p>RepRoaster is paused and its site is offline. Nano Ghost Gamer was a gaming YouTube channel; the channel closed in November 2026, and the current channel is Ampersent. Both stay in the index because they happened.</p></div>
<div class="note-box"><h2>Newer builds</h3>
<p>Outside the index for now: the <a href="https://syedsenterprises.github.io/dashboard/">company dashboard</a>, the <a href="https://cat-curriculum.vercel.app">Cat Curriculum</a> web app, demo websites for <a href="https://syedsenterprises.github.io/milano-demo/">Milano Ice Cream</a> and <a href="https://syedsenterprises.github.io/fresh-subzi/">Fresh Subzi</a>, and the Indian Fresher Job Kit, which is not yet listed.</p></div>
</div></section>
"""
    return doc("../", "ventures", "Ventures: 11 Projects by Syed Enterprises",
              "The eleven ventures of Syed Enterprises: Estate Path, LookForIt, SEOForge, Web3User and more, each with its live status.",
              SITE + "/ventures/", body, jsonld=itemlist)


PRODUCTS = [
    ("Florida Real Estate Exam Practice Pack", "$14.99",
     "150 practice questions in PDF — the flagship exam-prep pack.",
     "https://syedventures.gumroad.com/l/wnqwkw"),
    ("Florida Real Estate Exam — Free Sample", "Free",
     "A free 10-question sample of the practice pack. Try before you buy.",
     "https://syedventures.gumroad.com/l/ybvjnno"),
    ("Exam Cheat Sheets — 6 Cards", "$7.99",
     "Six quick-reference cards: licensing, escrow, agency, math, taxes, landlord-tenant.",
     "https://syedventures.gumroad.com/l/cheatsheets"),
    ("Florida Real Estate Math Workbook", "$9.99",
     "72 math problems with fully worked solutions.",
     "https://syedventures.gumroad.com/l/mathworkbook"),
    ("Florida Real Estate Exam Complete Kit", "$21.99",
     "The Practice Pack and the Math Workbook together in one kit.",
     "https://syedventures.gumroad.com/l/ezyibg"),
    ("Complete Kit + Cheat Sheets Bundle", "$27.99",
     "The Complete Kit plus the 6 cheat-sheet cards — the full study set.",
     "https://syedventures.gumroad.com/l/mpvib"),
    ("Florida Real Estate Exam Formula Sheet", "$0+",
     "The free 2-page formula sheet — every formula on one download.",
     "https://syedventures.gumroad.com/l/hybqs"),
    ("Cat Training Guide", "$7.99",
     "A 4-page reward-based guide: litter, scratching, play, recall, carrier training and settling a new cat. Not veterinary advice.",
     "https://syedventures.gumroad.com/l/nmwgn"),
    ("Cat Catcher — Browser Game", "$3.99",
     "A one-page offline browser game: 60 seconds, 3 levels.",
     "https://syedventures.gumroad.com/l/fuytfo"),
]


def products_jsonld():
    # Only fields with real data behind them are emitted. The products have
    # no product images, no reviews or ratings, and no stated return policy,
    # and they are digital downloads (the page says "There is nothing to
    # ship"), so image, review/aggregateRating, hasMerchantReturnPolicy and
    # shippingDetails are deliberately left out rather than invented.
    items = []
    for i, (name, price, desc, url) in enumerate(PRODUCTS):
        p = {"@type": "Product", "name": name, "description": desc, "url": url,
             "brand": {"@type": "Brand", "name": "Syed Enterprises"}}
        code = url.rstrip("/").rsplit("/", 1)[-1]
        p["identifier"] = {"@type": "PropertyValue", "propertyID": "Gumroad",
                           "value": code}
        pr = price.replace("$", "").replace("+", "").strip()
        if pr.lower() == "free":
            pr = "0"
        try:
            float(pr)
            p["offers"] = {"@type": "Offer", "price": pr, "priceCurrency": "USD",
                           "availability": "https://schema.org/InStock",
                           "url": url}
        except ValueError:
            pass
        items.append({"@type": "ListItem", "position": i + 1, "item": p})
    return {"@context": "https://schema.org", "@type": "ItemList",
            "name": "Syed Enterprises products", "itemListElement": items}


def products_page():
    cards = []
    for name, price, desc, url in PRODUCTS:
        cards.append(
            '<article class="card"><h2>' + name + "</h2><p>" + desc + "</p>"
            '<p class="price">' + price + '</p>'
            '<p class="visit"><a href="' + url + '">Buy on Gumroad</a></p></article>')
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Products</h1>
<p class="lead">Things you can buy, from the ventures.</p>
<p>Prices are in US dollars, on Gumroad.</p></div>
<div class="intro-block">
<h2>Who these packs are for</h2>
<p>The exam packs are for students preparing for the Florida real estate exam, and for anyone who wants the numbers and the rules in one place instead of scattered across a dozen websites. The flagship pack holds 150 practice questions, the math workbook holds 72 problems with fully worked solutions, and the six cheat-sheet cards cover licensing, escrow, agency, math, taxes and landlord-tenant rules. A free 10-question sample and a free 2-page formula sheet sit alongside the paid packs, so you can check the style and the level before you spend anything.</p>
<p>Everything in the store is a digital download. You pay on Gumroad, and Gumroad sends you a download link after payment, so the pack is yours to keep and study from. There is nothing to ship and nothing to wait for. The two non-exam products work the same way: the cat training guide is a 4-page download, and Cat Catcher is a one-page browser game you play offline. If a product does not fit what you need, the free sample and the free formula sheet are there to tell you that before you buy.</p>
</div>
<div class="grid-3">
""" + "\n".join(cards) + """
</div>
<div class="note-box"><h2>Not yet listed</h3>
<p>The Indian Fresher Job Kit — an ATS resume, LinkedIn and interview kit for Indian freshers — is built and not yet listed. Price and platform to be announced.</p></div>
<div class="note-box"><h2>Workflow skills</h3>
<p>Twenty-four workflow skills are for sale on <a href="https://agensi.io/creators/syeds-enterprises">Agensi</a>, $9 each: SEO writing, Blogger publishing, GA4, AdSense fixes, free SEO toolkit and more.</p></div>
</div></section>
"""
    return doc("../", "products", "Digital Products & Exam Packs — Syed Enterprises",
              "Products from Syed Enterprises: Florida real estate exam packs, cheat sheets, workbooks, a cat training guide and a browser game.",
              SITE + "/products/", body, jsonld=products_jsonld())


def services_jsonld():
    names = ["SEO Content Writing", "Web Apps & Tools", "Game Development", "Digital Products"]
    return {"@context": "https://schema.org", "@type": "ItemList",
            "name": "Syed Enterprises services",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1,
                 "item": {"@type": "Service", "name": n, "url": SITE + "/services/"}}
                for i, n in enumerate(names)]}


def services_page():
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Services</h1>
<p class="lead">Four services, each with live proof.</p>
<p>Get in touch by email to start one.</p></div>
<div class="grid-2">
<article class="card"><h2>SEO Content Writing</h2>
<p>SEO blog articles for real estate sites, researched, readable, and built to rank.</p>
<p>Each article is written for one site and one topic, researched before drafting, and delivered ready to publish. The writing stays plain and specific, with real numbers and real sources, because an article that only repeats what every other page says will not rank and will not be read. Article service from $55, four-day delivery. The live proof is Estate Path itself: 49 posts, written the same way a client article is written, on the same subjects a client would ask for.</p>
<p class="visit"><a href="https://www.estatepath.online">See Estate Path</a></p></article>
<article class="card"><h2>Web Apps &amp; Tools</h2>
<p>Small, useful web apps: calculators, directories, CRMs and management tools.</p>
<p>Each app is built to do one job well, and to keep doing it without constant attention. The work is published openly, so a client can see the code and the live result before asking for anything similar. Live proof: LookForIt, a Monday launch platform for AI tools with 91 verified tool pages, and SEOForge, the company's live SEO platform at version v2.14.0. The Estate Path CRM is offline and a restart is pending, so it is not listed as proof here.</p>
<p class="visit"><a href="https://lookforit.xyz">See LookForIt</a></p></article>
<article class="card"><h2>Game Development</h2>
<p>Browser games and gameplay content, from arcade-style games to full playthroughs.</p>
<p>The games run in the browser with nothing to install, and they are built to be played in short sessions, which is how most people actually play. The code is public, so the work can be checked rather than taken on trust. Live proof: Neon Breaker on GitHub and the Cat Catcher game, a 60-second game with 3 levels, sold on Gumroad.</p>
<p class="visit"><a href="https://github.com/syedsenterprises/neon-breaker">See Neon Breaker</a></p></article>
<article class="card"><h2>Digital Products</h2>
<p>Study packs, templates and guides, sold directly to the people who need them.</p>
<p>Each product is a digital download, priced per pack, with a free sample alongside the paid packs so a buyer can check the quality before paying. The packs are built from the same research that fills the company's guides, which means the content has already been tested on real readers before it is sold. Live proof: the Florida real estate exam packs on Gumroad, from the $14.99 practice pack to the $27.99 complete bundle.</p>
<p class="visit"><a href="/products/">See the products</a></p></article>
</div>
<div class="note-box"><h2>Work with Syed Shahed</h3>
<p>Email <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a> with what you need. He answers himself.</p></div>
</div></section>
"""
    return doc("../", "services", "SEO Writing & Web Services — Syed Enterprises",
              "Services from Syed Enterprises: SEO content writing, web apps and tools, game development, and digital products.",
              SITE + "/services/", body, jsonld=services_jsonld())


def roadmap_page():
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Roadmap</h1>
<p class="lead">Where the work is, and where it goes next.</p>
<p>No promises, only the plan.</p></div>
<div class="rows">
<article class="row"><div><h2>Done</h2><p class="row-meta">November 2026</p></div>
<div><p class="row-line">SEOForge v2.14.0 live, with Studio v2, WordPress publishing, Agent Runs, the Automation Hub and the Schema Generator. That version is the flagship as it stands: the Studio publishes to WordPress for real, with drafts, scheduling, categories and tags, and the platform is backed by 239 automated tests. Web3User revocation sync shipped, 996 tests passing, which is the part of the system that keeps a revoked permission revoked across every check. Estate Path audit fixes live, the result of a full SEO pass on the site's 49 posts. Two papers published on Zenodo, one on a Gemma 4 coding agent and one on Hyderabad air quality from 2015 to 2020. Gemma 4 V3 selected for final scoring, and two Humanity's First Exam tasks selected for final evaluation. Seventeen Agensi skills live in November, the first batch of the workflow skills now sold on Agensi.</p></div></article>
<article class="row"><div><h2>Now</h2><p class="row-meta">December 2026</p></div>
<div><p class="row-line">Web3User: the Ethereum audit subsidy decision is due 21 December 2026, and the investor report arrived 1 December 2026, with 16 of 56 investors asking for the deck. The subsidy decision matters because an independent audit is the next real step for a security tool, and the report is the honest record of where the fundraising stands. SEOForge: test WordPress publishing against a real site, because publishing to a demo is not the same as publishing to a site with real readers. Estate Path: publish every Monday, Wednesday and Friday, three posts a week, so the site keeps growing at a pace one person can sustain. Agensi: seven free SEO skills joined on 2 December, taking the total to 24, which means the skills catalogue now covers the full SEO workflow from audit to publishing.</p></div></article>
<article class="row"><div><h2>Next</h2><p class="row-meta">Early 2027</p></div>
<div><p class="row-line">Web3User: the first 10 free users, then the first paying customer. The order matters: free users first, so the tool is tested by real people before anyone is asked to pay for it, and the first paying customer only after the tool has proved itself. Close the remaining production blockers, the gaps that stand between 21 percent production-ready and a tool that can be trusted with real transfers. SEOForge: Agent Runs end to end with a free provider key, so the full automated run works without a paid key in the way. The IIT summer internship applications open, and the founder applies as a final-year student with a public record of shipped work behind him.</p></div></article>
<article class="row"><div><h2>Later</h2><p class="row-meta">2027</p></div>
<div><p class="row-line">Incorporate as a Private Limited Company before any money moves. The company is still a one-founder operation, and incorporation is the step that comes before taking investment or handling customer money at scale, not after. An independent audit for Web3User, because a security tool earns trust from an audit, not from its own test suite, however green the tests are. One hundred paying customers, the number that would turn the current set of ventures from a public build log into a business that pays for itself.</p></div></article>
</div>
</div></section>
"""
    return doc("../", "roadmap", "Roadmap: What's Next — Syed Enterprises",
              "The Syed Enterprises roadmap: what shipped in November 2026, what is happening now, and what comes next.",
              SITE + "/roadmap/", body,
              jsonld=webpage_jsonld(SITE + "/roadmap/", "Roadmap: Syed Enterprises",
                                    "The Syed Enterprises roadmap: what shipped in November 2026, what is happening now, and what comes next."))


def founder_page():
    body = """<section class="section"><div class="container">
<div class="split">
<div>
<h1>The founder</h1>
<p class="lead">Syed Shahed builds Syed Enterprises by hand, one venture at a time.</p>
<p>I am finishing a BSc in Computer Science at St. Mary's College, Yousufguda, Hyderabad, and I build Syed Enterprises around my final year. I am the whole company: one founder, no team, no office, no funding.</p>
<p>I started the company in October 2026 with no money and no team. The method has not changed since: build something small and useful, publish it, write down what happened, and build the next thing. Eleven ventures have come out of that method so far, from an AI SEO platform and a Web3 permission tool to a Florida real-estate blog and an AI tools launch platform.</p>
<p>My first money came on 3 November 2026, when Krea paid $20 for a sponsored listing on LookForIt, my AI tools launch platform. After the $1.39 PayPal fee I kept $18.61. I count only money made through my own websites, because the goal is to prove the websites can earn, and I print the fee next to the payment, because a number without its fee is not a number.</p>
<p>I also publish research. I am the sole author of two papers on Zenodo, one on a small-model coding agent for Gemma 4 and one on Hyderabad's air quality from 2015 to 2020, and I compete on Kaggle as letusassume, where my quantum circuit entry, v7, scored 33.16365. My ORCID is 0009-0002-0723-0151, and my code is on GitHub as syedsenterprises.</p>
<p>The work is public. The code is on GitHub, the research is on Zenodo, the numbers are stated as they are, and the ventures that are paused or offline say so on the page. That is the whole promise: small things, shipped in public, counted honestly.</p>
<p><a href="/about/">Read the full about page</a></p>
<p><a href="https://github.com/syedsenterprises">GitHub</a>, <a href="https://www.kaggle.com/letusassume">Kaggle</a>, <a href="https://www.linkedin.com/in/syedsenterprises">LinkedIn</a></p>
</div>
<div class="mark-sheet crop"><img class="founder-photo" src="/founder-white-suit.jpg" alt="Syed Shahed, founder of Syed Enterprises, in a white suit">
<p class="mark-readout"><span>Fig. 1</span><span>Syed Shahed</span></p>
<p class="mark-cap">Syed Shahed, Founder, Syed Enterprises.</p></div>
</div>
</div></section>
"""
    return doc("../", "founder", "Syed Shahed, Founder — Syed Enterprises",
              "Syed Shahed, founder of Syed Enterprises: a final-year BSc Computer Science student in Hyderabad building eleven ventures in public.",
              SITE + "/founder/", body, jsonld=person_jsonld())


def contact_page():
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Contact</h1>
<p class="lead">The fastest way to reach Syed Shahed is email. He answers himself.</p></div>
<div class="contact-grid">
<div>
<ul class="reach-list">
<li><a href="mailto:""" + EMAIL + """"><span>Email</span><span>""" + EMAIL + """</span></a></li>
<li><a href="https://github.com/syedsenterprises"><span>GitHub</span><span>syedsenterprises</span></a></li>
<li><a href="https://www.linkedin.com/in/syedsenterprises"><span>LinkedIn</span><span>syedsenterprises</span></a></li>
<li><a href="https://www.kaggle.com/letusassume"><span>Kaggle</span><span>letusassume</span></a></li>
<li><a href="https://www.youtube.com/@Ampersent"><span>YouTube</span><span>Ampersent</span></a></li>
<li><a href="https://www.facebook.com/syed.shahed.273196"><span>Facebook</span><span>syed.shahed.273196</span></a></li>
</ul>
<p class="form-note">Each venture has its own contact page too; the email above reaches the founder directly.</p>
</div>
<div class="panel">
<h2>Send a message</h2>
<p class="form-note">This opens your email app with the message filled in. Nothing is sent from this page.</p>
<form id="contact-form" novalidate>
<div class="field"><label for="cf-name">Your name</label><input id="cf-name" name="name" type="text" autocomplete="name"><p class="err" id="cf-name-err" hidden>Please add your name.</p></div>
<div class="field"><label for="cf-email">Your email</label><input id="cf-email" name="email" type="email" autocomplete="email"><p class="err" id="cf-email-err" hidden>Please add a valid email address.</p></div>
<div class="field"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" rows="5"></textarea><p class="err" id="cf-msg-err" hidden>Please write a message.</p></div>
<div class="cta-row"><button class="btn btn-primary" type="submit">Open in email</button></div>
<p class="form-done" id="cf-done" hidden>Your email app should have opened with the message ready to send.</p>
</form>
</div>
</div></div></section>
"""
    return doc("../", "contact", "Contact Syed Shahed — Syed Enterprises",
              "Contact Syed Shahed, founder of Syed Enterprises: email, GitHub, LinkedIn, Kaggle, YouTube and Facebook.",
              SITE + "/contact/", body,
              jsonld={"@context": "https://schema.org", "@type": "ContactPage",
                      "name": "Contact Syed Shahed", "url": SITE + "/contact/",
                      "description": "Contact Syed Shahed, founder of Syed Enterprises: email, GitHub, LinkedIn, Kaggle, YouTube and Facebook."},
              noindex=True)


# ---------------------------------------------------------------- articles

ARTICLE_FILES = [
    ("syed-enterprises-story.html", "The story", "22 November 2026", "2026-11-22", "6 min read"),
    ("building-software-with-ai-prompts.html", "How the ventures are built", "22 November 2026", "2026-11-22", "6 min read"),
    ("start-business-student-no-money-india.html", "The ₹0 playbook", "22 November 2026", "2026-11-22", "6 min read"),
    ("building-seoforge-ai-seo-platform.html", "SEOForge, idea to live product", "30 November 2026", "2026-11-30", "6 min read"),
    ("first-20-dollars-online.html", "The first $20", "30 November 2026", "2026-11-30", "6 min read"),
    ("pitching-web3user-investors.html", "Pitching investors", "30 November 2026", "2026-11-30", "6 min read"),
    ("digicards-fee-first-card-scam.html", "The DigiCards trap", "3 December 2026", "2026-12-03", "6 min read"),
    ("three-websites-zero-budget.html", "Three sites, $0", "3 December 2026", "2026-12-03", "5 min read"),
    ("kaggle-competitions-student.html", "Kaggle, on one laptop", "3 December 2026", "2026-12-03", "6 min read"),
]

ARTICLE_SUMMARIES = {
    "syed-enterprises-story.html": "How a student in Hyderabad started a company with no money, and what the first $20 taught him.",
    "building-software-with-ai-prompts.html": "How the ventures are built with AI prompts, and what the prompts can and cannot do.",
    "start-business-student-no-money-india.html": "A seven-day plan for starting a business as a student, with no money and no permission needed.",
    "building-seoforge-ai-seo-platform.html": "How SEOForge went from an idea to a live AI SEO platform, what it costs, and what is still unproven.",
    "first-20-dollars-online.html": "One $20 sponsored listing, the exact numbers, the counting rule, and what not to do.",
    "pitching-web3user-investors.html": "Fifty-six investors, one honest deck, and a $300,000 target. What pitching Web3User taught me.",
    "digicards-fee-first-card-scam.html": "I paid ₹829 for a card that never existed, then filed a cybercrime complaint. The exact numbers and the rule.",
    "three-websites-zero-budget.html": "Three live websites, $0 spent on hosting. What free tiers cover, what they do not, and why free is not the same as easy.",
    "kaggle-competitions-student.html": "Kaggle as letusassume on a laptop with a 4 GB GPU: a final scoring selection, a quantum rank of 1072 of 3,802, and four lessons.",
}

# Featured image per article, relative to the site root. Every article has
# one, in the site's light editorial style. The files live in images/ and
# are mirrored into public/images/ by mirror_public().
ARTICLE_IMAGES = {
    "syed-enterprises-story.html": "/images/story.jpg",
    "building-software-with-ai-prompts.html": "/images/ai-prompts.jpg",
    "start-business-student-no-money-india.html": "/images/student-business.jpg",
    "building-seoforge-ai-seo-platform.html": "/images/seoforge.jpg",
    "first-20-dollars-online.html": "/images/first-20-dollars.jpg",
    "pitching-web3user-investors.html": "/images/pitching-investors.jpg",
    "digicards-fee-first-card-scam.html": "/images/digicards.jpg",
    "three-websites-zero-budget.html": "/images/three-websites.jpg",
    "kaggle-competitions-student.html": "/images/kaggle.jpg",
}


# Title tags are shorter than the article H1s: the H1 stays on the page,
# the title tag is what search results show (30-60 chars).
ARTICLE_TITLES = {
    "syed-enterprises-story.html": "One Student, Eleven Ventures, an Honest $20",
    "building-seoforge-ai-seo-platform.html": "Building SEOForge: Idea to Live AI SEO Platform",
    "digicards-fee-first-card-scam.html": "I paid ₹829 for a credit card that never existed",
    "three-websites-zero-budget.html": "Running three websites on $0 hosting",
    "kaggle-competitions-student.html": "Kaggle competitions as a student, on one laptop",
}

ARTICLE_H1S = {
    "syed-enterprises-story.html": "Syed Enterprises: One Student, Eleven Ventures, and an Honest $20",
    "building-software-with-ai-prompts.html": "How to Build Software with AI Prompts as a Student",
    "start-business-student-no-money-india.html": "How to Start a Business as a Student in India with No Money",
    "building-seoforge-ai-seo-platform.html": "Building SEOForge: an AI SEO platform, from idea to live product",
    "first-20-dollars-online.html": "Making your first $20 on the internet: what actually worked",
    "pitching-web3user-investors.html": "Pitching Web3User to 56 investors: what I learned",
    "digicards-fee-first-card-scam.html": "I paid ₹829 for a credit card that never existed",
    "three-websites-zero-budget.html": "Running three websites on $0 hosting",
    "kaggle-competitions-student.html": "Kaggle competitions as a student, on one laptop",
}


def transplant_article(fname):
    src = (SRC / fname).read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", src, re.S).group(1).strip()
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', src)
    desc = desc_m.group(1).strip() if desc_m else title
    inner = re.search(r'<main class="wrap article">(.*?)</main>', src, re.S).group(1)
    # Drop the eyebrow label; keep the standfirst as the lead.
    inner = re.sub(r'<p class="eyebrow"[^>]*>.*?</p>', "", inner, flags=re.S)
    inner = inner.replace('<p class="standfirst">', '<p class="lead">')
    inner = inner.replace('<div class="fact-box">', '<div class="note-box">')
    # The fact-box title is an h3; as a note-box it steps to h2 so the
    # first heading after the article h1 is an h2, never an h3.
    inner = re.sub(r'(<div class="note-box">\s*)<h3>(.*?)</h3>',
                   r'\1<h2>\2</h2>', inner, flags=re.S)
    # Fix stale counts to the verified 3 Dec 2026 figures.
    inner = inner.replace("39 published posts", "49 published posts")
    inner = inner.replace("43 articles", "57 articles")
    # Fix hash-route and absolute links to real paths.
    inner = inner.replace('href="https://www.lookforit.xyz"', 'href="https://lookforit.xyz"')
    inner = inner.replace('href="https://syedsenterprises.org/"', 'href="/"')
    inner = inner.replace('href="https://syedsenterprises.org/#/ventures"', 'href="/ventures/"')
    inner = inner.replace('href="articles.html"', 'href="/articles"')
    # Live site serves clean URLs: .html paths 307-redirect to the
    # extensionless URL, so internal links use the final URL directly.
    inner = re.sub(r'href="((?!https?://)[^"]*?)\.html"', r'href="\1"', inner)
    # Byline: middle-dot separators become commas.
    inner = re.sub(r'(<p class="byline">.*?)</p>',
                   lambda m: m.group(1).replace(" &middot; ", ", ").replace(" · ", ", ") + "</p>",
                   inner, flags=re.S)
    # Next nav: new button classes, no arrows glued to link text.
    inner = inner.replace('class="btn btn-gold"', 'class="btn btn-primary"')
    inner = inner.replace('class="btn btn-ghost"', 'class="btn"')
    inner = inner.replace(" &rarr;", "").replace(" →", "")
    inner = inner.replace('href="https://syedsenterprises.org/"', 'href="/"')
    # Venture-list items keep their links; nothing else to change.
    h1 = re.search(r"<h1>(.*?)</h1>", inner, re.S).group(1).strip()
    h1_text = re.sub(r"<[^>]+>", "", h1)
    # The page title is the article's own h1, not the source title tag:
    # the source titles carry an em-dash suffix. Long H1s get a shorter
    # title tag (see ARTICLE_TITLES) so search results are not truncated.
    title = ARTICLE_TITLES.get(fname, h1_text)
    _meta = {f: (d, iso, r) for f, _l, d, iso, r in ARTICLE_FILES}
    date_display, date_iso, _read = _meta[fname]
    image = ARTICLE_IMAGES.get(fname)
    article = {
        "@type": "Article",
        "headline": h1_text,
        "description": desc,
        "datePublished": date_iso,
        "dateModified": LASTMOD,
        "author": {"@type": "Person", "name": "Syed Shahed", "url": SITE + "/about/"},
        "publisher": {"@type": "Organization", "name": "Syed Enterprises", "url": SITE + "/"},
        "mainEntityOfPage": SITE + "/" + fname[:-5],
    }
    if image:
        article["image"] = SITE + image
    # AEO/GEO: the article's "Questions, answered" block becomes FAQPage
    # structured data, so answer engines can quote the answers directly.
    jl = {"@context": "https://schema.org", "@graph": [article]}
    faq_m = re.search(r'<div class="faq">(.*?)</div>', inner, re.S)
    if faq_m:
        pairs = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", faq_m.group(1), re.S)
        questions = []
        for q, a in pairs:
            q = re.sub(r"<[^>]+>", "", q).strip()
            a = re.sub(r"<[^>]+>", "", a).strip()
            if q and a:
                questions.append({"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}})
        if questions:
            jl["@graph"].append({"@type": "FAQPage", "mainEntity": questions})
    body = ('<section class="section"><div class="container"><div class="prose">\n'
            + inner.strip()
            + '\n</div></div></section>')
    # Canonical is the clean URL the live site actually serves (.html 307s).
    return doc("", "", title, desc, SITE + "/" + fname[:-5], body, jsonld=jl, og_type="article", image=image)


def articles_index_page():
    cards = []
    for fname, _label, date_display, _iso, read in ARTICLE_FILES:
        src = (SRC / fname).read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", src, re.S).group(1).strip()
        image = ARTICLE_IMAGES.get(fname)
        thumb = ('<img src="' + image + '" alt="" loading="lazy">') if image else ""
        cards.append(
            '<a class="next-card" href="/' + fname[:-5] + '">' + thumb + "<b>" + esc(title) + "</b>"
            "<span>" + date_display + ", " + read + ". " + ARTICLE_SUMMARIES[fname] + "</span></a>")
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Articles</h1>
<p class="lead">Nine articles: three written 22 November 2026, three written 30 November 2026, three written 3 December 2026.</p>
<p>The story, the workflow, the playbook, SEOForge, the first $20, pitching investors, and three new ones: the DigiCards trap, three websites on $0, and Kaggle on one laptop.</p></div>
<div class="next-grid">
""" + "\n".join(cards) + """
</div></div></section>
"""
    return doc("", "", "Articles by Syed Shahed — Syed Enterprises",
              "Nine articles: the company story, building with AI prompts, starting a business with no money, SEOForge, the first $20, pitching investors, the DigiCards scam, three websites on $0, and Kaggle as a student.",
              SITE + "/articles", body,
              jsonld={"@context": "https://schema.org", "@type": "CollectionPage",
                      "name": "Articles by Syed Shahed", "url": SITE + "/articles",
                      "description": "Nine articles: the company story, building with AI prompts, starting a business with no money, SEOForge, the first $20, pitching investors, the DigiCards scam, three websites on $0, and Kaggle as a student.",
                      "hasPart": [{"@type": "Article", "headline": ARTICLE_H1S[f],
                                   "url": SITE + "/" + f[:-5]} for f, _l, _d, _i, _r in ARTICLE_FILES]})


# ---------------------------------------------------------------- research

def research_index_page():
    body = """<section class="section"><div class="container">
<div class="sec-head"><h1>Research</h1>
<p class="lead">Two papers and three Kaggle entries.</p>
<p>Published on Zenodo on 25 November 2026. Sole author: Syed Shahed. Both papers are CC-BY-4.0. ORCID 0009-0002-0723-0151.</p>
<p>Both papers come from work the founder was already doing, not from a separate research programme. The Gemma 4 paper grew out of a Kaggle competition entry, a small-model coding agent designed to be built and reproduced inside a 12-hour budget, and its companion entry, V3, scored 0.03 and was selected for final scoring. The air quality paper grew out of a statistics project on his own city, five years of Hyderabad data analysed for seasons and for the trend underneath them. The Kaggle entries sit alongside the papers because they are the same habit in a different form: a public score, a stated method, and a result that can be checked.</p></div>
<div class="rows">
<article class="row"><div><h2>Gemma 4 developer agent</h2><p class="row-meta">DOI 10.5281/zenodo.24538057</p></div>
<div><p class="row-line">Graph-First, Reproduce-First: A Small-Model Coding Agent Design for Gemma 4 E4B Under a 12-Hour Budget. <a href="/research/gemma-4-developer-agent">Read the paper page</a></p></div></article>
<article class="row"><div><h2>Hyderabad air quality, 2015–2020</h2><p class="row-meta">DOI 10.5281/zenodo.24538115</p></div>
<div><p class="row-line">Seasonal Variation and a Declining Trend in Hyderabad's Air Quality, 2015–2020. <a href="/research/hyderabad-aqi-2015-2020">Read the paper page</a></p></div></article>
<article class="row"><div><h2>Kaggle</h2><p class="row-meta">Competitions, as letusassume</p></div>
<div><p class="row-line">Quantum VQCC v7 public score 33.16365. Gemma 4 agent V3 scored 0.03 and was selected for final scoring. Two Humanity's First Exam tasks selected for final evaluation. <a href="https://www.kaggle.com/letusassume">Kaggle profile</a></p></div></article>
</div>
</div></section>
"""
    return doc("../", "research", "Research Papers & Kaggle — Syed Enterprises",
              "Research by Syed Shahed: two papers published on Zenodo and three Kaggle competition entries.",
              SITE + "/research/", body,
              jsonld={"@context": "https://schema.org", "@type": "CollectionPage",
                      "name": "Research by Syed Shahed", "url": SITE + "/research/",
                      "description": "Research by Syed Shahed: two papers published on Zenodo and three Kaggle competition entries.",
                      "hasPart": [
                          {"@type": "ScholarlyArticle",
                           "headline": "Graph-First, Reproduce-First: A Small-Model Coding Agent Design for Gemma 4 E4B Under a 12-Hour Budget",
                           "url": SITE + "/research/gemma-4-developer-agent",
                           "identifier": "10.5281/zenodo.24538057"},
                          {"@type": "ScholarlyArticle",
                           "headline": "Seasonal Variation and a Declining Trend in Hyderabad's Air Quality, 2015 to 2020",
                           "url": SITE + "/research/hyderabad-aqi-2015-2020",
                           "identifier": "10.5281/zenodo.24538115"}]})


def gemma_paper_page():
    jl = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": "Graph-First, Reproduce-First: A Small-Model Coding Agent Design for Gemma 4 E4B Under a 12-Hour Budget",
        "author": {"@type": "Person", "name": "Syed Shahed"},
        "datePublished": "2026-11-25",
        "identifier": "10.5281/zenodo.24538057",
        "url": "https://doi.org/10.5281/zenodo.24538057",
        "publisher": {"@type": "Organization", "name": "Zenodo"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
    }
    body = """<section class="section"><div class="container"><div class="prose">
<p class="crumb"><a href="/">Syed Enterprises</a> / <a href="/research/">Research</a> / Gemma 4 paper</p>
<h1>Graph-First, Reproduce-First: A Small-Model Coding Agent Design for Gemma 4 E4B Under a 12-Hour Budget</h1>
<p class="byline">Syed Shahed, 25 November 2026, DOI 10.5281/zenodo.24538057</p>
<p class="lead">A small-model coding agent for Google's Gemma 4 E4B, designed to be built and reproduced inside a 12-hour budget.</p>
<p>The paper sets out a graph-first design: the agent plans its work as a graph of small steps, and every step must be reproducible before the next one runs. That order is the whole point of the design. A small model cannot afford to guess its way forward, so the graph keeps the work visible and the reproduce-first rule keeps every step checkable before the next one starts. The design is built for Google's Gemma 4 E4B, a small model, and for a 12-hour budget, which means the paper is about what can actually be built and reproduced in half a day, not about what a large model might do with unlimited time.</p>
<p>It was written for the Kaggle Gemma 4 Developer Agent Competition, where the companion agent entry, V3, scored 0.03 and was selected for final scoring. The paper itself scored 12 of 129, which is 9.3 percent. Both numbers are stated here because the paper's claim is a practical one, a design that can be built and reproduced, and the competition result is the evidence that it was.</p>
<h2>What the paper found, in plain English</h2>
<p>The paper asks a practical question: when a coding agent has only 12 hours to fix roughly 120 hidden Python tasks, and only a 32,768-token context window to think in, is the smallest, fastest model the right choice? The largest Gemma 4 model reasons best per task but is slowest; the smallest, E4B, is fastest, and is the only size eligible for the competition's $10,000 small-model bonus. The paper's answer is to spend the effort on scaffolding around the small model, not on wishing for a bigger one.</p>
<p>The design has four parts. First, the agent walks the repository's code graph to narrow down suspect functions before it reads any file in full, so the small context window is not flooded with irrelevant code. Second, before any patch is written, a sub-agent must produce a failing test that demonstrates the bug, and the patch only counts if that test then passes. Third, a test-runner skill returns a short summary of test results instead of raw output, keeping noise out of the context window. Fourth, hard caps on time, turns and tool calls per task stop one stubborn task from eating the shared 12-hour budget. Any fine-tuning is limited to LoRA adapters trained only on the agent's own passing runs on public tasks, so no outside model's output and no hidden test data enter training.</p>
<p>The first measured run resolved 12 of 129 public development tasks (9.3%) in 3 hours 34 minutes, about 100 seconds per task. The paper is honest about the gap: that is below the 15.4% a published scaffold study reported for E4B, and below the 0.15 scored by the best public walkthrough. The failure ladder shows where the misses were: of the 117 tasks not resolved, 69 produced a patch whose tests failed and 42 failed with an execution error, while only 4 hit a timeout or the context limit. The clock was not the problem — the run finished well inside the 12-hour budget — patch quality was. What it means is that a small, fast model can finish the run on time, and the next work belongs in making smaller, better patches, not in reaching for a bigger model.</p>
<ul class="fact-list">
<li><span>Published</span><b>25 November 2026</b></li>
<li><span>DOI</span><b>10.5281/zenodo.24538057</b></li>
<li><span>Author</span><b>Syed Shahed, sole author</b></li>
<li><span>Licence</span><b>CC-BY-4.0</b></li>
<li><span>Paper score</span><b>12 of 129, 9.3%</b></li>
</ul>
<p><a href="https://doi.org/10.5281/zenodo.24538057">Read the paper on Zenodo</a></p>
</div></div></section>
"""
    return doc("../", "research",
              "Graph-First Coding Agent for Gemma 4 E4B",
              "A paper by Syed Shahed on a small-model coding agent design for Gemma 4 E4B, built under a 12-hour budget. Published on Zenodo, 25 November 2026.",
              SITE + "/research/gemma-4-developer-agent", body, jsonld=jl)


def aqi_paper_page():
    jl = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": "Seasonal Variation and a Declining Trend in Hyderabad's Air Quality, 2015–2020",
        "author": {"@type": "Person", "name": "Syed Shahed"},
        "datePublished": "2026-11-25",
        "identifier": "10.5281/zenodo.24538115",
        "url": "https://doi.org/10.5281/zenodo.24538115",
        "publisher": {"@type": "Organization", "name": "Zenodo"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
    }
    body = """<section class="section"><div class="container"><div class="prose">
<p class="crumb"><a href="/">Syed Enterprises</a> / <a href="/research/">Research</a> / Air quality paper</p>
<h1>Seasonal Variation and a Declining Trend in Hyderabad's Air Quality, 2015–2020</h1>
<p class="byline">Syed Shahed, 25 November 2026, DOI 10.5281/zenodo.24538115</p>
<p class="lead">Five years of Hyderabad air quality data, analysed for seasons and for the trend underneath them.</p>
<p>Mean AQI over the period was 109.21. Winter averaged 131.24 against 85.52 in the monsoon, a difference the ANOVA test calls real (F = 86.92, p &lt; 0.001). That gap is the paper's clearest finding: the season you breathe in matters more than the year, and the winter figure is the one a resident of Hyderabad would feel most. PM2.5 tracked the index closely (r = 0.798), which means the fine particles that matter most for health moved in step with the headline number, not apart from it.</p>
<p>The yearly mean fell from 143.42 in 2015 to 93.98 in 2019, a trend of −12.96 per year. The direction is good news and the paper states it plainly, but the level is still the story: even in the best year in the data, the city's air was far from clean. Five years of data, one city, and a result that is both a decline and a warning.</p>
<h2>What the paper found, in plain English</h2>
<p>The paper takes five and a half years of daily official air-quality readings for Hyderabad — from the Central Pollution Control Board, 4 January 2015 to 1 July 2020, 2,006 days with the AQI recorded on 1,880 of them — and asks three plain questions: how good is the air typically, does it change with the season, and is it getting better or worse? It is a description of the record, not an attempt to explain why the air is the way it is: it does not model emissions, weather or policy.</p>
<p>On a typical day, Hyderabad's air was Moderate, the middle band of the official index. Only 7.5% of days reached Good, while 51.0% were Moderate and 37.8% Satisfactory — so nearly nine in ten days were Satisfactory or Moderate, and roughly one day in thirty was Poor or worse. The season mattered more than the year: winter averaged 131.24 and the monsoon 85.52, a gap of about 46 AQI points that the statistical tests call real (ANOVA F = 86.92, p &lt; 0.001), with post-monsoon at 125.96 and summer at 108.55 in between. Fine dust, PM2.5, was the pollutant that moved the index most: it tracked the AQI closely (r = 0.798) and on its own explained nearly two-thirds of the day-to-day variation (R&sup2; = 0.636), rising to 0.792 together with PM10.</p>
<p>The air got better over the period. The yearly mean fell from 143.42 in 2015 to 93.98 in 2019, about 13 AQI points a year, and the trend barely changes when the partial year 2020 is left out, so it is a multi-year improvement, not a 2020 artefact. The worst days disappeared even faster: days with AQI above 300 numbered 11 in 2015 and 6 in 2016, and zero in every year after. The 2020 COVID-19 lockdown window was cleaner than the same weeks in 2019 (71.8 against 105.7), but the improvement had started years before it. What it means is a city whose air improved measurably across five years while still, on the typical day, sitting in Moderate rather than Good — and the paper deliberately does not say what caused the improvement, because the data alone cannot answer that.</p>
<ul class="fact-list">
<li><span>Published</span><b>25 November 2026</b></li>
<li><span>DOI</span><b>10.5281/zenodo.24538115</b></li>
<li><span>Author</span><b>Syed Shahed, sole author</b></li>
<li><span>Licence</span><b>CC-BY-4.0</b></li>
<li><span>Mean AQI</span><b>109.21</b></li>
</ul>
<p><a href="https://doi.org/10.5281/zenodo.24538115">Read the paper on Zenodo</a></p>
</div></div></section>
"""
    return doc("../", "research",
              "Hyderabad Air Quality 2015 to 2020: Seasonal Trends",
              "A statistics paper by Syed Shahed on Hyderabad's air quality, 2015 to 2020: mean AQI 109.21, winter 131.24, monsoon 85.52, declining trend.",
              SITE + "/research/hyderabad-aqi-2015-2020", body, jsonld=jl)


# ---------------------------------------------------------------- privacy

def privacy_page():
    body = """<section class="section"><div class="container"><div class="prose">
<h1>Privacy policy</h1>
<p class="byline">Last updated 3 December 2026</p>
<p class="lead">This site itself collects nothing from you directly. It sets no cookies of its own and runs no analytics. Advertising on this site works differently, and that is set out below.</p>
<h2>What this site collects</h2>
<p>Nothing. There are no accounts, no sign-ins, and no forms that send data to a server. The contact form on this site opens your own email app with the message filled in; the message goes from you to the founder, and never passes through this site.</p>
<h2>Advertising and cookies</h2>
<p>This site shows ads from Google AdSense. Google and its partners use cookies, including the DoubleClick cookie, to serve ads based on your visits to this site or to other sites on the internet. You can opt out of personalised advertising at <a href="https://adssettings.google.com">Google Ads Settings</a>. To learn how Google uses data when you use its partners' sites or apps, see <a href="https://policies.google.com/technologies/partner-sites">how Google uses data when you use our partners' sites or apps</a>.</p>
<h2>Cookies</h2>
<p>This site sets no cookies of its own. Cookies on this site come from advertising (Google AdSense, above) and can be controlled or deleted in your browser settings.</p>
<h2>Hosting</h2>
<p>This site is hosted on GitHub Pages and delivered through Cloudflare. GitHub and Cloudflare may log visits in their own server logs, under their own privacy policies. That is outside this site's control.</p>
<h2>Links to other sites</h2>
<p>This site links to other sites and services — GitHub, Kaggle, Zenodo, Gumroad, Agensi, YouTube, Facebook and the ventures themselves. Each has its own privacy policy, and this policy does not cover them.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>.</p>
</div></div></section>
"""
    return doc("", "", "Privacy Policy: Syed Enterprises",
              "Privacy policy for syedsenterprises.org: what this site collects, and how Google AdSense advertising cookies work.",
              SITE + "/privacy", body,
              jsonld=webpage_jsonld(SITE + "/privacy", "Privacy Policy: Syed Enterprises",
                                    "Privacy policy for syedsenterprises.org: what this site collects, and how Google AdSense advertising cookies work."))


def terms_page():
    body = """<section class="section"><div class="container"><div class="prose">
<h1>Terms of use</h1>
<p class="byline">Last updated 3 December 2026</p>
<p class="lead">Plain terms for using this site and for buying what it sells.</p>
<h2>Using this site</h2>
<p>Everything on this site is provided as it is, for general information. Nothing here is financial, legal or medical advice, and nothing here is a promise of results. The figures stated on this site are stated as they are: no invented metrics.</p>
<h2>Digital products</h2>
<p>Digital products, such as the Florida real estate exam packs, cheat sheets and workbooks, are sold through Gumroad. Payment, delivery and refunds for those purchases are handled under Gumroad's terms. Prices are in US dollars and are shown on each product page.</p>
<h2>Services</h2>
<p>Services, such as SEO content writing, web apps and game development, are arranged by email. The price and delivery time are agreed by email before work starts.</p>
<h2>Research</h2>
<p>The research papers linked from this site are published on Zenodo under a CC-BY-4.0 licence. They may be shared with attribution.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>.</p>
</div></div></section>
"""
    return doc("", "", "Terms of Use: Syed Enterprises",
              "Terms of use for syedsenterprises.org: using the site, buying digital products through Gumroad, and arranging services by email.",
              SITE + "/terms", body,
              jsonld=webpage_jsonld(SITE + "/terms", "Terms of Use: Syed Enterprises",
                                    "Terms of use for syedsenterprises.org: using the site, buying digital products through Gumroad, and arranging services by email."))


def disclaimer_page():
    body = """<section class="section"><div class="container"><div class="prose">
<h1>Disclaimer</h1>
<p class="byline">Last updated 3 December 2026</p>
<p class="lead">Plain words on what this site is and is not.</p>
<h2>General information only</h2>
<p>Everything on this site is general information, from the owner's own experience. It is not financial, legal, tax or medical advice, and it is not a substitute for talking to a qualified professional.</p>
<h2>No promise of results</h2>
<p>The income, traffic and competition results described here are the owner's own results. They do not promise the same outcome for anyone else.</p>
<h2>Exam prep and business guides</h2>
<p>The exam packs and study guides are study aids, not a guarantee of passing any exam. The business and money guides describe what the owner tried as a student; they are not business advice.</p>
<h2>External links</h2>
<p>Links to other sites, such as the ventures, stores and research papers, lead to pages this site does not control. Their content and availability can change.</p>
<h2>Contact</h2>
<p>Questions about this disclaimer: <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>.</p>
</div></div></section>
"""
    return doc("", "", "Disclaimer: Syed Enterprises",
              "Disclaimer for syedsenterprises.org: general information only, no professional advice, and no promise of results.",
              SITE + "/disclaimer", body,
              jsonld=webpage_jsonld(SITE + "/disclaimer", "Disclaimer: Syed Enterprises",
                                    "Disclaimer for syedsenterprises.org: general information only, no professional advice, and no promise of results."))


# ---------------------------------------------------------------- sitemap / robots / js

SITEMAP_URLS = [
    "/", "/about/", "/ventures/", "/products/", "/services/", "/roadmap/",
    "/founder/", "/articles",
    "/syed-enterprises-story", "/building-software-with-ai-prompts",
    "/start-business-student-no-money-india",
    "/building-seoforge-ai-seo-platform",
    "/first-20-dollars-online", "/pitching-web3user-investors",
    "/digicards-fee-first-card-scam", "/three-websites-zero-budget",
    "/kaggle-competitions-student",
    "/research/", "/research/gemma-4-developer-agent",
    "/research/hyderabad-aqi-2015-2020", "/privacy", "/terms", "/disclaimer",
]


def sitemap_xml():
    urls = "".join(
        '  <url><loc>' + SITE + u + "</loc><lastmod>" + LASTMOD + "</lastmod></url>\n"
        for u in SITEMAP_URLS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + "</urlset>\n")


SITE_JS = r"""// Syed Enterprises — small, honest JavaScript. No tracking, no frameworks.
(function () {
  // Mobile nav toggle
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
  }

  // FAQ accordion
  document.querySelectorAll(".faq-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".faq-item");
      var panel = item.querySelector(".faq-panel");
      var open = item.classList.toggle("open");
      panel.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  // Back to top
  var toTop = document.querySelector(".to-top");
  if (toTop) {
    var onScroll = function () {
      toTop.classList.toggle("show", window.scrollY > 600);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // Contact form: builds a mailto link, sends nothing itself.
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = document.getElementById("cf-name").value.trim();
      var email = document.getElementById("cf-email").value.trim();
      var msg = document.getElementById("cf-msg").value.trim();
      var ok = true;
      var setErr = function (id, bad) {
        document.getElementById(id).hidden = !bad;
        if (bad) ok = false;
      };
      setErr("cf-name-err", name === "");
      setErr("cf-email-err", !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email));
      setErr("cf-msg-err", msg === "");
      if (!ok) return;
      var subject = encodeURIComponent("Message from " + name + " (via syedsenterprises.org)");
      var body = encodeURIComponent(msg + "\n\n— " + name + " <" + email + ">");
      window.location.href = "mailto:syedsinterprises@gmail.com?subject=" + subject + "&body=" + body;
      document.getElementById("cf-done").hidden = false;
    });
  }
})();
"""


def mirror_public():
    """Mirror the built tree into public/ so the Vite build output (dist/)
    contains every page and asset.

    Why: Cloudflare Pages runs the repo's Vite build, and Vite only emits
    the entry index.html (processed), its bundled CSS, and the contents of
    public/. Everything else at the repo root (sub-pages, site.css,
    site.js, fonts/) never reaches dist/, so live requests for them fall
    through to the SPA fallback and return the homepage. That is why every
    tap on the live site appeared dead: the menu script never loaded and
    every nav link re-served the homepage. Mirroring puts the real files
    in dist/, so the live server serves them. The root index.html is NOT
    mirrored: dist/index.html already comes from the Vite entry, and the
    two would collide.
    """
    pub = ROOT / "public"
    mirrored = 0
    for path in sorted(ROOT.rglob("*")):
        if path.is_dir():
            continue
        if pub in path.parents or path == pub:
            continue
        if path.suffix not in (".html", ".css", ".js", ".xml", ".txt", ".woff2",
                               ".jpg", ".jpeg", ".png", ".webp", ".avif"):
            continue
        rel = path.relative_to(ROOT)
        if rel == Path("index.html"):
            continue
        # Dead Vite/React scaffolding is not site content and must never be
        # published: the src/ tree and the build config files stay out of dist/.
        if rel.parts[0] == "src" or rel.name in (
                "postcss.config.js", "tailwind.config.js", "vite.config.js",
                "script.js", "styles.css"):
            continue
        dest = pub / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)
        mirrored += 1
    print("mirrored", mirrored, "files into public/")


# robots.txt — the live site's rules, preserved verbatim. The /blog disallow and
# the explicit Allow groups for AI/search bots live here so a rebuild never
# clobbers them. (Cloudflare also prepends its own managed AI-crawler block
# list at serve time; this file is the site's own rules beneath it.)
ROBOTS_TXT = """User-agent: *
Allow: /
Disallow: /blog
Disallow: /blog/

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-Web
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: Applebot
Allow: /

User-agent: CCBot
Allow: /

User-agent: cohere-ai
Allow: /

User-agent: Meta-ExternalAgent
Allow: /

User-agent: Bytespider
Allow: /

User-agent: YouBot
Allow: /

User-agent: DuckAssistBot
Allow: /

Sitemap: """ + SITE + """/sitemap.xml
"""


# Cloudflare Pages redirects, written to public/_redirects (Vite copies
# public/ verbatim into dist/, where Pages parses it). Static rules only:
# Pages _redirects cannot do domain-level redirects, so www -> apex is
# handled by the inline script in head() instead, and the proper permanent
# fix is a 301 Redirect Rule in the Cloudflare dashboard.
REDIRECTS_TEXT = """# /articles/ URLs served the homepage through the SPA fallback; the real
# articles live at the root slugs.
/articles/first-20-dollars-online /first-20-dollars-online 301
/articles/first-20-dollars-online.html /first-20-dollars-online 301
/articles/building-software-with-ai-prompts /building-software-with-ai-prompts 301
/articles/building-software-with-ai-prompts.html /building-software-with-ai-prompts 301
/articles/syed-enterprises-story /syed-enterprises-story 301
/articles/syed-enterprises-story.html /syed-enterprises-story 301
/articles/start-business-student-no-money-india /start-business-student-no-money-india 301
/articles/start-business-student-no-money-india.html /start-business-student-no-money-india 301
# how-i-started-my-business-at-15 was never built as an article (no file,
# no link, not in the sitemap), so its /articles/ URL goes to the index.
/articles/how-i-started-my-business-at-15 /articles 301
/articles/how-i-started-my-business-at-15.html /articles 301
# Superseded research pages, replaced by the developer-agent and AQI pages.
/research/gemma-4-coding-agent /research/gemma-4-developer-agent 301
/research/gemma-4-coding-agent.html /research/gemma-4-developer-agent 301
/research/hyderabad-air-quality /research/hyderabad-aqi-2015-2020 301
/research/hyderabad-air-quality.html /research/hyderabad-aqi-2015-2020 301
"""


def not_found_page():
    # A top-level 404.html disables Cloudflare Pages' SPA fallback, so
    # unknown paths return a real 404 instead of the homepage with a 200.
    body = """<section class="section"><div class="container"><div class="prose">
<h1>Page not found</h1>
<p class="lead">This page does not exist on syedsenterprises.org.</p>
<p>It may have moved, or the address may have a typo. These pages do exist:</p>
<ul>
<li><a href="/">Home — Syed Enterprises</a></li>
<li><a href="/articles">Articles by Syed Shahed</a></li>
<li><a href="/products/">Products</a></li>
<li><a href="/ventures/">Ventures</a></li>
<li><a href="/contact/">Contact</a></li>
</ul>
</div></div></section>
"""
    return doc("", "", "Page not found — Syed Enterprises",
              "The page you asked for does not exist on syedsenterprises.org.",
              SITE + "/404", body)


def main():
    write(ROOT / "index.html", home_page())
    write(ROOT / "about" / "index.html", about_page())
    write(ROOT / "ventures" / "index.html", ventures_page())
    write(ROOT / "products" / "index.html", products_page())
    write(ROOT / "services" / "index.html", services_page())
    write(ROOT / "roadmap" / "index.html", roadmap_page())
    write(ROOT / "founder" / "index.html", founder_page())
    write(ROOT / "contact" / "index.html", contact_page())
    write(ROOT / "articles.html", articles_index_page())
    for fname, _label, _d, _iso, _r in ARTICLE_FILES:
        write(ROOT / fname, transplant_article(fname))
    write(ROOT / "research" / "index.html", research_index_page())
    write(ROOT / "research" / "gemma-4-developer-agent.html", gemma_paper_page())
    write(ROOT / "research" / "hyderabad-aqi-2015-2020.html", aqi_paper_page())
    write(ROOT / "privacy.html", privacy_page())
    write(ROOT / "terms.html", terms_page())
    write(ROOT / "disclaimer.html", disclaimer_page())
    write(ROOT / "ads.txt", "google.com, pub-7363635746119645, DIRECT, f08c47fec0942fa0\n")
    write(ROOT / "sitemap.xml", sitemap_xml())
    write(ROOT / "robots.txt", ROBOTS_TXT)
    write(ROOT / "site.js", SITE_JS)
    write(ROOT / "public" / "_redirects", REDIRECTS_TEXT)
    write(ROOT / "public" / "404.html", not_found_page())
    mirror_public()


if __name__ == "__main__":
    main()
