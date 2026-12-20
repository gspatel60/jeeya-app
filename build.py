#!/usr/bin/env python3
"""Builds the whole public website from content.json:
   /index.html (English), /gu/index.html (Gujarati), sitemap.xml, robots.txt.
Runs automatically on GitHub (Actions) whenever content.json changes. Manual run: python3 build.py"""
import json, re, html, os, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
e = lambda x: html.escape(str(x if x is not None else ''), quote=True)
C = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))

HEAD_FONTS = {'Fraunces': 'Fraunces:opsz,wght@9..144,600;9..144,700', 'Playfair Display': 'Playfair+Display:wght@600;700', 'Lora': 'Lora:wght@600;700',
              'Poppins': 'Poppins:wght@600;700', 'Merriweather': 'Merriweather:wght@700', 'Inter': 'Inter:wght@600;700'}
BODY_FONTS = {'Inter': 'Inter:wght@400;500;600', 'Poppins': 'Poppins:wght@400;500;600', 'Nunito': 'Nunito:wght@400;600;700', 'Roboto': 'Roboto:wght@400;500;700', 'Lora': 'Lora:wght@400;600'}
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')
def col(v, d): return v if isinstance(v, str) and HEX.match(v) else d
def mix(h, t, k):  # blend colour h towards t by k
    a = [int(h[i:i+2], 16) for i in (1, 3, 5)]; b = [int(t[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(a[i]*(1-k)+b[i]*k) for i in range(3))

S, TH, BR, CT, SEO, IM, UI = C['site'], C['theme'], C['brand'], C['contact'], C['seo'], C['images'], C['ui']
BASE = S['baseUrl'] if re.match(r'^https://[^\s"<>]+/$', S.get('baseUrl', '')) else 'https://gspatel60.github.io/jeeya-app/'
ERP = S['erpUrl'] if str(S.get('erpUrl', '')).startswith('https://script.google.com/macros/') else ''
primary = col(TH.get('primary'), '#2e7d32'); dark = col(TH.get('dark'), '#1f4d24'); bg = col(TH.get('bg'), '#faf7f0')
HF = TH.get('headingFont') if TH.get('headingFont') in HEAD_FONTS else 'Fraunces'
BF = TH.get('bodyFont') if TH.get('bodyFont') in BODY_FONTS else 'Inter'
rad = max(0, min(32, int(TH.get('radius', 18) or 0)))
btn_r = {'pill': '999px', 'round': '12px', 'square': '4px'}.get(TH.get('buttons'), '999px')
phone = re.sub(r'[^\d+]', '', CT.get('phone', '')) if re.match(r'^\+?[\d\s-]{8,16}$', CT.get('phone', '')) else ''
wa = phone.lstrip('+')
pretty = CT.get('phone', '')
LANGS = ('en', 'gu')

def t(obj, lang):
    if isinstance(obj, dict): return (obj.get(lang) or obj.get('en') or '').strip()
    return str(obj or '')
def img(key, lang):
    p = IM.get(key or '', '')
    if not re.match(r'^[A-Za-z0-9_./-]+$', p or ''): return ''
    return ('../' if lang == 'gu' else '') + p
def sections(): return [s for s in C['sections'] if s.get('show', True)]

def css():
    base = open(os.path.join(ROOT, 'src', 'site.css'), encoding='utf-8').read()
    over = f''':root{{--g:{primary};--gd:{mix(primary,'#000000',.25)};--gl:{mix(primary,'#ffffff',.88)};--bg:{bg};--dk:{dark};--r:{rad}px;--br:{btn_r}}}
h1,h2,h3{{font-family:"{HF}","Noto Sans Gujarati",Georgia,serif}}
body{{font-family:"{BF}","Noto Sans Gujarati",system-ui,sans-serif}}
html[lang=gu] h1,html[lang=gu] h2,html[lang=gu] h3,html[lang=gu] body{{font-family:"Noto Sans Gujarati","{BF}",sans-serif}}
.btn,.tabs button,.lang,.admin{{border-radius:var(--br)}}
.lang a:first-child{{border-radius:var(--br) 0 0 var(--br)}}.lang a:last-child{{border-radius:0 var(--br) var(--br) 0}}
.hero img,.about img,.card,.gal img,.sideimg{{border-radius:var(--r)}}
.dark{{background:var(--dk)}}.mono{{white-space:nowrap}}.pr{{font-weight:600;color:var(--gd)}}
.ghost{{background:var(--gl);color:var(--gd)}}.solid{{background:var(--g);color:#fff}}.wabtn{{background:#25d366;color:#07351b}}
.lang{{overflow:hidden}}'''
    return base + over

def fonts_url():
    fam = [HEAD_FONTS[HF], BODY_FONTS[BF], 'Noto+Sans+Gujarati:wght@400;600;700']
    seen, out = set(), []
    for f in fam:
        if f not in seen: seen.add(f); out.append('family=' + f)
    return 'https://fonts.googleapis.com/css2?' + '&'.join(out) + '&display=swap'

def url(lang): return BASE if lang == 'en' else BASE + 'gu/'

def render_section(s, lang):
    ty, sid = s.get('type'), s.get('id', '')
    if not re.match(r'^[a-z][a-z0-9_]{0,23}$', sid or ''): return ''
    title = t(s.get('title'), lang)
    h2 = f'<h2>{e(title)}</h2>' if title else ''
    bgc = ' white' if s.get('bg') == 'white' else ''
    if ty == 'hero':
        p2 = '#products' if any(x.get('type') == 'products' for x in sections()) else '#contact'
        im = img(s.get('image'), lang)
        i = f'<img src="{e(im)}" alt="{e(t(s.get("imageAlt"), lang))}" width="1200" height="900" fetchpriority="high">' if im else ''
        return f'''<div class="wrap hero" id="{sid}"><div><span class="eyebrow">{e(t(s.get('eyebrow'), lang))}</span><h1>{e(title)}</h1><p>{e(t(s.get('text'), lang))}</p>
<div class="cta"><a class="btn solid" href="https://wa.me/{wa}">{e(t(s.get('btn1'), lang))}</a><a class="btn ghost" href="{p2}">{e(t(s.get('btn2'), lang))}</a></div></div>{i}</div>'''
    if ty == 'text':
        paras = ''.join(f'<p>{e(t(p, lang))}</p>' for p in s.get('paras', []) if t(p, lang))
        im = img(s.get('image'), lang)
        i = f'<img class="sideimg" src="{e(im)}" alt="{e(t(s.get("imageAlt"), lang))}" width="900" height="700" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover">' if im else ''
        cls = 'dark' if s.get('bg') == 'dark' else bgc.strip()
        inner = f'<div class="wrap about">{i}<div>{h2}{paras}</div></div>' if im else f'<div class="wrap">{h2}{paras}</div>'
        return f'<section id="{sid}" class="{cls}">{inner}</section>'
    if ty == 'products':
        items = s.get('items', [])
        kinds = {x.get('kind') for x in items}
        tabs = ''
        if len(kinds) > 1:
            tabs = (f'<div class="tabs" role="group"><button type="button" data-f="all" aria-pressed="true">{e(t(UI["all"], lang))}</button>'
                    f'<button type="button" data-f="crop" aria-pressed="false">{e(t(UI["crops"], lang))}</button>'
                    f'<button type="button" data-f="made" aria-pressed="false">{e(t(UI["made"], lang))}</button></div>')
        cards = ''
        for x in items:
            k = 'made' if x.get('kind') == 'made' else 'crop'
            im = img(x.get('image'), lang); nm = t(x.get('name'), lang)
            i = f'<img src="{e(im)}" alt="{e(nm)}" width="600" height="450" loading="lazy">' if im else ''
            tag = t(UI['madeTag' if k == 'made' else 'cropTag'], lang)
            pr = f'<p class="pr">{e(x.get("price"))}</p>' if x.get('price') else ''
            cards += (f'<article class="card" data-k="{k}"><span class="tag {"t2" if k=="made" else "t1"}">{e(tag)}</span>{i}<div class="b"><h3>{e(nm)}</h3>'
                      f'<p>{e(t(x.get("note"), lang))}</p>{pr}<a href="https://wa.me/{wa}">{e(t(UI["ask"], lang))}</a></div></article>')
        return f'<section id="{sid}" class="{bgc.strip()}"><div class="wrap">{h2}<p class="sub">{e(t(s.get("intro"), lang))}</p>{tabs}<div class="grid" id="grid">{cards}</div></div></section>'
    if ty == 'cards':
        cells = ''.join(f'<div><h3>{e(t(x.get("title"), lang))}</h3><p>{e(t(x.get("text"), lang))}</p></div>' for x in s.get('items', []))
        cls = 'dark' if s.get('dark') else bgc.strip()
        return f'<section id="{sid}" class="{cls}"><div class="wrap">{h2}<div class="four">{cells}</div></div></section>'
    if ty == 'gallery':
        ims = ''
        for x in s.get('items', []):
            im = img(x.get('image'), lang)
            if im: ims += f'<img src="{e(im)}" alt="{e(t(x.get("alt"), lang))}" width="600" height="450" loading="lazy">'
        return f'<section id="{sid}"><div class="wrap">{h2}<div class="gal">{ims}</div></div></section>'
    if ty == 'faq':
        d = ''.join(f'<details><summary>{e(t(x.get("q"), lang))}</summary><p>{e(t(x.get("a"), lang))}</p></details>' for x in s.get('items', []))
        return f'<section id="{sid}"><div class="wrap faq">{h2}{d}</div></section>'
    if ty == 'contact':
        im = img(s.get('image'), lang)
        i = f'<img src="{e(im)}" alt="" width="600" height="450" loading="lazy" style="border-radius:var(--r);width:100%;aspect-ratio:4/3;object-fit:cover;height:auto">' if im else ''
        mp = CT.get('mapsUrl', '')
        mapsurl = mp if re.match(r'^https://(maps\.app\.goo\.gl|www\.google\.com/maps|maps\.google\.com|goo\.gl/maps)/', mp or '') else 'https://www.google.com/maps/search/?api=1&query=' + re.sub(r'\s+', '+', t(BR['name'], 'en') + ' ' + CT.get('region', ''))
        lines = ''
        if t(CT.get('address'), lang): lines += f'<p>{e(t(CT.get("address"), lang))}</p>'
        if t(CT.get('hours'), lang): lines += f'<p>{e(t(CT.get("hours"), lang))}</p>'
        if CT.get('email') and re.match(r'^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$', CT['email']): lines += f'<p><a href="mailto:{e(CT["email"])}">{e(CT["email"])}</a></p>'
        return f'''<section id="{sid}" class="{bgc.strip()}"><div class="wrap contact"><div>{h2}<p>{e(t(s.get('text'), lang))}</p>
<p class="big">{e(t(UI['phoneLabel'], lang))}: <a href="tel:{e(phone)}" class="mono">{e(pretty)}</a></p>{lines}
<div class="cta"><a class="btn wabtn" href="https://wa.me/{wa}">{e(t(UI['wa'], lang))}</a><a class="btn ghost" href="tel:{e(phone)}">{e(t(UI['call'], lang))}</a><a class="btn ghost" href="{e(mapsurl)}" target="_blank" rel="noopener noreferrer">{e(t(UI['maps'], lang))}</a></div></div>{i}</div></section>'''
    return ''

def head(lang):
    name = t(BR['name'], lang); title = t(SEO['title'], lang); desc = t(SEO['description'], lang); kw = t(SEO['keywords'], lang)
    u = url(lang); og = img(SEO.get('ogImage'), 'en'); ogu = BASE + og if og else ''
    other = 'gu_IN' if lang == 'en' else 'en_IN'
    faq = next((x for x in sections() if x.get('type') == 'faq'), None)
    ld = [{"@context": "https://schema.org", "@type": "LocalBusiness", "@id": BASE + "#business", "name": t(BR['name'], 'en'), "alternateName": t(BR['name'], 'gu'),
           "url": BASE, "telephone": phone, "image": ogu or None, "logo": BASE + (IM.get('logo') or 'icon-512.png'), "description": t(SEO['description'], 'en'),
           "address": {"@type": "PostalAddress", "streetAddress": t(CT.get('address'), 'en') or None, "addressRegion": CT.get('region', 'Gujarat'), "addressCountry": "IN"},
           "areaServed": CT.get('region', 'Gujarat') + ", India", "availableLanguage": ["English", "Gujarati"],
           "contactPoint": {"@type": "ContactPoint", "telephone": phone, "contactType": "customer service", "availableLanguage": ["English", "Gujarati"]}},
          {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": t(BR['name'], 'en'), "inLanguage": ["en", "gu"], "publisher": {"@id": BASE + "#business"}}]
    def clean(o):
        if isinstance(o, dict): return {k: clean(v) for k, v in o.items() if v not in (None, '')}
        return o
    ld = [clean(x) for x in ld]
    if faq and faq.get('items'):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "url": u,
                   "mainEntity": [{"@type": "Question", "name": t(x.get('q'), lang), "acceptedAnswer": {"@type": "Answer", "text": t(x.get('a'), lang)}} for x in faq['items']]})
    gv = f'<meta name="google-site-verification" content="{e(S["googleVerify"])}">' if S.get('googleVerify') else ''
    bv = f'<meta name="msvalidate.01" content="{e(S["bingVerify"])}">' if S.get('bingVerify') else ''
    ldjson = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="keywords" content="{e(kw)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{u}"><link rel="alternate" hreflang="en" href="{BASE}"><link rel="alternate" hreflang="gu" href="{BASE}gu/"><link rel="alternate" hreflang="x-default" href="{BASE}">
<meta name="theme-color" content="{primary}"><meta name="color-scheme" content="light"><meta name="application-name" content="{e(name)}"><meta name="apple-mobile-web-app-title" content="{e(name)}">
<meta name="author" content="{e(name)}"><meta name="publisher" content="{e(name)}"><meta name="format-detection" content="telephone=yes,address=no,email=no">
<meta name="geo.region" content="IN-GJ"><meta name="geo.placename" content="{e(CT.get('region', 'Gujarat'))}"><meta name="language" content="{lang}"><meta http-equiv="content-language" content="{lang}">{gv}{bv}
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; connect-src 'self'; form-action 'none'; base-uri 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(name)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}">
<meta property="og:image" content="{e(ogu)}"><meta property="og:locale" content="{'en_IN' if lang=='en' else 'gu_IN'}"><meta property="og:locale:alternate" content="{other}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(ogu)}">
<link rel="icon" type="image/svg+xml" href="{'../' if lang=='gu' else ''}favicon.svg"><link rel="apple-touch-icon" href="{'../' if lang=='gu' else ''}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="{fonts_url()}" rel="stylesheet">
<script type="application/ld+json">{ldjson}</script>
<style>{css()}</style>'''

JS = '''<script>(function(){var tabs=[].slice.call(document.querySelectorAll('.tabs button')),cards=[].slice.call(document.querySelectorAll('#grid .card'));
tabs.forEach(function(b){b.onclick=function(){var f=b.getAttribute('data-f');tabs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});cards.forEach(function(c){c.classList.toggle('hide',f!=='all'&&c.getAttribute('data-k')!==f);});};});})();</script>'''

def page(lang):
    name = t(BR['name'], lang); logo = img(BR.get('logo'), lang)
    secs = sections()
    nav = ''.join(f'<a href="#{x["id"]}">{e(t(x.get("nav"), lang))}</a>' for x in secs if t(x.get('nav'), lang) and re.match(r'^[a-z][a-z0-9_]{0,23}$', x.get('id', '')))
    body = ''
    for x in secs:
        r = render_section(x, lang)
        if x.get('type') == 'hero': body += r
        else: body += r
    en_cur = 'aria-current="page"' if lang == 'en' else ''; gu_cur = 'aria-current="page"' if lang == 'gu' else ''
    adm = f'<a class="admin" href="{e(ERP)}">{e(t(UI["admin"], lang))}</a>' if ERP else ''
    fadm = f'<a href="{e(ERP)}">{e(t(UI["admin"], lang))}</a>' if ERP else ''
    li = f'<img src="{e(logo)}" alt="" width="38" height="38">' if logo else ''
    waic = '<svg width="32" height="32" viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M12 2a10 10 0 0 0-8.600 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm0 18.200a8.200 8.200 0 0 1-4.200-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8s-.4-.1-.6.100-.6.800-.8 1-.3.200-.6.100a6.700 6.700 0 0 1-3.300-2.900c-.2-.4.200-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.300 3 3 0 0 0-.9 2.200 5.200 5.200 0 0 0 1.100 2.800 11.900 11.900 0 0 0 4.600 4c1.700.7 2.400.8 3.200.7a2.800 2.800 0 0 0 1.800-1.300 2.300 2.300 0 0 0 .2-1.300c-.1-.1-.3-.2-.5-.3z"/></svg>'
    return f'''<!doctype html>
<html lang="{lang}"><head>{head(lang)}</head><body>
<header><div class="wrap bar"><a class="brand" href="#top">{li}<span>{e(name)}</span></a><nav aria-label="Main">{nav}</nav>
<div class="tools"><div class="lang" role="navigation" aria-label="Language"><a href="{'./' if lang=='en' else '../'}" hreflang="en" lang="en" {en_cur}>EN</a><a href="{'gu/' if lang=='en' else './'}" hreflang="gu" lang="gu" {gu_cur}>ગુજરાતી</a></div>{adm}</div></div></header>
<main id="top">{body}</main>
<footer><div class="wrap fl"><span>© {datetime.date.today().year} {e(name)}. {e(t(UI['rights'], lang))}</span>{fadm}</div></footer>
<a class="wa" href="https://wa.me/{wa}" aria-label="{e(t(UI['waLabel'], lang))}">{waic}</a>
{JS}</body></html>
'''
os.makedirs(os.path.join(ROOT, 'gu'), exist_ok=True)
for lang, path in (('en', 'index.html'), ('gu', 'gu/index.html')):
    open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(page(lang))
alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>' for l, h in (('en', BASE), ('gu', BASE + 'gu/'), ('x-default', BASE)))
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n<url><loc>{BASE}</loc>{alt}</url>\n<url><loc>{BASE}gu/</loc>{alt}</url>\n</urlset>\n')
path = '/' + BASE.split('/', 3)[3] if BASE.count('/') > 3 else '/'
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: {path}app/\nSitemap: {BASE}sitemap.xml\n')
print('built', datetime.date.today())
