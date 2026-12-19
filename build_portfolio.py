"""Builds the portfolio's HTML pages and style.css.

Edit the content and layout here, then run:

    python3 build_portfolio.py
    python3 check_site.py

Every generated page is plain HTML and CSS. There is no JavaScript.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://dnstroupe.github.io/data-design-portfolio/"
EMAIL = "d.n.stroupe@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/david-stroupe/"
RESUME = "david-stroupe-resume.pdf"
DASHBOARD = "https://dnstroupe.github.io/kb-journey-audit/dashboard/"
AUDIT_REPO = "https://github.com/dnstroupe/kb-journey-audit"
AUDIT_FIGMA = "https://www.figma.com/design/G8U6Lcc9NBEJp7df19JyPW/?node-id=5-110"
AUDIT_PROTO = "https://www.figma.com/proto/G8U6Lcc9NBEJp7df19JyPW/After-the-Search?node-id=5-110&starting-point-node-id=5%3A110"


# ---------------------------------------------------------------- styles

CSS = r"""
@font-face{font-family:"Newsreader";font-style:normal;font-weight:200 800;font-display:swap;src:url(fonts/newsreader-latin-opsz-normal.woff2) format("woff2")}
@font-face{font-family:"Newsreader";font-style:italic;font-weight:200 800;font-display:swap;src:url(fonts/newsreader-latin-opsz-italic.woff2) format("woff2")}
@font-face{font-family:"Public Sans";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/public-sans-latin-wght-normal.woff2) format("woff2")}
@font-face{font-family:"Public Sans";font-style:italic;font-weight:100 900;font-display:swap;src:url(fonts/public-sans-latin-wght-italic.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Mono";font-style:normal;font-weight:400;font-display:swap;src:url(fonts/ibm-plex-mono-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Mono";font-style:normal;font-weight:500;font-display:swap;src:url(fonts/ibm-plex-mono-latin-500-normal.woff2) format("woff2")}

:root{
  --paper:#f6f3ed; --sheet:#fffdf9; --well:#ece7de;
  --ink:#17191c; --ink-2:#33383e; --muted:#575c63; --rule:#cdc5b6;
  --signal:#0b6b5e; --signal-wash:#dcece7;
  --night:#17191c; --night-text:#f3f1ec; --night-muted:#c4c8c6; --mint:#a8e0d0;
  --serif:"Newsreader",Georgia,"Times New Roman",serif;
  --sans:"Public Sans",-apple-system,"Segoe UI",Arial,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
  --measure:40rem; --wide:72.5rem;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 1.125rem/1.6 var(--sans)}
img,svg{max-width:100%;height:auto}
a{color:inherit;text-decoration-thickness:1px;text-underline-offset:.22em}
a:hover{color:var(--signal);text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--signal);outline-offset:4px;border-radius:2px}
main:focus{outline:none}
a{scroll-margin-block:24px}
.skip{position:absolute;left:12px;top:-80px;background:var(--ink);color:var(--paper);padding:10px 14px;z-index:5;text-decoration:none}
.skip:focus{top:12px}
.wrap{max-width:var(--wide);margin:0 auto;padding:0 2rem}
.visually-hidden{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

/* header */
.site-header{display:flex;justify-content:space-between;align-items:center;gap:1rem 2rem;flex-wrap:wrap;padding:1.25rem 0;border-bottom:1px solid var(--rule)}
.brand{display:flex;flex-direction:column;text-decoration:none;line-height:1.15}
.brand strong{font:500 1.375rem/1.1 var(--serif);letter-spacing:-.01em}
.brand span{font:500 .75rem/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-top:.2rem}
.site-nav{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem;font-size:.9375rem}
.site-nav a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none}
.site-nav a:hover,.site-nav a[aria-current]{text-decoration:underline}

/* type */
h1,h2{font-family:var(--serif);font-weight:500;letter-spacing:-.018em;font-optical-sizing:auto}
h1{font-size:clamp(2.6rem,5.6vw,4.35rem);line-height:1.02;margin:.5rem 0 1.25rem;max-width:15ch}
h2{font-size:clamp(2rem,4vw,3rem);line-height:1.06;margin:.25rem 0 .75rem}
h3{font:650 1.25rem/1.3 var(--sans);margin:2rem 0 .5rem;letter-spacing:-.005em}
p{margin:0 0 1rem;max-width:var(--measure)}
.label{font:500 .8125rem/1.5 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin:0 0 .5rem}
.label b{color:var(--signal);font-weight:500}
.subhead{font:italic 400 clamp(1.3rem,2.2vw,1.625rem)/1.35 var(--serif);color:var(--ink-2);max-width:40ch;margin:0 0 1.25rem}
.lead{font-size:1.25rem;line-height:1.55;color:var(--ink-2)}
.small{font-size:.9375rem;color:var(--muted)}
code{font:400 .92em var(--mono);background:var(--well);padding:.05em .3em;border-radius:3px}
.arrow{display:inline-block;margin-left:.25em;text-decoration:none}

/* the signature: a rule that breaks where something is missing */
.break{position:relative;height:9px;border:0;margin:0;background:linear-gradient(to right,var(--rule) 0 61%,transparent 61% 67%,var(--rule) 67%) center/100% 1px no-repeat}
.break::before,.break::after{content:"";position:absolute;top:2px;width:5px;height:5px;border-radius:50%;background:var(--rule)}
.break::before{left:calc(61% - 3px)}.break::after{left:calc(67% - 2px)}

/* buttons and actions */
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:.75rem 1.75rem;margin:1.5rem 0 0}
.button{display:inline-flex;align-items:center;min-height:48px;padding:.65rem 1.15rem;background:var(--ink);color:var(--paper);text-decoration:none;font-weight:600;border-radius:3px}
.button:hover{background:var(--signal);color:#fff}
.actions a:not(.button){display:inline-flex;align-items:center;min-height:44px}

/* hero */
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,19rem);gap:2rem 4rem;align-items:end;padding:2.75rem 0 2.75rem}
.hero .lead{max-width:36rem}
.facts{margin:0;padding:1.25rem 0 0;border-top:1px solid var(--rule);display:grid;gap:.9rem;font-size:.9375rem}
.facts div{display:grid;gap:.1rem}
.facts dt{font:500 .75rem/1.4 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.facts dd{margin:0;color:var(--ink)}

/* projects */
.project{padding:4rem 0}
.project-head{max-width:46rem}
.evidence{display:flex;flex-wrap:wrap;gap:.35rem 2rem;margin:0 0 2rem;padding:0;font:400 .8125rem/1.5 var(--mono);color:var(--ink-2)}
.evidence div{display:flex;gap:.45rem}
.evidence dt{color:var(--muted);text-transform:uppercase;letter-spacing:.05em}
.evidence dd{margin:0}
.annotated{display:grid;grid-template-columns:minmax(0,1fr) 17rem;gap:1.5rem 2.5rem;margin:0;align-items:start}
.annotated figcaption{grid-column:1/-1;font-size:.875rem;color:var(--muted);margin-top:-.5rem}
.notes{list-style:none;margin:0;padding:0;counter-reset:note;display:grid;gap:1.1rem;font-size:.9688rem;line-height:1.5}
.notes li{counter-increment:note;display:grid;grid-template-columns:1.6rem minmax(0,1fr);gap:.6rem}
.notes li::before,.mark{content:counter(note);display:inline-grid;place-items:center;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--signal);color:#fff;font:500 .78rem/1 var(--mono)}
.mark{flex:none;margin-right:.55rem}
.body-cols{display:grid;grid-template-columns:minmax(0,1fr) 17rem;gap:2.5rem;margin-top:2rem}

/* product replica frames (the product keeps its own colors) */
.frame{background:var(--sheet);border:1px solid var(--rule);border-radius:10px;padding:1.5rem;box-shadow:0 1px 0 rgba(0,0,0,.03),0 12px 30px -18px rgba(23,25,28,.35)}
.frame.audit{--accent:#6544be;--ticket:#92344e;font-size:.9375rem;color:#201e30}
.frame-title{font:650 1.25rem/1.25 var(--sans);margin:0 0 .35rem;color:#201e30}
.frame-note{color:#605f71;font-size:.875rem;margin-bottom:1rem}
.journeys{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
.journey{border:1px solid #dedce6;border-radius:10px;padding:1rem;background:#fff}
.j-head{font-weight:650;margin:0 0 .6rem;color:#201e30}
.events{list-style:none;margin:0;padding:0;display:grid;gap:.75rem}
.events li{display:flex;align-items:flex-start;line-height:1.45}
.events li>span:last-child{min-width:0}
.events time{font:500 .8125rem/1.45 var(--mono);color:#605f71;margin-right:.4rem}
.events .zero{color:var(--ticket);font-weight:650}
.events .gap{display:block;font-size:.8125rem;color:#605f71}
.events .match{display:block;font-size:.8125rem;color:var(--accent);font-weight:600}
.j-foot{font-size:.8125rem;color:#605f71;margin:.75rem 0 0}
.events .dot{flex:none;width:1.5rem;height:1.5rem;margin-right:.55rem;display:inline-grid;place-items:center}
.events .dot::before{content:"";width:7px;height:7px;border-radius:50%;background:#6544be}

/* operational dashboard wireframe (illustration) */
.frame.wire{font-size:.875rem;color:#24313a;background:#fbfbfa}
.wire-top{display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap;padding-bottom:.9rem;border-bottom:1px solid #d9dcd8;margin-bottom:1rem}
.wire-top strong{font-size:1rem}
.wire-select{border:1px solid #9aa3a7;border-radius:6px;padding:.35rem .7rem;background:#fff}
.wire-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.75rem}
.wire-card{background:#fff;border:1px solid #d9dcd8;border-radius:8px;padding:.85rem;grid-column:span 3;min-width:0}
.wire-card.third{grid-column:span 2}.wire-card.full{grid-column:1/-1}
.wire-card p{margin:0 0 .5rem;font-weight:650;display:flex;align-items:center;gap:.4rem}
.wire-row{display:flex;justify-content:space-between;align-items:center;gap:.5rem;padding:.35rem 0;border-top:1px solid #eceeec}
.ph{display:block;height:.55rem;border-radius:3px;background:#d5dad7;flex:1;max-width:11rem}
.ph.short{max-width:6rem}
.pill{font-size:.75rem;padding:.1rem .45rem;border-radius:999px;background:#f6e2d2;color:#7a3a0b;white-space:nowrap}
.tabs{display:flex;gap:.3rem;margin-bottom:.4rem}
.tabs span{font:500 .75rem/1 var(--mono);border:1px solid #9aa3a7;border-radius:4px;padding:.3rem .45rem}
.tabs span:first-child{background:#24313a;color:#fff;border-color:#24313a}
.ask{border:1px solid #9aa3a7;border-radius:6px;padding:.45rem .6rem;background:#fff;color:#4a555c;margin-bottom:.5rem}

/* interrupt study (illustration) */
.interrupt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
.req{background:#fff;border:1px solid #c9c4ba;border-radius:10px;padding:1rem}
.req .tag{font:500 .75rem/1 var(--mono);letter-spacing:.06em;background:#ece7de;padding:.3rem .5rem;border-radius:4px;display:inline-block}
.req .req-title{font:600 1.35rem/1.2 var(--serif);margin:.6rem 0 .2rem}
.req p{margin:0 0 .75rem}
.notice{display:flex;gap:.5rem;align-items:center;border-radius:6px;padding:.6rem .75rem;font-weight:600;margin:0}
.notice.warn{background:#fbe9d7;color:#6e330a;border:1px solid #d59a63}
.notice.ok{background:#dff0e4;color:#1d5531;border:1px solid #79b18b}
.notice span[aria-hidden]{font-size:1.1rem}

/* open-source data work */
.figures{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5rem;margin:1.5rem 0;max-width:46rem}
.figures figure{margin:0}
.figures figcaption{font:500 .8125rem/1.5 var(--mono);color:var(--muted);margin:.4rem 0}
.oss{list-style:none;margin:2rem 0 0;padding:0;border-top:1px solid var(--rule)}
.oss li{display:grid;grid-template-columns:12rem minmax(0,1fr);gap:.5rem 2rem;padding:1.25rem 0;border-bottom:1px solid var(--rule)}
.oss h3{margin:0;font-size:1.0625rem}
.oss p{margin:0 0 .4rem}
.status{font:500 .75rem/1.5 var(--mono);letter-spacing:.04em;text-transform:uppercase;color:var(--signal)}
.map-pair{display:grid;grid-template-columns:repeat(2,minmax(0,12rem));gap:.75rem;margin:.75rem 0}
.map-pair figure{margin:0}.map-pair figcaption{font-size:.8125rem;color:var(--muted)}

/* earlier work list */
.ledger{list-style:none;margin:1.5rem 0 0;padding:0;border-top:1px solid var(--ink)}
.ledger li{display:grid;grid-template-columns:minmax(0,15rem) minmax(0,1fr) auto;gap:.25rem 2rem;align-items:baseline;padding:1.1rem 0;border-bottom:1px solid var(--rule)}
.ledger h3{margin:0;font-size:1.0625rem}
.ledger p{margin:0}
.ledger .where{font:400 .8125rem/1.5 var(--mono);color:var(--muted)}
.ledger a{white-space:nowrap}

/* stillroom image */
.shot{margin:0}
.shot img{display:block;width:100%;border:1px solid var(--rule);border-radius:10px}
@media (max-width:700px){.shot img{max-width:20rem;margin:0 auto}}
.shot figcaption{font-size:.875rem;color:var(--muted);margin-top:.6rem}

/* quote */
.principle{padding:4rem 0}
.principle p:not(.label){font:400 clamp(1.6rem,3vw,2.25rem)/1.3 var(--serif);max-width:28ch;letter-spacing:-.01em}

/* case-study pages */
.case-intro{padding:3rem 0 2rem;max-width:48rem}
.back{display:inline-flex;align-items:center;min-height:44px;font-size:.9375rem;text-decoration:none;color:var(--muted)}
.back:hover{color:var(--signal)}
.prose{max-width:var(--measure)}
.prose h2{font-size:clamp(1.75rem,3vw,2.25rem);margin-top:3.25rem}
.prose ul,.prose ol{padding-left:1.25rem;margin:0 0 1rem}
.prose li{margin:.35rem 0}
.prose .notes,.prose .funnel,.prose .events{padding-left:0}
.nowrap,.nowrap a{white-space:nowrap}
.oss p:last-child>a,.facts dd>a,td>a,.small>a,.prose p>a:only-child{display:inline-block;padding:.25rem 0}
.case-layout{display:grid;grid-template-columns:minmax(0,1fr) 16rem;gap:3rem;padding:1rem 0 3rem}
.case-layout aside .facts{position:sticky;top:1.5rem}
table{border-collapse:collapse;width:100%;font-size:.9375rem;margin:1rem 0 1.5rem}
th,td{text-align:left;vertical-align:top;padding:.65rem .75rem .65rem 0;border-bottom:1px solid var(--rule)}
th{font:500 .75rem/1.4 var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--muted);border-bottom:1px solid var(--ink)}
.table-scroll{overflow-x:auto}
.funnel{list-style:none;margin:1rem 0 1.5rem;padding:0;display:grid;gap:.5rem;max-width:var(--measure)}
.funnel li{display:grid;grid-template-columns:10rem minmax(0,1fr) 3.5rem;gap:.75rem;align-items:center;font-size:.9375rem}
.funnel .bar{height:.85rem;background:var(--signal);border-radius:2px}
.funnel .bar.alert{background:#92344e}
.funnel b{font:500 .875rem/1 var(--mono);text-align:right}
.prose .annotated{grid-template-columns:minmax(0,1fr);margin:1.5rem 0}.prose .notes{grid-template-columns:minmax(0,1fr)}
.callout{border-left:3px solid var(--signal);padding:.25rem 0 .25rem 1rem;margin:1.5rem 0;max-width:var(--measure)}

/* contact block */
.contact{background:var(--night);color:var(--night-text);margin-top:2rem}
.contact .wrap{padding-top:4rem;padding-bottom:4rem}
.contact h2{color:var(--night-text);max-width:18ch}
.contact p{color:var(--night-muted)}
.contact .label{color:var(--night-muted)}
.contact .button{background:var(--mint);color:#11221e}
.contact .button:hover{background:#d0f2e8;color:#11221e}
.contact a{color:var(--night-text)}
.contact :focus-visible{outline-color:var(--mint)}
.site-footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem 2rem;padding:1.5rem 0 2.5rem;border-top:1px solid #3c4248;font-size:.875rem;color:var(--night-muted)}
.site-footer a{display:inline-flex;align-items:center;min-height:44px}

/* about */
.about-grid{display:grid;grid-template-columns:minmax(0,1fr) 18rem;gap:3rem}
.note{border-left:3px solid var(--rule);padding-left:1rem;color:var(--muted);font-size:.9375rem}

@media (max-width:1060px){
  .annotated,.body-cols,.case-layout,.about-grid{grid-template-columns:minmax(0,1fr)}
  .notes{grid-template-columns:repeat(auto-fit,minmax(14rem,1fr))}
  .case-layout aside .facts{position:static}
}
@media (max-width:820px){
  .hero{grid-template-columns:minmax(0,1fr);padding-top:2.5rem;align-items:start}
  .ledger li{grid-template-columns:minmax(0,1fr)}
  .oss li{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:700px){
  body{font-size:1.0625rem}
  .wrap{padding:0 1.25rem}
  .project{padding:3rem 0}
  .journeys,.interrupt,.figures{grid-template-columns:minmax(0,1fr)}
  .wire-card,.wire-card.third{grid-column:1/-1}
  .frame{padding:1rem}
  .notes{grid-template-columns:minmax(0,1fr)}
  .evidence{display:grid;gap:.35rem}
  .funnel li{grid-template-columns:7.5rem minmax(0,1fr) 3rem}
  .site-nav{gap:.25rem 1.1rem}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media (forced-colors:active){.button{border:2px solid ButtonText}.frame,.req,.journey,.wire-card{border:1px solid CanvasText}.mark,.notes li::before{border:1px solid CanvasText}}
@media print{.site-header nav,.skip,.contact .button{display:none}body{background:#fff}}
"""


# ---------------------------------------------------------------- helpers

def ext(href, text, cls=""):
    """A link that leaves this site. The arrow is decorative."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{escape(href)}">{text}<span class="arrow" aria-hidden="true">↗</span></a>'


def internal(href, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{escape(href)}">{text}<span class="arrow" aria-hidden="true">→</span></a>'


def evidence(*pairs):
    items = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in pairs)
    return f'<dl class="evidence" aria-label="What is real in this project">{items}</dl>'


NAV_ITEMS = [("index.html#work", "Work"), ("about.html", "About"), (RESUME, "Résumé (PDF)"), ("#contact", "Contact")]


def header(current="", root=""):
    links = []
    for href, label in NAV_ITEMS:
        target = href if href.startswith("#") else root + href
        cur = ' aria-current="page"' if label == current else ""
        links.append(f'<a href="{target}"{cur}>{label}</a>')
    return (f'<a class="skip" href="#main">Skip to content</a><div class="wrap"><header class="site-header">'
            f'<a class="brand" href="{root}index.html"><strong>David Stroupe</strong><span>Data visualization · UX</span></a>'
            f'<nav class="site-nav" aria-label="Main">{"".join(links)}</nav></header></div>')


def contact(root=""):
    return (f'<section class="contact" id="contact" aria-labelledby="contact-title"><div class="wrap">'
            f'<p class="label">Contact</p><h2 id="contact-title">Let’s talk about the work your team needs.</h2>'
            f'<p>I’m glad to talk about data visualization, dashboard design, and UX for operational and enterprise tools. Email is the fastest way to reach me.</p>'
            f'<div class="actions"><a class="button" href="mailto:{EMAIL}">Email {EMAIL}</a>'
            f'{ext(LINKEDIN, "LinkedIn")}<a href="{root}{RESUME}">Résumé (PDF)</a></div>'
            f'<footer class="site-footer"><span>David Stroupe · Baltimore, Maryland</span>'
            f'<span><a href="{root}accessibility.html">Accessibility</a> · '
            f'<a href="https://github.com/dnstroupe/data-design-portfolio">Site source on GitHub</a></span></footer>'
            f'</div></section>')


def page(name, title, desc, body, current="", root="", image=None):
    url = SITE + ("" if name == "index.html" else name)
    og_image = SITE + "og-image.png"
    head = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{title}</title><meta name="description" content="{escape(desc)}">'
        '<meta name="theme-color" content="#f6f3ed">'
        f'<link rel="icon" href="{root}favicon.svg" type="image/svg+xml"><link rel="icon" href="{root}favicon.png" type="image/png" sizes="32x32">'
        f'<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">'
        f'<link rel="preload" href="{root}fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>'
        f'<link rel="preload" href="{root}fonts/public-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
        f'<link rel="stylesheet" href="{root}style.css">'
        f'<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}">'
        f'<meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        '<meta property="og:image:alt" content="David Stroupe: dashboards that show what the numbers leave out.">'
        '<meta name="twitter:card" content="summary_large_image">'
        f'<link rel="canonical" href="{url}">'
        '</head><body>'
    )
    html = head + header(current, root) + f'<main id="main" tabindex="-1"><div class="wrap">{body}</div></main>' + contact(root) + "</body></html>"
    (ROOT / name).write_text(html)


# ---------------------------------------------------------------- shared figures

TWO_JOURNEYS = """
<figure class="annotated" aria-labelledby="{id}-cap">
<div class="frame audit">
<p class="frame-title">Two journeys, same phrase.</p>
<p class="frame-note">Two different employees searched an hour apart on January 7. These timelines illustrate their next steps. This was not a controlled test.</p>
<div class="journeys">
<section class="journey" aria-label="Finance employee, January 7">
<p class="j-head">Finance · 2026-01-07 · pay</p>
<ol class="events">
<li><span class="mark" aria-hidden="true">1</span><span><time>09:00 UTC</time>Searched “change bank details” · <span class="zero">0 results</span></span></li>
<li><span class="mark" aria-hidden="true">2</span><span><time>09:06 UTC</time>Searched “direct deposit” · 2 results<span class="gap">+6 min since previous event</span></span></li>
<li><span class="dot" aria-hidden="true"></span><span><time>09:07 UTC</time>Opened article · 52 seconds on page<span class="gap">+1 min since previous event</span></span></li>
</ol>
<p class="j-foot">No same-topic ticket matched within four hours.</p>
</section>
<section class="journey" aria-label="Operations employee, January 7">
<p class="j-head">Operations · 2026-01-07 · pay</p>
<ol class="events">
<li><span class="mark" aria-hidden="true">1</span><span><time>10:00 UTC</time>Searched “change bank details” · <span class="zero">0 results</span><span class="match">Matched touch for ticket #23 · four-hour window</span></span></li>
<li><span class="mark" aria-hidden="true">3</span><span><time>10:30 UTC</time>Filed a ticket #23<span class="gap">+30 min since previous event</span></span></li>
</ol>
</section>
</div>
</div>
<ol class="notes">
<li>Both employees typed “change bank details.” The knowledge base had a direct deposit article, but search returned nothing.</li>
<li>The Finance employee tried “direct deposit” six minutes later and opened the article. A page-view report counts that as self-service working.</li>
<li>The Operations employee filed ticket #23 thirty minutes after the empty search. Same need, same words, a different outcome.</li>
</ol>
<figcaption id="{id}-cap">Redrawn from the After the Search dashboard’s comparison view. Synthetic data: 10 journeys from 3 fictional employees.</figcaption>
</figure>
"""

ORG_WIREFRAME = """
<figure class="annotated" aria-labelledby="{id}-cap">
<div class="frame wire">
<div class="wire-top"><strong>Organization review</strong><span class="wire-select">Organization: Example Office (fictional) ▾</span></div>
<div class="wire-grid">
<div class="wire-card"><p><span class="mark" aria-hidden="true">1</span>Related work</p>
<div class="wire-row"><span class="ph"></span><span class="ph short"></span></div><div class="wire-row"><span class="ph"></span><span class="ph short"></span></div><div class="wire-row"><span class="ph"></span><span class="ph short"></span></div></div>
<div class="wire-card"><p><span class="mark" aria-hidden="true">2</span>Overdue tasks</p>
<div class="wire-row"><span class="ph"></span><span class="pill">Overdue</span></div><div class="wire-row"><span class="ph"></span><span class="pill">Overdue</span></div><div class="wire-row"><span class="ph"></span><span class="pill">Overdue</span></div></div>
<div class="wire-card third"><p>Upcoming</p><div class="tabs"><span>30 days</span><span>60</span><span>90</span></div>
<div class="wire-row"><span class="ph"></span></div><div class="wire-row"><span class="ph"></span></div></div>
<div class="wire-card third"><p>Attached files</p><div class="wire-row"><span class="ph"></span></div><div class="wire-row"><span class="ph"></span></div><div class="wire-row"><span class="ph short"></span></div></div>
<div class="wire-card third"><p><span class="mark" aria-hidden="true">3</span>Ask about this organization</p><div class="ask">What changed since the last review?</div>
<div class="wire-row"><span class="ph"></span></div><div class="wire-row"><span class="ph short"></span></div></div>
</div>
</div>
<ol class="notes">
<li>The request was to copy existing SharePoint tracking sites. I organized the view around the organization a user needs to review instead.</li>
<li>Related work, overdue tasks, upcoming items at 30, 60, and 90 days, and attached files sit in one place, so the overview leads straight to the detail.</li>
<li>AIP Logic and Augmentation let users ask questions and get a summary of related information.</li>
</ol>
<figcaption id="{id}-cap">Redrawn illustration of the structure, with fictional content. Not a screenshot or reconstruction of a customer system.</figcaption>
</figure>
"""

INTERRUPT_STUDY = """
<figure class="annotated" aria-labelledby="interrupt-cap">
<div class="frame">
<p class="label">Workshop design study</p>
<p class="frame-title" style="font:500 1.75rem/1.15 var(--serif);color:var(--ink)">When should a dashboard interrupt?</p>
<div class="interrupt">
<div class="req"><span class="tag">Request 024</span><p class="req-title">Equipment pickup</p><p>Owner: <strong style="color:#6e330a">Unassigned</strong></p><p class="notice warn"><span aria-hidden="true">⚠</span>Assign an owner before dispatch.</p></div>
<div class="req"><span class="tag">Request 024</span><p class="req-title">Equipment pickup</p><p>Owner: <strong style="color:#1d5531">Maya Chen</strong></p><p class="notice ok"><span aria-hidden="true">✓</span>Ready for dispatch.</p></div>
</div>
</div>
<ol class="notes">
<li>The notice appears only when the request can’t move: it names what’s missing and what to do.</li>
<li>Once someone owns the request, the warning clears and the status confirms the next step.</li>
</ol>
<figcaption id="interrupt-cap">Built during Palantir Workshop training walkthroughs on conditional notices. Fictional request and name.</figcaption>
</figure>
"""

PLOTLY_BEFORE = """<svg viewBox="0 0 320 180" role="img" aria-label="Before: the shaded area spans the missing observation at sample 2." xmlns="http://www.w3.org/2000/svg"><rect width="320" height="180" rx="8" fill="#fffdf9" stroke="#cdc5b6"/><path d="M40 128V54H290V128Z" fill="#a9d3c7"/><path d="M40 54H102.5 M227.5 54H290" fill="none" stroke="#0b6b5e" stroke-width="3"/><g fill="#0b6b5e"><circle cx="40" cy="54" r="4"/><circle cx="102.5" cy="54" r="4"/><circle cx="227.5" cy="54" r="4"/><circle cx="290" cy="54" r="4"/></g><path d="M40 128H290" stroke="#575c63"/><g font-family="IBM Plex Mono,monospace" fill="#33383e" font-size="13" text-anchor="middle"><text x="40" y="150">0</text><text x="102.5" y="150">1</text><text x="165" y="150">2</text><text x="227.5" y="150">3</text><text x="290" y="150">4</text><text x="165" y="171">Sample</text><text x="22" y="58">2</text><text x="22" y="132">0</text></g></svg>"""
PLOTLY_AFTER = PLOTLY_BEFORE.replace("Before: the shaded area spans the missing observation at sample 2.", "After: the shaded area stops on both sides of the missing observation.").replace('<path d="M40 128V54H290V128Z" fill="#a9d3c7"/>', '<path d="M40 128V54H102.5V128Z M227.5 128V54H290V128Z" fill="#a9d3c7"/>')


# ---------------------------------------------------------------- homepage

hero = f"""
<section class="hero" aria-labelledby="hero-title">
<div>
<p class="label">Data visualization analyst · U.S. Navy veteran</p>
<h1 id="hero-title">I design dashboards that show what the numbers leave out.</h1>
<p class="lead">I build tools that help leaders and analysts decide what to do next. After 20 years in defense operations, I’m bringing UX research into how I design them.</p>
<div class="actions">{internal("after-the-search.html", "Read the After the Search case study", "button")}<a href="{RESUME}">Résumé (PDF)</a></div>
</div>
<dl class="facts">
<div><dt>Now</dt><dd>Data visualization analyst, Leidos. Palantir Foundry Workshop.</dd></div>
<div><dt>Before</dt><dd>Power BI, Power Automate, and SharePoint for defense teams. 20 years in the U.S. Navy.</dd></div>
<div><dt>Learning</dt><dd>Google UX Design certificate coursework</dd></div>
<div><dt>Based in</dt><dd>Baltimore, Maryland</dd></div>
</dl>
</section>
"""

after_the_search = f"""
<hr class="break">
<section class="project" id="after-the-search" aria-labelledby="ats-title">
<div class="project-head">
<p class="label"><b>01</b> · Case study · Knowledge-base audit</p>
<h2 id="ats-title">After the Search</h2>
<p class="subhead">A page-view report called it self-service. The search log disagreed.</p>
{evidence(("Data", "synthetic, 10 journeys"), ("People tested", "not yet"), ("Built with", "PostgreSQL, Figma, HTML/CSS/JS"), ("Role", "independent study"))}
</div>
{TWO_JOURNEYS.format(id="home-tj")}
<div class="body-cols"><div>
<p>I built a PostgreSQL audit and an interactive dashboard that follow each employee from search to article to support ticket. A knowledge-base owner can see where self-service actually breaks, not just which pages were opened.</p>
<div class="actions">{internal("after-the-search.html", "Read the case study", "button")}{ext(DASHBOARD, "Open the dashboard")}{ext(AUDIT_REPO, "SQL on GitHub")}</div>
</div></div>
</section>
"""

operational = f"""
<hr class="break">
<section class="project" id="operational-dashboards" aria-labelledby="ops-title">
<div class="project-head">
<p class="label"><b>02</b> · Professional work · Palantir Foundry Workshop</p>
<h2 id="ops-title">Operational dashboards</h2>
<p class="subhead">The request was to copy SharePoint into Foundry. I asked what would make the work easier.</p>
{evidence(("Users", "leadership and operational staff"), ("Tested", "user acceptance testing"), ("Result", "2 builds passed, 2 in testing"), ("Shown here", "fictional illustration"))}
</div>
{ORG_WIREFRAME.format(id="home-ops")}
<div class="body-cols"><div>
<p>At Leidos I review incoming service tickets, check which datasets and ontology objects already exist, and build the dashboards myself as one of three builders. The requested changes after testing were small, such as button colors and placement.</p>
<div class="actions">{internal("operations.html", "Read the case study", "button")}</div>
<p class="small" style="margin-top:1.5rem">Want to click through something similar? {ext("https://dnstroupe.github.io/operations-overview/", "Operations Overview")} is a public dashboard concept with fictional data. {ext("https://dnstroupe.github.io/operations-overview/case-study.html", "Its design story")}</p>
</div></div>
</section>
"""

stillroom = f"""
<hr class="break">
<section class="project" id="stillroom" aria-labelledby="still-title">
<div class="project-head">
<p class="label"><b>03</b> · Independent product design</p>
<h2 id="still-title">Stillroom</h2>
<p class="subhead">A music player built around a finite edit and a queue that stays yours.</p>
{evidence(("Music", "three Suno-generated tracks"), ("People tested", "not yet"), ("Built with", "HTML/CSS/JS, AI-assisted code"), ("Checks", "13 automated tests"))}
</div>
<figure class="shot"><a href="https://dnstroupe.github.io/stillroom/"><picture><source media="(max-width:700px)" srcset="images/stillroom-mobile.jpg" width="375" height="812"><img src="images/stillroom-desktop.jpg" alt="Stillroom: the Blue Hour record sleeve beside the headline “Less noise. More feeling.”, mood filters, and a persistent player" width="1425" height="1039" loading="lazy"></picture></a>
<figcaption>Search and mood filters, saved sessions, and a queue you can lock against accidental changes.</figcaption></figure>
<div class="body-cols"><div>
<p>I gave a music-player exercise its own premise: a small listening room instead of an endless catalog. Queue reordering uses explicit buttons rather than drag gestures, and local audio never leaves the device.</p>
<div class="actions">{ext("https://dnstroupe.github.io/stillroom/case-study.html", "Read the design story", "button")}{ext("https://dnstroupe.github.io/stillroom/", "Listen")}{ext("https://www.figma.com/design/w4ichthh1SMuQNj2Mk40c5?node-id=5-11", "Figma prototype")}</div>
</div></div>
</section>
"""

open_source = f"""
<hr class="break">
<section class="project" id="open-source" aria-labelledby="oss-title">
<div class="project-head">
<p class="label"><b>04</b> · Data visualization in the open</p>
<h2 id="oss-title">Keeping a missing reading visibly missing</h2>
<p class="subhead">Small contributions to the Python data tools I rely on.</p>
</div>
<p>Four dots show four observations; at sample 2 there was no reading. In Plotly.py 7.2.0, <code>connectgaps=False</code> broke the line, but the shaded area still filled the gap. Splitting the observations into two traces kept the gap visible, and grouping them under one legend entry let readers toggle the whole series.</p>
<div class="figures">
<figure>{PLOTLY_BEFORE}<figcaption>Before · one trace</figcaption></figure>
<figure>{PLOTLY_AFTER}<figcaption>After · separate traces</figcaption></figure>
</div>
<p class="small">Redrawn from the verified Chrome rendering. Both use the same observations and scale. {ext("https://github.com/plotly/plotly.py/issues/5632#issuecomment-7203964303", "Reproduction and workaround on GitHub")}</p>
<ul class="oss">
<li><div><h3>GeoViews</h3><p class="status">Pull request · submitted</p></div><div><p>An example map that draws Web Mercator tile boundaries as you pan and zoom, calculating only the grid lines that cross the visible area.</p>
<div class="map-pair"><figure><img src="images/baltimore-180km.png" alt="Tile boundaries around a Baltimore marker across a 180 km view." width="640" height="480" loading="lazy"><figcaption>180 km across</figcaption></figure><figure><img src="images/baltimore-45km.png" alt="Finer tile boundaries around the same marker across a 45 km view." width="640" height="480" loading="lazy"><figcaption>45 km across</figcaption></figure></div>
<p>{ext("https://github.com/holoviz/geoviews/pull/924", "Pull request #924")}</p></div></li>
<li><div><h3>Dask</h3><p class="status">Review · test results</p></div><div><p>I compared a proposed fix with its starting revision across 12 runs. In four string cases, Dask first reported a different data type from the one it returned; with the change, all four matched the pandas reference.</p><p>{ext("https://github.com/dask/dask/pull/12633#issuecomment-7203888467", "Test conditions and results")}</p></div></li>
<li><div><h3>Dask examples</h3><p class="status">Pull request · submitted</p></div><div><p>A notebook that turns 200,000 points into a Datashader density chart and checks all 153,600 pixel counts against an independent NumPy calculation.</p><p>{ext("https://github.com/dask/dask-examples/pull/251", "Pull request #251")}</p></div></li>
<li><div><h3>JupyterLab</h3><p class="status">Code review</p></div><div><p>Raising the theme’s default font size from 13px to 14px made the parser produce <code>1calc</code>, an invalid CSS value. I shared the input that triggered it and suggested a regression test.</p><p>{ext("https://github.com/jupyterlab/jupyterlab/pull/18978#issuecomment-7224992755", "My review on GitHub")}</p></div></li>
</ul>
<p class="small">Pull request status as of December 2026. Submitted means open for maintainer review, not merged.</p>
</section>
"""

earlier = f"""
<hr class="break">
<section class="project" id="earlier-work" aria-labelledby="earlier-title">
<div class="project-head"><p class="label"><b>05</b> · Earlier professional work</p><h2 id="earlier-title">Reporting and workflow tools</h2></div>
<ul class="ledger">
<li><h3>Executive reporting</h3><div><p>A Power BI readiness dashboard replaced a manually prepared weekly leadership presentation.</p><p class="where">Power BI · Addx Corporation · 2025–2026</p></div>{internal("reporting.html", "Summary")}</li>
<li><h3>Request intake automation</h3><div><p>A Power Automate and SharePoint pipeline replaced manual entry of onboarding requests.</p><p class="where">Power Automate · SharePoint · Addx Corporation · 2025–2026</p></div>{internal("automation.html", "Summary")}</li>
<li><h3>Performance portal</h3><div><p>A portal and registry tracked caseloads and cycle times and exported appraisal inputs to Excel.</p><p class="where">SharePoint · Addx Corporation · 2025–2026</p></div>{internal("portal.html", "Summary")}</li>
<li><h3>SharePoint portals</h3><div><p>Portals, dashboards, and analytics grew monthly views from 30 to more than 1,000.</p><p class="where">SharePoint · Booz Allen Hamilton · 2024–2025</p></div><span></span></li>
</ul>
</section>
"""

principle = f"""
<hr class="break">
<section class="principle" aria-labelledby="principle-label">
<p class="label" id="principle-label">How I work</p>
<p>Before I build, I ask what would actually make the work easier. That is where a useful dashboard starts.</p>
{internal("about.html", "More about my background")}
</section>
"""

home = hero + '<div id="work">' + after_the_search + operational + stillroom + open_source + earlier + "</div>" + principle
# index.html is now written by hand (December 2026 redesign: live search panel, Encode Sans,
# its own inline styles). Edit index.html directly; this script no longer overwrites it.
# The old generated home page is kept in `home` above for reference.


# ---------------------------------------------------------------- After the Search case study

ats = f"""
<div class="case-intro">
<a class="back" href="index.html#after-the-search"><span aria-hidden="true">←&nbsp;</span>Back to work</a>
<p class="label">Case study · Knowledge-base audit · 2026</p>
<h1>After the Search</h1>
<p class="subhead">A page-view report called it self-service. The search log disagreed.</p>
<p class="lead">On January 7, two employees searched for “change bank details.” The knowledge base had the right article, a direct deposit guide, but search returned nothing. One tried “direct deposit” six minutes later and found it. The other filed a ticket 30 minutes later.</p>
<p>I built a PostgreSQL audit and an interactive dashboard that follow each employee from search to article to ticket, so a knowledge-base owner can see where self-service actually breaks.</p>
{evidence(("Study", "independent, by David Stroupe"), ("Data", "synthetic, 10 journeys, 3 employees"), ("Window", "January 6–9, 2026"), ("People tested", "not yet"))}
<div class="actions">{ext(DASHBOARD, "Open the dashboard", "button")}{ext(AUDIT_REPO, "SQL and methodology")}{ext(AUDIT_FIGMA, "Figma design")}</div>
</div>
{TWO_JOURNEYS.format(id="case-tj")}
<div class="case-layout">
<article class="prose">
<h2>Four questions for the knowledge-base owner</h2>
<p>I started from decisions the owner could make, then chose the unit each question needs.</p>
<div class="table-scroll"><table>
<thead><tr><th scope="col">Question</th><th scope="col">Unit</th><th scope="col">Decision it supports</th></tr></thead>
<tbody>
<tr><td>How often does a viewed journey lead to a same-topic ticket within four hours?</td><td>One employee–topic journey</td><td>Find where apparent self-service deserves a closer look.</td></tr>
<tr><td>Which exact phrases return nothing, and does the next search recover?</td><td>One zero-result search</td><td>Add a synonym, change a title, or investigate a real content gap.</td></tr>
<tr><td>Which articles and age groups concentrate post-view tickets?</td><td>One viewed journey, assigned to its last viewed article</td><td>Choose articles for a content review.</td></tr>
<tr><td>When employees leave without opening an article, did search return nothing or did they pass over the results?</td><td>One no-view journey</td><td>Decide whether to investigate retrieval, result labels, or something outside the knowledge base.</td></tr>
</tbody></table></div>

<h2>How a journey is counted</h2>
<p>A page view is the wrong unit: one person’s attempt to solve one problem can include several searches and clicks. So the audit counts journeys.</p>
<ul>
<li>A journey starts with a search, for one employee and one topic. A gap over 30 minutes, or a ticket between searches, starts a new journey.</li>
<li>A ticket is matched to the most recent same-topic search or view by that employee within four hours, including the boundary. A journey can count as escalated only once.</li>
<li>Attribution finishes before filtering, and a journey is included only after four hours of follow-up.</li>
<li>Boundary checks are built in: a ticket filed exactly four hours after a view counts; one filed four hours and five minutes later does not.</li>
</ul>
<p class="callout"><strong>The metric is a proxy, and the dashboard says so.</strong> “Ticket after view” divides journeys with a same-topic ticket within four hours of a view by all viewed journeys. No ticket means no ticket was observed in that window, not that the problem was solved.</p>

<h2>What the audit found</h2>
<ol class="funnel" aria-label="Journey funnel">
<li><span>Searched</span><span class="bar" style="width:100%"></span><b>10</b></li>
<li><span>Had results</span><span class="bar" style="width:90%"></span><b>9</b></li>
<li><span>Opened an article</span><span class="bar" style="width:80%"></span><b>8</b></li>
<li><span>Filed a ticket after viewing</span><span class="bar alert" style="width:20%"></span><b>2</b></li>
</ol>
<p><strong>VPN recovery.</strong> The older VPN article had 2 tickets across 4 viewed journeys. The newer direct deposit article had 0 of 3, and the badge article 0 of 1. With only one old article in the sample, age, topic, and article can’t be separated. It shows a cluster, not a trend.</p>
<p><strong>Payroll vocabulary.</strong> “Change bank details” returned zero results twice. One employee recovered with “direct deposit”; the other filed an HR ticket. The right article already existed. It just didn’t answer to the employees’ words.</p>
<p>Three of the five tickets matched knowledge-base journeys: two after article views and one after an empty search.</p>

<h2>Design decisions in the dashboard</h2>
<ul>
<li><strong>Every number opens its evidence.</strong> Each KPI card opens the event histories behind it, so a percentage from 10 journeys never stands alone.</li>
<li><strong>Escalation sits apart from the funnel.</strong> Searches, results, and article openings form the funnel. Escalation uses a different denominator, journeys that opened an article, so it is shown separately.</li>
<li><strong>The explorer starts from outcomes.</strong> Ribbon widths are counts, and each outcome opens the timelines behind it.</li>
<li><strong>Empty selections explain themselves.</strong> Filtering out payroll keeps its card in place and says why it is empty.</li>
<li><strong>Timelines adapt.</strong> The two January 7 journeys sit side by side on desktop and stack on a phone.</li>
</ul>

<h2>What I’d change first</h2>
<p><strong>Review the VPN recovery steps.</strong> Check the current sign-in flow with IT, reproduce the timeout, and put the first recovery action near the top, with a clear point to contact support.</p>
<p><strong>Fix payroll search vocabulary.</strong> Someone searching “change bank details” should see “Change your direct deposit,” with the familiar phrase in the result preview.</p>

<h2>How I’d measure the fix</h2>
<p>Log the content version and release date, then compare equivalent weeks by topic and department, reporting counts alongside rates. Watch zero-result searches for the payroll phrase, successful rephrasings, and same-topic tickets per VPN view.</p>
<p>A lower ticket count means little if the fix made help harder to find. So the plan includes a task check: ask employees to find the instructions and complete a direct-deposit change in a test environment.</p>

<h2>Limits</h2>
<ul>
<li>The data is synthetic: 25 rows across four tables, with no employer data.</li>
<li>Ten journeys can show a pattern worth checking, not a rate to report.</li>
<li>No employees have been observed yet. The task check above is the next step, not a finding.</li>
</ul>
</article>
<aside aria-label="Project details"><dl class="facts">
<div><dt>Project</dt><dd>Independent study by David Stroupe</dd></div>
<div><dt>Built with</dt><dd>PostgreSQL, Figma, HTML, CSS, JavaScript</dd></div>
<div><dt>Verification</dt><dd>CI reruns the SQL and checks the published data against the export. Browser tests cover KPIs, drilldowns, filters, and keyboard focus.</dd></div>
<div><dt>Explore</dt><dd>{ext(DASHBOARD, "Dashboard")}<br>{ext(AUDIT_PROTO, "Payroll comparison prototype")}<br>{ext(AUDIT_REPO, "Repository and README")}</dd></div>
</dl></aside>
</div>
"""
page("after-the-search.html", "After the Search · Case study · David Stroupe",
     "A PostgreSQL audit and dashboard that follow employees from search to article to ticket, to show where knowledge-base self-service breaks.",
     ats)


# ---------------------------------------------------------------- professional case pages

def case_page(slug, title, headline, tools, context, contribution, sections, figure="", extra_facts=()):
    facts = [("Context", context), ("Contribution", contribution), ("Tools", tools), *extra_facts]
    fact_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    body = (f'<div class="case-intro"><a class="back" href="index.html#work"><span aria-hidden="true">←&nbsp;</span>Back to work</a>'
            f'<p class="label">Professional work · {tools}</p><h1>{headline}</h1><p class="subhead">{title}</p></div>'
            + figure +
            f'<div class="case-layout"><article class="prose">'
            + "".join(f"<h2>{h}</h2>" + "".join(t if t.lstrip().startswith("<") else f"<p>{t}</p>" for t in paras) for h, paras in sections)
            + '<p class="note">This summary uses general descriptions and fictional illustrations. It contains no customer screenshots, operational data, or program-specific details.</p>'
            + f'</article><aside aria-label="Project details"><dl class="facts">{fact_html}</dl></aside></div>')
    page(f"{slug}.html", f"{title} · David Stroupe", headline, body)


case_page("operations", "Operational dashboards", "From a service ticket to a useful application.",
          "Palantir Foundry Workshop · AIP", "Leidos · August 2026 to present",
          "Data assessment, dashboard configuration, AIP integration, and revisions after user acceptance testing",
          [("The problem", ["The original request was to recreate several SharePoint tracking sites in Foundry. That would have moved the same experience to a different platform. I wanted to understand what the new application could do to make the work easier."]),
           ("My approach", ["I started by reviewing the service tickets and checking the datasets and ontology objects already available. Most of the information was there. Where it was missing, it needed to be ingested before I could finish the build.",
                            "I then looked for related data that could give users a fuller picture. I configured the dashboards myself, working as one of three builders who collaborate but own their individual builds."]),
           ("Design decisions", ["I organized the experience around the organization a user needed to review. From that view, they could find related work, overdue tasks, upcoming items across 30, 60, and 90 days, and attached files.",
                                 "I also configured AIP Logic and Augmentation so users could ask questions and get a summary of related information. The aim was to make it easier to move from an overview to the details behind it."]),
           ("A related pattern: when to interrupt", ["During Palantir’s Workshop training walkthroughs I explored conditional notices. A dashboard should interrupt only when the work can’t move, and it should say what is missing.",
                                                     INTERRUPT_STUDY]),
           ("Making it easier to use", ["I worked through keyboard navigation, focus order, and contrast, and added hover feedback and tooltips to explain controls. I have not completed a formal accessibility review or screen reader testing, so I do not describe these dashboards as fully Section 508 compliant."]),
           ("The result", ["Two builds have passed user acceptance testing. Two more are in testing, and a readiness dashboard is in development. Requested changes were small, such as button colors and placement.",
                           "I am now developing custom widget prototypes for the two completed dashboards, bringing in additional datasets and objects. They are still in progress."])],
          figure=ORG_WIREFRAME.format(id="ops-page"),
          extra_facts=(("Public companion", ext("https://dnstroupe.github.io/operations-overview/", "Operations Overview") + "<br>A dashboard concept with fictional data"),))

case_page("reporting", "Executive reporting", "Bring scattered reporting into a shared view.",
          "Power BI", "Addx Corporation · October 2025 to August 2026", "Power BI dashboard development and reporting requirements",
          [("The problem", ["A recurring leadership reporting process depended on manual preparation of a weekly presentation. Information needed to be consolidated into a view that senior leaders could use."]),
           ("My approach", ["I built a Power BI readiness dashboard that brought reporting information together. I worked with leadership and users to translate operational needs into reporting requirements and dashboard designs."]),
           ("Design decisions", ["The key change was the reporting format: a consolidated dashboard in place of a manually assembled presentation. I also used an interactive HTML mockup to communicate the proposed architecture during leadership briefings."]),
           ("The result", ["The dashboard replaced the manual weekly presentation preparation process. Leadership had a shared view instead of another presentation to assemble."])])

case_page("automation", "Request intake automation", "Give incoming requests a consistent path.",
          "Power Automate · SharePoint", "Addx Corporation · October 2025 to August 2026", "Power Automate pipeline development and SharePoint integration",
          [("The problem", ["Onboarding requests required manual entry before the team could work with the information."]),
           ("My approach", ["I built and deployed an automated ingestion pipeline using Power Automate and SharePoint to move incoming request information into the reporting process."]),
           ("Design decisions", ["I used an event-driven intake workflow so the process could begin when a request arrived. SharePoint held the information workflow, with Power Automate handling the automated intake."]),
           ("The result", ["The pipeline eliminated manual entry for the onboarding requests covered by that workflow."])])

case_page("portal", "Performance and knowledge management", "Make work easier to track and explain.",
          "SharePoint", "Addx Corporation · October 2025 to August 2026", "Portal design, registry structure, and reporting export",
          [("The problem", ["Team members needed a practical way to track caseload complexity and cycle times and prepare information for performance reviews."]),
           ("My approach", ["I designed a performance portal and an interactive database registry to organize the work and support reporting."]),
           ("Design decisions", ["I brought tracking and reporting into a shared portal and included an Excel export for appraisal inputs. The structure connected day-to-day records with the information needed for review."]),
           ("The result", ["The portal supported caseload and cycle-time tracking and simplified preparation of appraisal inputs through an Excel export."])])


# ---------------------------------------------------------------- about

EXPERIENCE = [
    ("Leidos", "Data Visualization Analyst", "Aug 2026 – present"),
    ("Addx Corporation", "Knowledge Management Analyst", "Oct 2025 – Aug 2026"),
    ("FedWriters", "Administrative Operations Specialist", "Sep – Oct 2025"),
    ("Booz Allen Hamilton", "Solution Architect / Lead Technologist", "Jan 2024 – Sep 2025"),
    ("WWC Federal / WWC Global", "Contract Lead / Manpower Analyst", "Nov 2019 – Jan 2024"),
    ("United States Navy", "Administrative Services Manager / Command Career Counselor", "Jan 2000 – Jan 2020"),
]
TRAINING = [
    ("Deep Dive: Building Your First Application", "Palantir · certificate", "Nov 20, 2026", "https://verify.skilljar.com/c/xtmkrnbkkpsg"),
    ("Deep Dive: Creating Your First Ontology", "Palantir · certificate", "Nov 20, 2026", "https://verify.skilljar.com/c/ytf2zccqqxf3"),
    ("Speedrun: Your First End-to-End Workflow", "Palantir · certificate", "Sep 9, 2026", "https://verify.skilljar.com/c/zuc9rydqugae"),
    ("Foundry & AIP Builder Foundations Quiz", "Palantir · certificate", "Aug 7, 2026", "https://verify.skilljar.com/c/ituorsudphw9"),
    ("Introduction to Foundry & AIP for Enterprise Organizations", "Palantir · certificate", "Aug 7, 2026", "https://verify.skilljar.com/c/34dv45qu3bj6"),
    ("Foundry & AIP Aware; Introduction to Palantir Foundry; Workshop", "Palantir · courses, no certificate issued", "Aug–Sep 2026", "https://learn.palantir.com/workshop-course"),
    ("17 module badges, including web accessibility, UX foundations and design thinking, Power BI, and Power Automate", "Microsoft Learn", "Apr–Nov 2026", "https://learn.microsoft.com/en-us/users/dstroupe-1306/achievements"),
]
exp_rows = "".join(f"<tr><td>{o}</td><td>{r}</td><td class=\"nowrap\">{d}</td></tr>" for o, r, d in EXPERIENCE)
train_rows = "".join(f"<tr><td>{escape(n)}</td><td>{i}</td><td class=\"nowrap\">{d}</td><td class=\"nowrap\">{ext(u, 'Verify' if 'skilljar' in u else 'View')}</td></tr>" for n, i, d, u in TRAINING)
about = f"""
<div class="case-intro">
<p class="label">About David Stroupe</p>
<h1>Operational experience. A focus on the person using the tool.</h1>
<p class="lead">I bring more than 20 years of Department of Defense experience to data visualization, reporting, and operational applications.</p>
<div class="actions"><a class="button" href="{RESUME}">Download my résumé (PDF)</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
<div class="about-grid"><div class="prose">
<h2>Where it started</h2>
<p>My career began in the U.S. Navy, across personnel programs, administration, and career counseling. I advised more than 2,600 Sailors, translating personnel policy into practical guidance, and built automated training tracking that improved on-time completion by 28%. That work taught me to turn complicated requirements into information people can act on.</p>
<h2>What I do now</h2>
<p>At Leidos I build operational dashboards and analytical tools in Palantir Foundry Workshop. I review incoming requests, assess the available data, and build applications that help users find information and track work. Before that I built Power BI reporting, Power Automate pipelines, and SharePoint portals for defense teams.</p>
<h2>Developing my design practice</h2>
<p>Moving a process onto a new screen is only worth doing if it makes the work easier. I’m taking the Google UX Design certificate coursework and practicing in Figma. {internal("after-the-search.html", "After the Search")} is my most complete study so far. My next step is testing designs with the people who use them, starting with the task check planned in that study.</p>
<h2>Experience</h2>
<div class="table-scroll"><table><thead><tr><th scope="col">Organization</th><th scope="col">Role</th><th scope="col">Dates</th></tr></thead><tbody>{exp_rows}</tbody></table></div>
<h2>Education</h2>
<p>Bachelor of Arts in General Studies, American Military University, in progress. Associate of Arts in General Studies, American Military University, 2015.</p>
<h2 id="learning">Training</h2>
<p>Completed training and courses, not professional certifications.</p>
<div class="table-scroll"><table><thead><tr><th scope="col">Course</th><th scope="col">Issuer</th><th scope="col">Completed</th><th scope="col"><span class="visually-hidden">Link</span></th></tr></thead><tbody>{train_rows}</tbody></table></div>
<p class="note">This portfolio uses general descriptions and original, fictional illustrations. It contains no customer screenshots, operational datasets, or program-specific details.</p>
</div>
<aside aria-label="At a glance"><dl class="facts">
<div><dt>Now</dt><dd>Data Visualization Analyst, Leidos</dd></div>
<div><dt>Service</dt><dd>U.S. Navy, 2000–2020</dd></div>
<div><dt>Tools</dt><dd>Palantir Foundry Workshop, Power BI, Power Automate, SharePoint, SQL, Figma</dd></div>
<div><dt>Based in</dt><dd>Baltimore, Maryland</dd></div>
</dl></aside></div>
"""
page("about.html", "About · David Stroupe",
     "David Stroupe is a U.S. Navy veteran and data visualization analyst with more than 20 years of DoD experience.", about, current="About")


# ---------------------------------------------------------------- accessibility

access = f"""
<div class="case-intro"><p class="label">Accessibility</p><h1>Designed to be usable.</h1></div>
<div class="prose">
<p>This site uses semantic page structure, visible keyboard focus, a skip link, descriptive links, responsive layouts, and reduced-motion preferences. Information is presented in text rather than relying only on visuals or color, and the annotated figures repeat every note as a numbered list.</p>
<p>I have checked the basics, but there is more to test. The target is WCAG 2.2 AA. This site has not had a full conformance assessment or a formal Section 508 review. {ext("https://github.com/dnstroupe/data-design-portfolio/blob/main/ACCESSIBILITY.md", "The accessibility notes")} record the checks and remaining work.</p>
<p>If something gets in your way, email <a href="mailto:{EMAIL}">{EMAIL}</a> with the page and what happened.</p>
</div>
"""
page("accessibility.html", "Accessibility · David Stroupe", "Accessibility information for David Stroupe’s portfolio.", access)


# ---------------------------------------------------------------- 404 (served from any path, so links are absolute)

nf = """
<div class="case-intro"><p class="label">Page not found</p><h1>This page is missing.</h1>
<p class="lead">The link may be old, or the page may have moved.</p>
<div class="actions"><a class="button" href="/data-design-portfolio/">Go to the portfolio</a><a href="/data-design-portfolio/after-the-search.html">Read the After the Search case study</a></div></div>
"""
page("404.html", "Page not found · David Stroupe", "This page could not be found.", nf, root="/data-design-portfolio/")

(ROOT / "style.css").write_text(CSS.strip() + "\n")
print("Built", len(list(ROOT.glob("*.html"))), "pages")
