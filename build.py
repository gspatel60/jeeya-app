#!/usr/bin/env python3
"""Builds the English page (/index.html) and the Gujarati page (/gu/index.html), sitemap and robots.
Run:  python3 build.py        To use a custom domain later, change BASE below and run it again."""
import re, json, html, os
BASE = 'https://gspatel60.github.io/jeeya-app/'   # must end with /
# Paste your Google Search Console / Bing verification codes here (only the code, not the whole tag), then run build.py
GOOGLE_VERIFY, BING_VERIFY = '', ''
PHONE_INTL, PHONE_TEXT = '+917226936026', '+91 72269 36026'
SITE = {
 'en': dict(lang='en', title='Jeeya Organics | Natural & Organic Farm in Gujarat',
   desc='Family-run natural and organic farm in Gujarat. Chemical-free vegetables, grains and pulses, cold-pressed oils and jaggery. Order on WhatsApp.',
   og_locale='en_IN', og_alt='gu_IN', name='Jeeya Organics', og_title='Jeeya Organics | Natural & Organic Farm in Gujarat'),
 'gu': dict(lang='gu', title='જીયા ઓર્ગેનિક્સ | ગુજરાતમાં કુદરતી અને ઓર્ગેનિક ખેતર',
   desc='ગુજરાતનું પરિવાર દ્વારા ચાલતું કુદરતી અને ઓર્ગેનિક ખેતર. રસાયણ વગરના શાકભાજી, અનાજ-કઠોળ, કોલ્ડ-પ્રેસ તેલ અને ગોળ. વોટ્સએપ પર ઓર્ડર કરો.',
   og_locale='gu_IN', og_alt='en_IN', name='જીયા ઓર્ગેનિક્સ', og_title='જીયા ઓર્ગેનિક્સ | કુદરતી અને ઓર્ગેનિક ખેતર')}
KW = {'en': 'organic farm Gujarat, natural farming, chemical-free vegetables, organic grains and pulses, cold-pressed oil, jaggery, farm fresh produce, buy organic Gujarat, Jeeya Organics',
      'gu': 'ગુજરાત ઓર્ગેનિક ખેતર, કુદરતી ખેતી, રસાયણ વગરના શાકભાજી, ઓર્ગેનિક અનાજ કઠોળ, કોલ્ડ પ્રેસ તેલ, ગોળ, ખેતરનો તાજો પાક, જીયા ઓર્ગેનિક્સ'}
FAQ = [
 (('Do you use chemical fertilizer or pesticide?','No. We use compost, natural bio-fertilizers and bio-based sprays to grow our crops.'),
  ('શું તમે રાસાયણિક ખાતર કે જંતુનાશક વાપરો છો?','ના. અમે પાક ઉગાડવા કંપોસ્ટ, કુદરતી જૈવિક ખાતર અને જૈવિક છંટકાવનો ઉપયોગ કરીએ છીએ.')),
 (('How can I order?','Message us on WhatsApp at %s with what you need. We will confirm what is available and the price.' % PHONE_TEXT),
  ('ઓર્ડર કેવી રીતે કરવો?','તમને જે જોઈએ તે લખીને %s પર વોટ્સએપ કરો. શું ઉપલબ્ધ છે અને ભાવ શું છે તે અમે જણાવીશું.' % PHONE_TEXT)),
 (('What products do you offer?','Fresh seasonal vegetables, grains and pulses, and products made from our crops such as cold-pressed oils, jaggery and flour. The list changes with the season.'),
  ('તમે કયા ઉત્પાદનો આપો છો?','તાજા મોસમી શાકભાજી, અનાજ અને કઠોળ, તથા અમારા પાકમાંથી બનેલી વસ્તુઓ જેમ કે કોલ્ડ-પ્રેસ તેલ, ગોળ અને લોટ. યાદી ઋતુ પ્રમાણે બદલાય છે.')),
 (('Can I visit the farm?','Yes. Visits are welcome by appointment. Message us on WhatsApp to fix a time.'),
  ('શું હું ખેતરની મુલાકાત લઈ શકું?','હા. અગાઉથી નક્કી કરીને મુલાકાત આવકાર્ય છે. સમય નક્કી કરવા વોટ્સએપ પર સંદેશ કરો.')),
 (('Do you deliver?','Ask us on WhatsApp whether we can deliver to your area.'),
  ('શું તમે ડિલિવરી કરો છો?','તમારા વિસ્તારમાં ડિલિવરી થઈ શકે કે નહીં તે વોટ્સએપ પર પૂછો.')),
]
e = html.escape
def url(lang): return BASE if lang == 'en' else BASE + 'gu/'
def head(lang):
    d = SITE[lang]; u = url(lang); i = 0 if lang == 'en' else 1
    ld = [{
      "@context": "https://schema.org", "@type": "LocalBusiness", "@id": BASE + "#business",
      "name": "Jeeya Organics", "alternateName": "જીયા ઓર્ગેનિક્સ", "url": BASE, "telephone": PHONE_INTL,
      "image": BASE + "og-image.png", "logo": BASE + "icon-512.png", "description": SITE['en']['desc'],
      "address": {"@type": "PostalAddress", "addressRegion": "Gujarat", "addressCountry": "IN"},
      "areaServed": "Gujarat, India", "knowsAbout": ["Natural farming", "Organic farming", "Organic vegetables", "Cold-pressed oil", "Jaggery"],
      "availableLanguage": ["English", "Gujarati"],
      "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_INTL, "contactType": "customer service", "availableLanguage": ["English", "Gujarati"]}
    }, {
      "@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "Jeeya Organics",
      "inLanguage": ["en", "gu"], "publisher": {"@id": BASE + "#business"}
    }, {
      "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": d['lang'], "url": u,
      "mainEntity": [{"@type": "Question", "name": f[i][0], "acceptedAnswer": {"@type": "Answer", "text": f[i][1]}} for f in FAQ]
    }]
    return f'''<title>{e(d['title'])}</title>
<meta name="description" content="{e(d['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="gu" href="{BASE}gu/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta name="theme-color" content="#2e7d32"><meta name="color-scheme" content="light">
<meta name="application-name" content="Jeeya Organics"><meta name="apple-mobile-web-app-title" content="Jeeya Organics">
<meta name="author" content="Jeeya Organics"><meta name="publisher" content="Jeeya Organics"><meta name="generator" content="Jeeya build.py">
<meta name="keywords" content="{e(KW[lang])}">
<meta name="format-detection" content="telephone=yes,address=no,email=no">
<meta name="geo.region" content="IN-GJ"><meta name="geo.placename" content="Gujarat"><meta name="language" content="{d['lang']}"><meta http-equiv="content-language" content="{d['lang']}">
<meta name="rating" content="general"><meta name="distribution" content="global">
{('<meta name="google-site-verification" content="'+e(GOOGLE_VERIFY)+'">') if GOOGLE_VERIFY else ''}{('<meta name="msvalidate.01" content="'+e(BING_VERIFY)+'">') if BING_VERIFY else ''}
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data: https://drive.google.com https://lh3.googleusercontent.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; connect-src 'self' https://script.google.com https://script.googleusercontent.com; form-action 'none'; base-uri 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website"><meta property="og:site_name" content="Jeeya Organics">
<meta property="og:title" content="{e(d['og_title'])}"><meta property="og:description" content="{e(d['desc'])}">
<meta property="og:url" content="{u}"><meta property="og:image" content="{BASE}og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png"><meta property="og:image:alt" content="{e('Natural farm field at sunrise' if lang=='en' else 'સૂર્યોદય સમયે કુદરતી ખેતર')}">
<meta property="og:locale" content="{d['og_locale']}"><meta property="og:locale:alternate" content="{d['og_alt']}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(d['og_title'])}"><meta name="twitter:description" content="{e(d['desc'])}"><meta name="twitter:image" content="{BASE}og-image.png">
<link rel="icon" type="image/svg+xml" href="{{{{ROOT}}}}favicon.svg"><link rel="apple-touch-icon" href="{{{{ROOT}}}}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
def faq_html(lang):
    i = 0 if lang == 'en' else 1
    return ''.join(f'<details><summary>{e(f[i][0])}</summary><p>{e(f[i][1])}</p></details>' for f in FAQ)
tpl = open('src/index.template.html', encoding='utf-8').read()
def build(lang):
    s = tpl
    s = s.replace('<!--HEAD-->', head(lang)).replace('<!--FAQ-->', faq_html(lang))
    s = s.replace('<html lang="en">', f'<html lang="{lang}">')
    root = '' if lang == 'en' else '../'
    s = s.replace('{{ROOT}}', root).replace('{{EN_URL}}', root or './').replace('{{GU_URL}}', 'gu/' if lang == 'en' else './')
    s = s.replace('{{EN_CUR}}', 'aria-current="page"' if lang == 'en' else '').replace('{{GU_CUR}}', 'aria-current="page"' if lang == 'gu' else '')
    if lang == 'gu':
        def rep(m):
            attrs = m.group(0)
            return attrs
        # text elements carrying data-gu: swap inner text
        s = re.sub(r'<(\w+)([^>]*?)\sdata-gu="([^"]*)"([^>]*)>(.*?)</\1>', lambda m: f'<{m.group(1)}{m.group(2)}{m.group(4)}>{m.group(3)}</{m.group(1)}>', s, flags=re.S)
        s = re.sub(r'\salt="[^"]*"([^>]*?)\sdata-gu-alt="([^"]*)"', lambda m: f' alt="{m.group(2)}"{m.group(1)}', s)
        s = re.sub(r'aria-label="[^"]*"\s+data-gu-label="([^"]*)"', r'aria-label="\1"', s)
    # strip helper attributes
    s = re.sub(r'\sdata-gu(-alt|-label)?="[^"]*"', '', s)
    s = s.replace('class="brand" href="#top"', 'class="brand" href="#top"')
    return s
os.makedirs('gu', exist_ok=True)
open('index.html', 'w', encoding='utf-8').write(build('en'))
open('gu/index.html', 'w', encoding='utf-8').write(build('gu'))
open('sitemap.xml', 'w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
<url><loc>{BASE}</loc><xhtml:link rel="alternate" hreflang="en" href="{BASE}"/><xhtml:link rel="alternate" hreflang="gu" href="{BASE}gu/"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/></url>
<url><loc>{BASE}gu/</loc><xhtml:link rel="alternate" hreflang="en" href="{BASE}"/><xhtml:link rel="alternate" hreflang="gu" href="{BASE}gu/"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/></url>
</urlset>
''')
path = '/' + BASE.split('/', 3)[3] if BASE.count('/') > 3 else '/'
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: {path}app/\nSitemap: {BASE}sitemap.xml\n')
print('built')
