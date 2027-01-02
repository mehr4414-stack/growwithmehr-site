#!/usr/bin/env python3
"""Build growwithmehr.com v2 (premium dark, one landing page per gig) into ./out"""
import json, html, os, re, shutil
from content import ARTICLES, REVIEWS, FAQ, GIGS
from gigs import PAGES, ORDER, CATS
from guides import GUIDES
ARTICLES = GUIDES + ARTICLES

# Shorter <title> tags (Google truncates long titles); keyword first. H1s stay as written.
SEO_TITLES = {
 "/blog/retarget-youtube-viewers-google-ads.html": "Retarget YouTube Viewers With Google Ads (Data Segments)",
 "/blog/youtube-ads-budget-release-week.html": "YouTube Ads Budget for a Release Week: Daily vs Total",
 "/blog/youtube-ads-location-targeting-us-uk-canada.html": "How to Show YouTube Ads Only in the US, UK or Canada",
 "/blog/youtube-video-ad-disapproved-or-limited.html": "YouTube Ad or Promotion Limited? What It Means and Fixes",
 "/blog/youtube-chapters-end-screens-after-ads.html": "YouTube Chapters, End Screens and Cards After Ads",
 "/blog/youtube-video-title-for-search.html": "How to Write a YouTube Title for Search (2026)",
 "/blog/target-youtube-ads-fans-of-similar-artists.html": "Target YouTube Ads at Fans of Similar Artists",
 "/blog/youtube-premiere-music-video-release.html": "YouTube Premiere for a Music Video: Setup and Ads",
 "/blog/youtube-ad-formats-for-music-videos.html": "Skippable, Bumper or Shorts Ads for a Music Video?",
 "/blog/youtube-ad-views-in-analytics.html": "What Are YouTube Advertising Views in Analytics?",
 "/blog/youtube-promotion-canada-artists-creators.html": "YouTube Promotion in Canada: Reach Canadian Viewers",
 "/blog/youtube-promotion-uk-artists-creators.html": "YouTube Promotion in the UK: How to Reach UK Viewers",
 "/blog/is-youtube-promotion-safe.html": "Is YouTube Promotion Safe? Are the Subscribers Real?",
 "/blog/youtube-promotion-cost.html": "How Much Does It Cost to Promote a YouTube Video?",
 "/blog/youtube-ads-vs-organic-promotion.html": "YouTube Ads vs Organic Promotion: Which Is Better?",
 "/blog/organic-youtube-promotion-what-works.html": "Real Organic YouTube Promotion: What Works in 2027",
 "/blog/first-1000-youtube-subscribers.html": "How to Get 1,000 YouTube Subscribers (Without Buying)",
 "/blog/how-to-promote-music-video-youtube.html": "How to Promote Your Music on YouTube (2027 Guide)",
 "/blog/get-us-viewers-on-youtube.html": "How to Target a US Audience on YouTube (8 Ways)",
 "/blog/youtube-ads-campaign-checklist.html": "How to Set Up a YouTube Ad Campaign: Checklist",
 "/blog/check-google-ads-conversion-tracking.html": "Is Your Google Ads Conversion Tracking Working?",
 "/blog/facebook-instagram-ads-not-converting.html": "Facebook and Instagram Ads Not Converting? 9 Checks",
 "/blog/tiktok-ads-for-small-business.html": "TikTok Ads for Small Businesses: How to Start",
 "/blog/facebook-business-page-checklist.html": "Facebook Business Page Setup Checklist",
}

AUTHOR_BOX = """<aside class="box author" aria-label="About the author"><h2 style="font-size:1.15rem">About the author</h2>
<p><b><a href="/about.html">Mehr Ali</a></b> is a Google-certified digital marketer who has run YouTube, Google Ads, Meta and TikTok campaigns for creators, artists and businesses through Fiverr since 2018. Fiverr Pro and Top Rated, 4.9★ from 4,860 client reviews. Guides on this site link to the official Google and YouTube help pages they are based on.</p>
<p class="small muted">Profiles: <a href="https://www.fiverr.com/mehrali155" rel="noopener">Fiverr</a> · <a href="https://www.youtube.com/@mehrali155" rel="noopener">YouTube</a> · <a href="https://medium.com/@mehr4414" rel="noopener">Medium</a> · <a href="https://www.crunchbase.com/organization/grow-with-mehr" rel="noopener">Crunchbase</a></p></aside>"""
OLD_GIG = {"/blog/youtube-promote-vs-google-ads.html": ["google-ads", "youtube-ads"], "/blog/is-youtube-promotion-safe.html": ["youtube-ads", "niche-targeted"],
           "/blog/youtube-promotion-cost.html": ["youtube-ads", "niche-targeted", "music"], "/blog/how-to-promote-youtube-video.html": ["youtube-ads"],
           "/blog/youtube-ads-vs-organic-promotion.html": ["organic", "youtube-ads"], "/blog/how-to-promote-youtube-shorts-2026/": ["shorts"],
           "/blog/youtube-shorts-promotion-guide.html": ["shorts"]}


def guides_for(k):
    return [a for a in ARTICLES if a.get("gig") == k or k in OLD_GIG.get(a["path"], [])]

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SITE = "https://growwithmehr.com"
FV = "https://www.fiverr.com/mehrali155"
TODAY = "2026-12-02"
GA = "G-DQG5YNVCXX"
OG = SITE + "/images/og-growwithmehr.png"
V = "20261218a"
e = html.escape
SAMEAS = [FV, "https://medium.com/@mehr4414", "https://dev.to/mehrali155", "https://www.behance.net/mehrali12",
          "https://about.me/mehrali", "https://linktr.ee/mehrali155", "https://www.crunchbase.com/organization/grow-with-mehr",
          "https://www.bark.com/en/gb/company/growwithmehr/Zlk9gK/",
          "https://www.youtube.com/@mehrali155", "https://www.tiktok.com/@mehrali_155", "https://www.instagram.com/mehrali_155/",
          "https://www.pinterest.com/mehrali155/"]
PERSON = {"@type": "Person", "@id": SITE + "/#mehr", "name": "Mehr Ali", "url": SITE + "/about.html",
          "image": SITE + "/images/profile.jpg", "jobTitle": "YouTube promotion and paid ads specialist",
          "knowsAbout": ["YouTube promotion", "Google Ads", "YouTube ads", "Meta ads", "TikTok ads", "SEO"], "sameAs": SAMEAS}
NAV = [("/services.html", "Services"), ("/results.html", "Reviews"), ("/about.html", "About"), ("/blog/", "Blog"), ("/faq.html", "FAQ")]
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5A6B"/><stop offset="1" stop-color="#7C5CFF"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#lg)"/><path d="M12 9.5v13l11-6.5z" fill="#fff"/></svg>'


def gp(k):  # gig page path
    return f"/services/{PAGES[k]['page']}.html"


def fv(k):
    return f"{FV}/{GIGS[k]['slug']}"


def lowest(k):
    return min(p for _, p, _ in GIGS[k]["pk"])


# ---------- shell ----------
def fit_title(t):
    if len(t) > 62 and t.endswith(" | Grow With Mehr"):
        t = t[: -len(" | Grow With Mehr")]
    return t


def fit_desc(d):
    if len(d) <= 158:
        return d
    head_ = d[:156]
    dot = head_.rfind(". ")
    if dot >= 110:
        return head_[: dot + 1]
    return head_.rsplit(" ", 1)[0].rstrip(",;:–— ") + "…"


def head(title, desc, path, schema, ogtype="website", extra=""):
    title, desc = fit_title(title), fit_desc(desc)
    url = SITE + path
    sch = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    robots = "noindex" if path == "/404.html" else "index,follow,max-image-preview:large"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#070B1A">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Grow With Mehr">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{OG}">
{extra}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Unbounded:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/styles.css?v={V}">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}');</script>
{sch}
</head>
'''


def header(active, body_class=""):
    cur = ' aria-current="page"'
    items = "".join(f'<li><a href="{h}"{cur if h == active else ""}>{t}</a></li>' for h, t in NAV)
    bc = f' class="{body_class}"' if body_class else ""
    return f'''<body{bc}>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/index.html">{LOGO}Grow With Mehr</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  <ul class="nav" id="nav">{items}</ul>
  <a class="btn btn-go btn-sm" href="{FV}" rel="noopener">Order on Fiverr</a>
</div></header>
'''


def footer():
    yt = "".join(f'<li><a href="{gp(k)}">{e(GIGS[k]["name"])}</a></li>' for k in ORDER[:7])
    other = "".join(f'<li><a href="{gp(k)}">{e(GIGS[k]["name"])}</a></li>' for k in ORDER[7:])
    me = "".join(f'<li><a href="{u}" rel="me noopener">{n}</a></li>' for n, u in [
        ("Fiverr", FV), ("Medium", "https://medium.com/@mehr4414"), ("Dev.to", "https://dev.to/mehrali155"),
        ("Behance", "https://www.behance.net/mehrali12"), ("Linktree", "https://linktr.ee/mehrali155"),
        ("Crunchbase", "https://www.crunchbase.com/organization/grow-with-mehr")])
    return f'''<footer class="foot"><div class="wrap">
  <div class="foot-grid">
    <div><a class="brand" href="/index.html">{LOGO}Grow With Mehr</a>
      <p style="margin-top:14px">Real YouTube ads, Google Ads, Meta and TikTok ads and SEO by Mehr Ali. Fiverr Pro, Top Rated, 4.9★ from 4,860 reviews.</p>
      <ul><li><a href="/about.html">About</a></li><li><a href="/results.html">Reviews</a></li><li><a href="/blog/">Guides</a></li><li><a href="/faq.html">FAQ</a></li></ul></div>
    <div><h3>YouTube promotion</h3><ul>{yt}</ul></div>
    <div><h3>Ads and SEO</h3><ul>{other}</ul></div>
    <div><h3>Find me online</h3><ul>{me}</ul></div>
  </div>
  <div class="foot-bottom"><span>© 2026 Grow With Mehr</span><span>Real, labelled ads only. No bots, view exchanges or click farms. Results vary and are never guaranteed.</span></div>
</div></footer>
<script src="/script.js?v={V}" defer></script>
</body>
</html>
'''


def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"):
        fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)


# ---------- visuals ----------
def cover(k):
    c1, c2 = PAGES[k]["c"]
    v = PAGES[k].get("cg", PAGES[k]["vis"])
    glyph = {
        "funnel": '<path d="M110 40h100l-38 44v32l-24 12V84z" fill="none" stroke="#fff" stroke-width="3" opacity=".9"/><circle cx="160" cy="62" r="6" fill="#35D49A"/>',
        "chat": '<rect x="98" y="40" width="84" height="50" rx="14" fill="#fff" opacity=".85"/><path d="M114 90l-6 16 20-16z" fill="#fff" opacity=".85"/><rect x="146" y="70" width="78" height="46" rx="14" fill="#FF3B4E"/><circle cx="170" cy="93" r="4" fill="#fff"/><circle cx="185" cy="93" r="4" fill="#fff"/><circle cx="200" cy="93" r="4" fill="#fff"/>',
        "people": '<circle cx="130" cy="64" r="14" fill="#fff" opacity=".6"/><path d="M106 112a24 24 0 0 1 48 0z" fill="#fff" opacity=".6"/><circle cx="190" cy="64" r="14" fill="#fff" opacity=".6"/><path d="M166 112a24 24 0 0 1 48 0z" fill="#fff" opacity=".6"/><circle cx="160" cy="56" r="17" fill="#fff"/><path d="M131 116a29 29 0 0 1 58 0z" fill="#fff"/>',
        "playlist": '<rect x="104" y="44" width="80" height="12" rx="6" fill="#fff" opacity=".85"/><rect x="104" y="68" width="80" height="12" rx="6" fill="#fff" opacity=".6"/><rect x="104" y="92" width="56" height="12" rx="6" fill="#fff" opacity=".4"/><path d="M196 70v32l26-16z" fill="#FF3B4E"/>',
        "player": '<rect x="132" y="58" width="56" height="40" rx="11" fill="#FF3B4E"/><path d="M153 68v20l16-10z" fill="#fff"/>',
        "music": '<rect x="132" y="50" width="56" height="40" rx="11" fill="#FF3B4E"/><path d="M153 60v20l16-10z" fill="#fff"/>' + "".join(
            f'<rect x="{96 + i * 12}" y="{118 - h}" width="7" height="{h}" rx="3" fill="#fff" opacity=".75"/>' for i, h in enumerate([10, 18, 26, 14, 22, 30, 16, 24, 12, 20, 8])),
        "phone": '<rect x="140" y="24" width="40" height="112" rx="9" fill="none" stroke="#fff" stroke-width="3" opacity=".9"/><rect x="146" y="104" width="20" height="7" rx="3" fill="#FFB547"/><path d="M155 66v18l14-9z" fill="#fff"/>',
        "podcast": '<rect x="148" y="40" width="24" height="44" rx="12" fill="#fff" opacity=".9"/><path d="M138 70a22 22 0 0 0 44 0" fill="none" stroke="#fff" stroke-width="3" opacity=".9"/><path d="M160 92v18" stroke="#fff" stroke-width="3"/>',
        "thumbs": "".join(f'<rect x="{80 + i * 56}" y="{56 - i * 6}" width="48" height="34" rx="7" fill="#fff" opacity="{.35 + i * .25}"/>' for i in range(3)) + '<path d="M196 61v12l10-6z" fill="#0B1129"/>',
        "target": '<circle cx="160" cy="80" r="44" fill="none" stroke="#fff" stroke-width="3" opacity=".5"/><circle cx="160" cy="80" r="26" fill="none" stroke="#fff" stroke-width="3" opacity=".75"/><circle cx="160" cy="80" r="9" fill="#FF3B4E"/>',
        "dash": "".join(f'<rect x="{100 + i * 18}" y="{120 - h}" width="11" height="{h}" rx="3" fill="#fff" opacity="{.4 + i * .08}"/>' for i, h in enumerate([20, 34, 28, 46, 40, 58, 66])),
        "serp": '<rect x="92" y="44" width="136" height="22" rx="11" fill="none" stroke="#fff" stroke-width="2.5" opacity=".8"/><circle cx="210" cy="55" r="5" fill="none" stroke="#fff" stroke-width="2"/><rect x="92" y="78" width="110" height="8" rx="4" fill="#35D49A"/><rect x="92" y="94" width="136" height="6" rx="3" fill="#fff" opacity=".5"/><rect x="92" y="106" width="96" height="6" rx="3" fill="#fff" opacity=".3"/>',
        "page": '<rect x="104" y="34" width="112" height="92" rx="10" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/><rect x="104" y="34" width="112" height="30" rx="10" fill="#fff" opacity=".25"/><circle cx="126" cy="66" r="12" fill="#fff"/><rect x="146" y="76" width="56" height="7" rx="3" fill="#fff" opacity=".6"/><rect x="118" y="96" width="84" height="7" rx="3" fill="#fff" opacity=".35"/>',
    }[v]
    return f'''<svg viewBox="0 0 320 160" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>
<radialGradient id="a{k}" cx="20%" cy="25%" r="80%"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
<radialGradient id="b{k}" cx="90%" cy="90%" r="80%"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient></defs>
<rect width="320" height="160" fill="#0D1330"/><rect width="320" height="160" fill="url(#a{k})"/><rect width="320" height="160" fill="url(#b{k})"/>{glyph}</svg>'''


ILL = '<span class="ill">Illustrative</span>'


def visual(v, k=None):
    rating = '<div class="float f2"><span class="stars">★★★★★</span><b>4.9 rating</b><span class="k">4,860 Fiverr reviews</span></div>'
    if v in ("player", "music"):
        wave = ""
        if v == "music":
            wave = '<div class="wave">' + "".join(f'<i style="height:{h}%"></i>' for h in [30, 55, 40, 80, 60, 95, 70, 45, 85, 50, 65, 35, 75, 55, 90, 40, 60, 30]) + '</div>'
        return f'''<div class="vis"><div class="frame">
  <div class="player"><div class="play"></div><div class="ad">Sponsored · <i>Ad</i></div><div class="skip-ad">Skip ad ▸</div><div class="bar"></div></div>
  {wave}<div class="meta"><div class="av"></div><div class="lines"><i></i><i></i></div></div></div>
  {rating}<div class="float f1"><span class="k">Traffic source</span><b>YouTube advertising</b>{ILL}</div></div>'''
    if v == "phone":
        return f'''<div class="vis"><div class="phone"><div class="scr">
  <div class="side"><i></i><i></i><i></i></div>
  <div class="cap"><span class="ad">Sponsored</span><i></i><i></i></div></div></div>
  {rating}<div class="float f1"><span class="k">Placement</span><b>Shorts feed</b>{ILL}</div></div>'''
    if v == "podcast":
        return f'''<div class="vis"><div class="frame">
  <div class="player" style="aspect-ratio:16/8"><div class="play"></div><div class="ad">Sponsored · <i>Ad</i></div><div class="bar"></div></div>
  <div class="wave" style="height:50px">{"".join(f'<i style="height:{h}%"></i>' for h in [20, 45, 30, 60, 35, 70, 40, 25, 55, 30, 65, 45, 20, 50, 35, 60])}</div>
  <div class="meta"><div class="av"></div><div class="lines"><i></i><i></i></div></div></div>
  {rating}<div class="float f1"><span class="k">Targeting</span><b>Episode topic</b>{ILL}</div></div>'''
    if v == "thumbs":
        cols = [("#3A2A8C", "#B0263A"), ("#1F5A8C", "#7C5CFF"), ("#8C3A1F", "#E0304A"), ("#1F6B5A", "#3A2A8C"), ("#5B1F8C", "#FF3B4E"), ("#1F3A8C", "#FFB547")]
        th = "".join(f'<div style="background:linear-gradient(135deg,{a},{b})"></div>' for a, b in cols)
        return f'''<div class="vis"><div class="frame"><div class="thumbs">{th}</div>
  <div class="meta"><div class="av"></div><div class="lines"><i></i><i></i></div></div></div>
  {rating}<div class="float f1"><span class="k">Campaigns</span><b>One per video</b>{ILL}</div></div>'''
    if v == "target":
        return f'''<div class="vis"><div class="frame"><div class="target">
  <div class="t">Location: United States<span>✓ on</span></div><div class="t">Interests: matched to your niche<span>✓ on</span></div>
  <div class="t">Language: English<span>✓ on</span></div><div class="t">Placements: in-stream, in-feed<span>✓ on</span></div>
  <p class="ill" style="margin:4px 0 0">Illustrative targeting setup</p></div></div>{rating}</div>'''
    if v == "dash":
        bars = "".join(f'<i style="height:{h}%"></i>' for h in [28, 36, 33, 44, 40, 58, 66, 72])
        return f'''<div class="vis"><div class="frame"><div class="dash">
  <div class="row"><div class="kpi"><span class="k">Impressions</span><b>▲</b></div><div class="kpi"><span class="k">Clicks</span><b>▲</b></div><div class="kpi"><span class="k">Conversions</span><b>▲</b></div></div>
  <div class="bars">{bars}</div><p class="ill" style="margin:10px 0 0">Illustrative dashboard, not client data</p></div></div>{rating}</div>'''
    if v == "serp":
        return f'''<div class="vis"><div class="frame"><div class="serp">
  <div class="q">🔍 your best keyword</div>
  <div class="res win"><small>yourwebsite.com</small><i></i><i></i></div><div class="res"><i></i><i></i></div><div class="res"><i></i><i></i></div>
  <p class="ill" style="margin:6px 0 0">Illustrative search result</p></div></div>{rating}</div>'''
    if v == "page":
        return f'''<div class="vis"><div class="frame">
  <div class="player" style="aspect-ratio:16/6"></div>
  <div class="meta"><div class="av" style="width:64px;height:64px;margin-top:-40px;border:4px solid #0B1130"></div><div class="lines"><i></i><i></i></div></div>
  <div class="target" style="padding-top:0"><div class="t">Buttons and contact info<span>✓</span></div><div class="t">Business details<span>✓</span></div></div></div>{rating}</div>'''


def gig_card(k):
    g, p = GIGS[k], PAGES[k]
    tag = '<span class="tag">Year-end price</span>' if "Year-end" in g["price_note"] else ""
    return f'''<li class="gig" data-cat="{p["cat"]}"><div class="cov">{cover(k)}</div><div class="body">
<h3><a href="{gp(k)}">{e(g["name"])}</a></h3><p>{e(g["one"])}</p>
<div class="foot"><span class="from">From<b>${lowest(k)}</b></span>{tag}</div></div></li>'''


def initials(u):
    return (u[:1] or "?").upper()


def review_card(r):
    return f'''<div class="rev"><span class="stars" aria-label="{r["score"]} out of 5">{"★" * round(r["score"])}</span>
<blockquote>“{e(r["text"])}”</blockquote>
<div class="who"><span class="ini" aria-hidden="true">{initials(r["user"])}</span><span><b>{e(r["user"])}</b><br>{e(r["country"])} · {e(r["date"])}</span></div></div>'''


def faq_html(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in items)


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}


def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}


def tabs():
    b = '<button type="button" data-f="all" aria-pressed="true">All services</button>'
    b += "".join(f'<button type="button" data-f="{c}" aria-pressed="false">{e(n)}</button>' for c, n in CATS)
    return f'<div class="tabs" role="group" aria-label="Filter services">{b}</div>'


def cta_block(h, sub, href, label, gig=""):
    dg = f' data-gig="{gig}"' if gig else ""
    return f'''<section><div class="wrap"><div class="cta"><h2>{h}</h2><p class="lead">{sub}</p>
<div class="btns"><a class="btn btn-go" href="{href}"{dg} rel="noopener">{label}</a><a class="btn btn-ghost" href="/services.html">Browse all services</a></div></div></div></section>'''


# ---------- pages ----------
def home():
    cards = "".join(gig_card(k) for k in ORDER)
    revs = "".join(review_card(r) for r in REVIEWS[1:7])
    top = REVIEWS[0]
    fq = FAQ[:5]
    schema = [{"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Grow With Mehr",
               "publisher": {"@id": SITE + "/#mehr"}}, dict({"@context": "https://schema.org"}, **PERSON), faq_schema(fq)]
    body = f'''<main id="main">
<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="pill"><span class="dot"></span>Fiverr Pro · Top Rated</span>
    <h1 style="margin-top:20px">Get your video seen by the <span class="grad">right viewers</span>.</h1>
    <p class="lead">Real YouTube ads for music, Shorts, podcasts and brands. Targeted to the US, UK, Canada or worldwide. No bots. No fake views.</p>
    <div class="btns"><a class="btn btn-go" href="{fv('youtube-ads')}" data-gig="{GIGS['youtube-ads']['slug']}" rel="noopener">Promote my video from $10</a><a class="btn btn-ghost" href="#services">See all 15 services</a></div>
    <div class="trust"><div><b>4.9★</b><span>average rating</span></div><div><b>4,860</b><span>Fiverr reviews</span></div><div><b>Pro</b><span>Fiverr Pro seller</span></div><div><b>Top Rated</b><span>seller level</span></div></div>
    <p class="src">From my <a href="{FV}" rel="noopener">Fiverr profile</a>, Dec 2026.</p>
  </div>
  {visual("player")}
</div></section>

<section id="services" class="alt"><div class="wrap">
  <div class="sec-head"><h2>Pick your service</h2><p class="muted">Every service is a Fiverr gig, so your payment is protected until delivery.</p></div>
  {tabs()}
  <ul class="gigs" id="gigs">{cards}</ul>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>How it works</h2></div>
  <ol class="steps">
    <li><h3>Order and send your link</h3><p>Choose a package on Fiverr. I check your video meets ad policies first.</p></li>
    <li><h3>I build the targeting</h3><p>Countries, interests and topics that match your content.</p></li>
    <li><h3>Real viewers arrive</h3><p>See them in YouTube Analytics as advertising traffic. You get a summary at the end.</p></li>
  </ol>
</div></section>

<section class="alt"><div class="wrap">
  <div class="sec-head"><h2>Real ads. Not fake views.</h2><p class="muted">YouTube’s <a style="color:#FF8592" href="https://support.google.com/youtube/answer/3399767" rel="noopener">fake engagement policy</a> bans bots and forced views. Here’s the difference.</p></div>
  <div class="vs"><div class="good"><h3>What I do</h3><ul><li>Labelled ads through Google Ads</li><li>Targeting you can see and understand</li><li>Views appear as advertising traffic</li><li>Honest: no guaranteed numbers</li></ul></div>
  <div class="bad"><h3>What to avoid</h3><ul><li>“10,000 guaranteed views” for $5</li><li>“Our network” or “partner sites”</li><li>Views with zero watch time</li><li>Anything that risks your channel</li></ul></div></div>
</div></section>

<section><div class="wrap">
  <p class="big-quote">“{e(top["text"])}”</p>
  <p class="muted">{e(top["user"])} · {e(top["country"])} · Fiverr review</p>
  <div class="revs" style="margin-top:36px">{revs}</div>
  <div class="btns"><a class="btn btn-ghost" href="/results.html">Read more reviews</a></div>
</div></section>

<section class="alt"><div class="wrap faq"><div class="sec-head"><h2>Quick answers</h2></div>{faq_html(fq)}</div></section>
{cta_block("Your next video deserves real viewers.", "Start on Fiverr in two minutes. From $10.", fv("youtube-ads"), "Start on Fiverr", GIGS["youtube-ads"]["slug"])}
</main>
'''
    write("/index.html", head("YouTube Promotion with Real Google Ads | Grow With Mehr",
                              "Promote your YouTube video, Shorts, music or podcast with real Google Ads in the US, UK, Canada or worldwide. Fiverr Pro, 4.9★, 4,860 reviews. From $10.",
                              "/", schema) + header("") + body + footer())


GENERAL_FAQ_INCL = [("Is ad spend included?", "Yes. The price includes the ad budget, so you only send your link."),
                    ("Why order through Fiverr?", "Fiverr holds your payment until delivery and shows my full review history.")]
GENERAL_FAQ_OWN = [("Why order through Fiverr?", "Fiverr holds your payment until delivery and shows my full review history.")]


def gig_page(k):
    g, p = GIGS[k], PAGES[k]
    included = "included" in g["price_note"].lower() or "Year-end" in g["price_note"]
    pk = g["pk"]
    mid = 1 if len(pk) == 3 else -1
    cards = "".join(f'''<div class="pkg{' mid' if i == mid else ''}"><span class="nm">{e(n)}</span><div class="pr">${pr}</div><p>{e(d)}</p>
<a class="btn {'btn-go' if i == mid or len(pk) == 1 else 'btn-ghost'}" href="{fv(k)}" data-gig="{g['slug']}" rel="noopener">Order {e(n)}</a></div>''' for i, (n, pr, d) in enumerate(pk))
    who = "".join(f'<span class="pill">{e(w)}</span>' for w in p["who"])
    if p["cat"] == "yt":
        steps = [("Order on Fiverr", "Pick a package and send your video link."), ("I build the campaign", "Targeting, placements and ad setup, checked against Google’s ad policies."),
                 ("Watch real viewers arrive", "Track it in YouTube Analytics. Summary when the campaign ends.")]
    else:
        steps = [("Message and order", "Tell me your goal on Fiverr, then pick a package."), ("I set it up", "Built inside your own account, so you keep full control."),
                 ("Launch and improve", "Tested, monitored and handed over with a clear summary.")]
    st = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in steps)
    if k in ("music", "youtube-ads", "multi"):
        rv = [REVIEWS[i] for i in (0, 2, 5, 1)]
    elif p["cat"] == "yt":
        rv = [REVIEWS[i] for i in (1, 3, 4, 10)]
    else:
        rv = [REVIEWS[i] for i in (6, 7, 11, 12)]
    revs = "".join(review_card(r) for r in rv)
    faqs = p["faq"] + (GENERAL_FAQ_INCL if included and p["cat"] == "yt" else GENERAL_FAQ_OWN)
    rel = "".join(gig_card(r) for r in p["rel"])
    gl = guides_for(k)
    guides_html = ""
    if gl:
        guides_html = '<section><div class="wrap"><div class="sec-head"><h2>Guides</h2></div><ul class="posts">' + "".join(
            f'<li><time datetime="{a["modified"]}">{a["date_label"]}</time><h2><a href="{a["path"]}">{e(a["h1"])}</a></h2><p>{e(a["desc"])}</p></li>' for a in gl[:4]) + '</ul></div></section>'
    about_html = f'<section class="about-gig"><div class="wrap prose" style="max-width:820px">{p["about"]}</div></section>\n' if p.get("about") else ""
    price_note = g["price_note"]
    single = " single" if len(pk) == 1 else ""
    url = SITE + gp(k)
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": g["name"], "serviceType": g["name"], "description": p["desc"],
         "url": url, "provider": {"@id": SITE + "/#mehr", "@type": "Person", "name": "Mehr Ali"}, "areaServed": ["US", "GB", "CA", "Worldwide"],
         "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": str(lowest(k)), "highPrice": str(max(x for _, x, _ in pk)),
                    "offerCount": str(len(pk)), "url": fv(k)}},
        faq_schema(faqs), crumbs_schema([("Home", "/"), ("Services", "/services.html"), (g["name"], gp(k))])]
    body = f'''<main id="main">
<section class="gig-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/index.html">Home</a> / <a href="/services.html">Services</a> / {e(g["name"])}</nav>
  <div class="hero-grid">
    <div><h1>{e(p["h1"])}</h1><p class="lead">{e(p["hook"])}</p>
      <ul class="ticks">{"".join(f"<li>{e(t)}</li>" for t in p["ticks"])}</ul>
      <div class="btns"><a class="btn btn-go" href="{fv(k)}" data-gig="{g['slug']}" rel="noopener">Order from ${lowest(k)} on Fiverr</a><a class="btn btn-ghost" href="#packages">Compare packages</a></div>
      <p class="src">{e(price_note)}. Prices checked 2 Jan 2027; Fiverr always shows the latest.</p></div>
    {visual(p["vis"], k)}
  </div>
</div></section>

<section id="packages" class="alt{single}"><div class="wrap">
  <div class="sec-head"><h2>Packages</h2><p class="muted">{'Ad budget included. You only send the link.' if included and p['cat'] == 'yt' else 'Ad spend, where needed, is paid by you directly to the platform.' if p['cat'] in ('gads', 'social') and 'not included' in price_note else 'Ordered and paid safely through Fiverr.'}</p></div>
  <div class="pkgs">{cards}</div>
</div></section>

{about_html}<section><div class="wrap">
  <div class="sec-head"><h2>How it works</h2><div class="who-for" aria-label="Who it’s for"><span class="muted small" style="align-self:center">Great for:</span>{who}</div></div>
  <ol class="steps">{st}</ol>
</div></section>

<section class="alt"><div class="wrap">
  <div class="sec-head"><h2>From my Fiverr reviews</h2><p class="muted">Real reviews, word for word. <a style="color:#FF8592" href="{FV}" rel="noopener">See all 4,860</a>.</p></div>
  <div class="revs">{revs}</div>
</div></section>

<section><div class="wrap faq"><div class="sec-head"><h2>{e(g["name"])} FAQ</h2></div>{faq_html(faqs)}</div></section>

{guides_html}
<section class="alt"><div class="wrap"><div class="sec-head"><h2>Related services</h2></div><ul class="gigs">{rel}</ul></div></section>
{cta_block(f"Ready to start? From ${lowest(k)}.", e(p["hook"]), fv(k), "Order on Fiverr", g["slug"])}
</main>
<div class="sticky-buy"><span><span class="muted small">From</span> <b>${lowest(k)}</b></span><a class="btn btn-go btn-sm" href="{fv(k)}" data-gig="{g['slug']}" rel="noopener">Order on Fiverr</a></div>
'''
    write(gp(k), head(p["title"], p["desc"], gp(k), schema) + header("/services.html", "has-sticky") + body + footer())


def services_hub():
    cards = "".join(gig_card(k) for k in ORDER)
    # keep old anchors (#music etc.) working via hidden anchors that the script redirects
    anchors = "".join(f'<span id="{k}" data-go="{gp(k)}"></span>' for k in ORDER)
    il = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + gp(k), "name": GIGS[k]["name"]} for i, k in enumerate(ORDER)]}
    body = f'''<main id="main"><section class="hero" style="padding-bottom:20px"><div class="wrap">
  <h1>All services</h1><p class="lead">YouTube promotion with ad budget included, plus Google Ads, Meta and TikTok ads and SEO. Pick one to see packages and details.</p></div></section>
<section style="padding-top:20px"><div class="wrap">{anchors}{tabs()}<ul class="gigs" id="gigs">{cards}</ul></div></section>
{cta_block("Not sure which to pick?", "Message me on Fiverr with your link and goal. I usually reply within an hour.", FV, "Message me on Fiverr")}
</main>'''
    write("/services.html", head("Services: YouTube Promotion, Google & Social Ads, SEO",
                                 "All 15 services with current Fiverr prices: YouTube video, music, Shorts and podcast promotion, USA ads, Google Ads, Meta and TikTok ads, SEO audit.",
                                 "/services.html", [il, dict({"@context": "https://schema.org"}, **PERSON)]) + header("/services.html") + body + footer())


def results():
    revs = "".join(review_card(r) for r in REVIEWS)
    body = f'''<main id="main"><section class="hero" style="padding-bottom:20px"><div class="wrap">
  <h1>Client reviews</h1><p class="lead">Real Fiverr reviews, copied word for word. 4.9 average from 4,860 reviews.</p>
  <div class="btns"><a class="btn btn-go" href="{FV}" rel="noopener">Read all reviews on Fiverr</a></div>
  <p class="src">Numbers mentioned by clients are their own reports. Results vary and are never guaranteed.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="revs">{revs}</div></div></section>
{cta_block("Want results like these?", "Pick a service and start on Fiverr.", "/services.html", "Browse services")}</main>'''
    write("/results.html", head("Client Reviews | Grow With Mehr", "Real Fiverr reviews from musicians, creators and brands. 4.9★ average from 4,860 reviews.",
                                "/results.html", [dict({"@context": "https://schema.org"}, **PERSON)]) + header("/results.html") + body + footer())


def about():
    svc = "".join(f'<li><a href="{gp(k)}">{e(g["name"])}</a>: {e(g["one"])}</li>' for k, g in GIGS.items())
    guides_ = [a for a in ARTICLES if a["path"] in ("/blog/how-to-promote-youtube-video.html", "/blog/youtube-promotion-cost.html",
              "/blog/is-youtube-promotion-safe.html", "/blog/how-to-promote-music-video-youtube.html",
              "/blog/get-us-viewers-on-youtube.html", "/blog/what-seo-audit-should-cover.html")]
    gl = "".join(f'<li><a href="{a["path"]}">{e(a["h1"])}</a></li>' for a in guides_)
    prof = "".join(f'<li><a href="{u}" rel="noopener me">{e(u.split("//")[1].rstrip("/"))}</a></li>' for u in SAMEAS)
    body = f'''<main id="main"><section class="hero"><div class="wrap hero-grid">
  <div><h1>Hi, I’m <span class="grad">Mehr Ali</span>.</h1>
  <p class="lead">Google-certified digital marketer. Helping creators, artists and businesses get seen through Fiverr since 2018.</p>
  <p class="muted">Most of my work is YouTube promotion with real ads. I also run Google Search, Meta and TikTok campaigns, set up conversion tracking and audit websites for SEO and AI search. Fiverr Pro, Top Rated, 4.9★ from 4,860 reviews, with most clients in the US, UK and Canada.</p>
  <div class="btns"><a class="btn btn-go" href="{FV}" rel="noopener">Work with me on Fiverr</a><a class="btn btn-ghost" href="/results.html">Read client reviews</a></div></div>
  <div class="card"><h2 style="font-size:1.4rem">How I work</h2><ul class="ticks">
    <li>Real ads only. No bots, exchanges or click farms.</li><li>No fake promises or guaranteed numbers.</li>
    <li>Your video is checked against ad policies first.</li><li>Replies usually within about an hour.</li><li>Clear summary at the end of every campaign.</li></ul>
    <p class="small muted" style="margin-top:16px">English and Urdu (fluent) · Spanish and Portuguese (conversational) · German and French (basic)</p></div>
</div></section>
<section><div class="wrap article" style="padding-top:0">
  <h2>Key facts</h2>
  <dl class="facts">
    <dt>Name</dt><dd>Mehr Ali (Fiverr: <a href="{FV}" rel="noopener">mehrali155</a>)</dd>
    <dt>What I do</dt><dd>YouTube video, Shorts, music and podcast promotion with Google Ads; Google Search ads; conversion tracking; Facebook, Instagram and TikTok ads; SEO and AI search audits; one-to-one Google Ads coaching</dd>
    <dt>Working since</dt><dd>2018, through Fiverr</dd>
    <dt>Fiverr status</dt><dd>Fiverr Pro and Top Rated seller, 4.9 average from 4,860 reviews</dd>
    <dt>Clients</dt><dd>Creators, independent artists, podcasters, startups and businesses, mostly in the US, UK and Canada</dd>
    <dt>Prices</dt><dd>From $10 on Fiverr; every package and price is on the <a href="/services.html">services page</a></dd>
  </dl>
  <h2>How a YouTube promotion campaign works</h2>
  <ol>
    <li>You send the video link and tell me who it is for (genre, topic, language, countries).</li>
    <li>I check the video is eligible for ads and research matching audience interests, topics and placements.</li>
    <li>I set up and run the Google Ads campaign, then monitor and adjust it while it runs.</li>
    <li>You see the results in your own YouTube Analytics, and I send a summary at the end.</li>
  </ol>
  <p>For the promotion packages the ad spend is included in the price. For the Google Ads setup, Search ads and TikTok services, the campaign runs in your own account and you pay the ad budget to the platform directly. Views, subscribers and sales depend on the content and how viewers respond, so I never guarantee fixed numbers.</p>
  <h2>What I won’t do</h2>
  <p>No bots, view exchanges, click farms or fake engagement, which break <a href="https://support.google.com/youtube/answer/3399767" rel="noopener">YouTube’s fake engagement policy</a>. No drugs, gambling or explicit content. If a video can’t be advertised under Google’s policies, I tell you before you pay for anything.</p>
  <h2>Services</h2>
  <ul>{svc}</ul>
  <h2>Guides I’ve written</h2>
  <p>The <a href="/blog/">guides on this site</a> explain how YouTube and Google Ads features work, with links to the official help pages they are based on. Good places to start:</p>
  <ul>{gl}</ul>
  <h2>Find me elsewhere</h2>
  <ul>{prof}</ul>
</div></section>
{cta_block("Have a video to promote?", "Send the link on Fiverr and I’ll suggest the right package.", FV, "Message me on Fiverr")}</main>'''
    prof_schema = {"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + "/about.html",
                   "dateModified": "2026-12-18", "mainEntity": PERSON}
    write("/about.html", head("About Mehr Ali | YouTube Promotion and Paid Ads Specialist",
                              "Mehr Ali, Google-certified digital marketer: YouTube promotion with real Google Ads, plus Google, Meta and TikTok ads and SEO audits. Fiverr Pro, Top Rated, 4.9★ from 4,860 reviews since 2018.",
                              "/about.html", [prof_schema]) + header("/about.html") + body + footer())

def faq_page():
    body = f'''<main id="main"><section class="hero" style="padding-bottom:20px"><div class="wrap"><h1>FAQ</h1><p class="lead">Straight answers about safety, cost and results.</p></div></section>
<section style="padding-top:10px"><div class="wrap faq">{faq_html(FAQ)}</div></section>
{cta_block("Still have a question?", "Message me on Fiverr. I usually reply within an hour.", FV, "Message me on Fiverr")}</main>'''
    write("/faq.html", head("YouTube Promotion FAQ: Safety, Cost and Results | Grow With Mehr",
                            "Is YouTube promotion safe? What does it cost? Can you target the US? Answers to common questions before you order.",
                            "/faq.html", [faq_schema(FAQ)]) + header("/faq.html") + body + footer())


def blog():
    lis = "".join(f'<li><time datetime="{a["modified"]}">{a["date_label"]}</time><h2><a href="{a["path"]}">{e(a["h1"])}</a></h2><p>{e(a["desc"])}</p></li>' for a in ARTICLES)
    body = f'''<main id="main"><section class="hero" style="padding-bottom:20px"><div class="wrap"><h1>Guides</h1><p class="lead">Honest, practical guides to promoting YouTube videos and Shorts.</p></div></section>
<section style="padding-top:10px"><div class="wrap"><ul class="posts">{lis}</ul></div></section></main>'''
    write("/blog/", head("YouTube Promotion Guides | Grow With Mehr", "Guides on promoting YouTube videos and Shorts, real ads vs fake views, promotion costs and Google Ads.",
                         "/blog/", [{"@context": "https://schema.org", "@type": "Blog", "name": "Grow With Mehr Guides", "url": SITE + "/blog/", "author": {"@id": SITE + "/#mehr"}}])
          + header("/blog/") + body + footer())
    for a in ARTICLES:
        url = SITE + a["path"]
        schema = [{"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "url": url,
                   "datePublished": a["published"], "dateModified": a["modified"], "image": OG, "author": PERSON,
                   "publisher": {"@type": "Organization", "name": "Grow With Mehr", "logo": {"@type": "ImageObject", "url": SITE + "/images/profile.jpg"}},
                   "mainEntityOfPage": url}, crumbs_schema([("Home", "/"), ("Guides", "/blog/"), (a["short"], a["path"])])]
        fq = ""
        if a.get("faq"):
            schema.append(faq_schema(a["faq"]))
            fq = "<h2>FAQ</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(t)}</p>" for q, t in a["faq"])
        cta = a["cta"]
        others = [b for b in ARTICLES if b is not a]
        others = [b for b in others if b.get("gig") == a.get("gig")] + [b for b in others if b.get("gig") != a.get("gig") and b.get("gig") in ("youtube-ads", "music", "shorts", "niche-targeted", "google-ads") ] + [b for b in others if b.get("gig") != a.get("gig")]
        seen, pick = set(), []
        for b in others:
            if b["path"] not in seen:
                seen.add(b["path"]); pick.append(b)
        rel = "".join(f'<li><a href="{b["path"]}">{e(b["h1"])}</a></li>' for b in pick[:6]) + '<li><a href="/blog/">All guides</a></li>'
        body = f'''<main id="main"><article class="article">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/index.html">Home</a> / <a href="/blog/">Guides</a> / {e(a["short"])}</nav>
  <h1>{e(a["h1"])}</h1><p class="byline">By <a href="/about.html">Mehr Ali</a>, Fiverr Pro YouTube promotion specialist · Updated {a["date_label"]}</p>
  <div class="answer"><p>{a["answer"]}</p></div>{a["body"]}{fq}
  <div class="box"><h2>{e(cta[0])}</h2><p class="muted">{e(cta[1])}</p><div class="btns"><a class="btn btn-go" href="{FV}/{cta[2]}" data-gig="{cta[2]}" rel="noopener">{e(cta[3])}</a><a class="btn btn-ghost" href="/services.html">All services</a></div></div>
  {AUTHOR_BOX}
</article><nav class="related" aria-label="More guides"><h2 style="font-size:1.2rem">More guides</h2><ul>{rel}</ul></nav></main>'''
        write(a["path"], head(SEO_TITLES.get(a["path"], a["title"]), a["desc"], a["path"], schema, "article",
                              f'<meta property="article:published_time" content="{a["published"]}">\n<meta property="article:modified_time" content="{a["modified"]}">\n')
              + header("/blog/") + body + footer())


INDEXNOW_KEY = "7f3c9a2e5b8d4f61a0c2e9b7d5f3a1c8"
HTACCESS = """# Grow With Mehr - performance, security and canonical host
Options -Indexes
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# www -> non-www (one canonical host)
RewriteCond %{HTTP_HOST} ^www\\.growwithmehr\\.com$ [NC]
RewriteRule ^(.*)$ https://growwithmehr.com/$1 [R=301,L]
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css text/plain text/xml application/javascript application/json application/xml image/svg+xml
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/html "access plus 1 hour"
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType image/webp "access plus 1 year"
</IfModule>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
</IfModule>
"""


def misc():
    body = '''<main id="main"><section class="hero"><div class="wrap"><h1>Page not found.</h1><p class="lead">The link may be old. Try the services list or the home page.</p>
<div class="btns"><a class="btn btn-go" href="/services.html">See services</a><a class="btn btn-ghost" href="/index.html">Home</a></div></div></section></main>'''
    write("/404.html", head("Page not found | Grow With Mehr", "This page doesn't exist.", "/404.html", []) + header("") + body + footer())
    urls = [("/", "1.0"), ("/services.html", "0.9")] + [(gp(k), "0.9") for k in ORDER] + \
           [("/results.html", "0.6"), ("/about.html", "0.5"), ("/faq.html", "0.6"), ("/blog/", "0.6")] + [(a["path"], "0.7") for a in ARTICLES]
    # real last-changed dates; pages without a known date get no lastmod
    amod = {a["path"]: a["modified"] for a in ARTICLES}
    amod["/blog/"] = max(amod.values())
    amod.update({gp(k): PAGES[k].get("modified", "2026-12-18") for k in ORDER})
    lm = lambda u: f"<lastmod>{amod[u]}</lastmod>" if u in amod else ""
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc>{lm(u)}<priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n"
    write("/sitemap.xml", sm)
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("/.htaccess", HTACCESS)
    write(f"/{INDEXNOW_KEY}.txt", INDEXNOW_KEY + "\n")
    llms = ("# Grow With Mehr\n\n> Mehr Ali (Fiverr Pro, Top Rated seller mehrali155) helps creators, artists and businesses in the US, UK and Canada "
            "grow on YouTube with real Google Ads promotion, and runs Google, Meta and TikTok ad campaigns and SEO / AI-search audits. "
            "Services are ordered through Fiverr.\n\n## Services\n" +
            "".join(f"- [{GIGS[k]['name']}]({SITE}{gp(k)})\n" for k in ORDER) +
            "\n## Guides\n" + "".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}\n" for a in ARTICLES) +
            f"\n## About\n- [About Mehr Ali]({SITE}/about.html)\n- [FAQ]({SITE}/faq.html)\n- [Fiverr profile]({FV})\n")
    write("/llms.txt", llms)
    write("/favicon.svg", LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"') + "\n")
    for f in ("styles.css", "script.js"):
        shutil.copy(os.path.join(HERE, "src", f), os.path.join(OUT, f))
    shutil.copytree(os.path.join(HERE, "src", "images"), os.path.join(OUT, "images"))


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    home(); services_hub(); results(); about(); faq_page(); blog(); misc()
    for k in ORDER:
        gig_page(k)
    print("built", sum(len(f) for _, _, f in os.walk(OUT)), "files")
