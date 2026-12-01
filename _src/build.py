import re, os, html, json, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *

OUT = "/home/claude/newsite"
E = html.escape

CSS = """
:root{--bg:#f7f5f0;--ink:#16211d;--mute:#5b6862;--line:#e2ddd2;--card:#fff;--acc:#0f6b57;--acc2:#0a4d3e;--gold:#f0c24b;--soft:#e9f3ef}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 "Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
h1,h2,h3{font-family:"Plus Jakarta Sans","Inter",system-ui,sans-serif;font-weight:800;line-height:1.12;margin:0 0 .5em;letter-spacing:-.03em}h3{font-weight:700;letter-spacing:-.015em}
h1{font-size:clamp(2.2rem,5.6vw,3.6rem)}h2{font-size:clamp(1.4rem,3vw,1.9rem);margin-top:1.6em}h3{font-size:1.15rem}
a{color:var(--acc2)}img{max-width:100%}
.w{max-width:1080px;margin:0 auto;padding:0 20px}
header.top{position:sticky;top:0;z-index:20;background:rgba(247,245,240,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .w{display:flex;align-items:center;justify-content:space-between;height:62px;gap:16px}
.brand{display:flex;align-items:center;gap:10px;font-family:"Plus Jakarta Sans","Inter",sans-serif;font-weight:800;letter-spacing:-.02em;font-size:1.1rem;color:var(--ink);text-decoration:none}
.mark{width:32px;height:32px;display:grid;place-items:center}.mark svg{display:block}
nav a{color:var(--ink);text-decoration:none;margin-left:20px;font-size:.95rem}nav a:hover{color:var(--acc)}
.hero{padding:56px 0 30px}.hero p.lead{font-size:1.15rem;color:var(--mute);max-width:640px}
.pill{display:inline-block;background:var(--soft);color:var(--acc2);border-radius:99px;padding:4px 12px;font-size:.8rem;font-weight:600;margin-bottom:14px}

.ct{border-collapse:separate;border-spacing:0 10px;width:100%;min-width:860px}
.ct thead th{background:linear-gradient(90deg,#0a4d3e,#0f6b57);color:#fff;font:700 .76rem "Plus Jakarta Sans","Inter",sans-serif;letter-spacing:.07em;text-transform:uppercase;padding:15px 10px;text-align:left;border:0}
.ct thead th:first-child{border-radius:14px 0 0 14px}.ct thead th:last-child{border-radius:0 14px 14px 0}
.ct tbody td{background:#fff;padding:12px 10px;vertical-align:middle;border-top:1px solid #ece8de;border-bottom:1px solid #ece8de}
.ct tbody td:first-child{border-left:4px solid #f5a524;border-radius:14px 0 0 14px}.ct tbody td:last-child{border-radius:0 14px 14px 0;border-right:1px solid #ece8de}
.ct tbody tr{box-shadow:0 6px 18px rgba(22,33,29,.05)}
.cl{display:flex;align-items:center;gap:14px}.cl .rk{color:#a4aea9;font:700 .85rem "Plus Jakarta Sans",sans-serif;min-width:20px}
.cl img,.cl .lg{width:56px;height:56px;border-radius:50%;border:1px solid var(--line);padding:7px;object-fit:contain;background:#fff;flex:none}.cl .lg{padding:0;font-size:1.25rem;background:#eef5f1;color:var(--acc2)}
.cn b{display:block;font:700 1.05rem "Plus Jakarta Sans","Inter",sans-serif;letter-spacing:-.01em;line-height:1.2}.cn a,.cn span.sub{font-size:.85rem;color:var(--mute);text-decoration:none}.cn a:hover{color:var(--acc)}
.code2{display:inline-flex;align-items:center;gap:10px;border:1.5px dashed #2c9b7d;background:#f1f9f5;border-radius:12px;padding:7px 8px 7px 12px}
.code2 code{font:700 .86rem ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#0a4d3e;letter-spacing:.03em}
.code2 .ic{border:0;background:var(--acc);color:#fff;width:34px;height:34px;border-radius:9px;cursor:pointer;display:grid;place-items:center;font-size:1rem;padding:0}.code2 .ic:hover{background:var(--acc2)}
.dp{display:inline-flex;align-items:center;gap:6px;background:linear-gradient(135deg,#ffb23f,#ff8a1f);color:#fff;font:800 1rem "Plus Jakarta Sans",sans-serif;border-radius:12px;padding:9px 15px;box-shadow:0 6px 14px rgba(255,138,31,.28);white-space:nowrap}
.gcards{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:18px;margin:12px 0 30px}.gc{position:relative;background:#fff;border:1px solid #ece8de;border-radius:18px;padding:20px;box-shadow:0 8px 24px rgba(22,33,29,.06);overflow:hidden}.gc:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--bar,#ddd)}.gc.m1{--bar:linear-gradient(90deg,#f5c542,#e8a317)}.gc.m2{--bar:linear-gradient(90deg,#c9d0d8,#8e99a6)}.gc.m3{--bar:linear-gradient(90deg,#e0a46b,#b8702f)}.gc .top{display:flex;align-items:center;gap:12px}.gc .top img,.gc .top .lg{width:40px;height:40px;border-radius:10px;flex:none}.gc h3{margin:0;font-size:1.1rem;flex:1}.medal{width:34px;height:34px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-weight:800;color:#fff;font-size:.8rem;flex:none;background:#9aa5a0}.medal.m1{background:radial-gradient(circle at 30% 30%,#ffe48a,#d9980f)}.medal.m2{background:radial-gradient(circle at 30% 30%,#eef1f4,#8e99a6)}.medal.m3{background:radial-gradient(circle at 30% 30%,#f0c08f,#a8601f)}.gc .sc{display:flex;align-items:baseline;gap:10px;margin:14px 0 4px}.gc .sc b{font:800 2.6rem/1 "Plus Jakarta Sans","Inter",sans-serif;letter-spacing:-.02em}.gc .sc small{color:var(--mut);font-weight:600}.gc .sl{font-size:.78rem;font-weight:700;color:var(--mut);line-height:1.2;text-transform:uppercase;letter-spacing:.04em}.gc .tA{color:#177a4a}.gc .tB{color:#2f7fb8}.gc .tC{color:#d98a1c}.gc .tD{color:#7b8794}.gc .band.gA{background:#e6f6ed;color:#177a4a;border:1px solid #c5e8d3}.gc .band.gB{background:#e8f1f9;color:#2f7fb8;border:1px solid #cfe1f1}.gc .band.gC{background:#fdf1de;color:#b46f0d;border:1px solid #f3dcb3}.gc .band.gD{background:#eef0f3;color:#5f6b78;border:1px solid #dde1e6}.gc .vp{font-weight:700;color:var(--acc);margin-right:auto;text-decoration:none}.gc .top .dpl{margin-left:auto}.gc{background:linear-gradient(180deg,#fff,#fbfbf8)}.gc .band{display:inline-block;border-radius:99px;padding:3px 10px;font-weight:700;font-size:.8rem;color:#fff}.gc .meta{color:var(--mut);font-size:.92rem;margin:8px 0 12px}.gc .acts{display:flex;gap:10px;align-items:center;border-top:1px solid #ece8de;padding-top:12px;flex-wrap:wrap}.gc .acts .btn{padding:8px 11px;font-size:.9rem;white-space:nowrap}.gc .acts{gap:8px}.gc .dpl{font-weight:700;color:#b25e00}.bh{display:flex;align-items:center;gap:12px;margin:26px 0 4px}.bh .gr{width:34px;height:34px}.gr{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;font-weight:800;font-size:1.05rem;color:#fff}.gA{background:#177a4a}.gB{background:#2f7fb8}.gC{background:#d98a1c}.gD{background:#7b8794}.gl{display:flex;gap:14px;flex-wrap:wrap;margin:6px 0 14px;font-size:.92rem}.gl span{display:inline-flex;align-items:center;gap:6px}.gl .gr{width:24px;height:24px;font-size:.8rem;border-radius:7px}.st{display:inline-flex;align-items:center;gap:7px;background:#e6f6ed;color:#177a4a;border:1px solid #c5e8d3;border-radius:99px;padding:6px 14px;font-weight:600;font-size:.9rem}.st:before{content:"";width:8px;height:8px;border-radius:50%;background:#22b45e}
.gcards{gap:22px}.gc{border:1px solid #e6e1d3;border-radius:22px;padding:24px 24px 20px;background:linear-gradient(160deg,#ffffff 0%,#f7f5ee 100%);box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 14px 34px rgba(22,33,29,.09);transition:transform .18s,box-shadow .18s}.gc:hover{transform:translateY(-3px);box-shadow:0 20px 44px rgba(22,33,29,.14)}.gc:before{height:5px}.gc.m1{background:linear-gradient(160deg,#fffdf4 0%,#fbf1d2 100%);border-color:#ecd48a}.gc.m1{box-shadow:0 0 0 1px #f0d98f,0 18px 40px rgba(232,163,23,.22)}.gc .sc{margin:16px 0 8px}.gc .sc b{font-size:3rem;background:linear-gradient(180deg,currentColor,rgba(0,0,0,.55));-webkit-background-clip:text;background-clip:text}.gc .meter{display:flex;gap:5px;margin:2px 0 12px}.gc .meter i{flex:1;height:7px;border-radius:99px;background:#e4e1d6}.gc .meter i.on{background:linear-gradient(90deg,#1f9d63,#2fbf7f)}.gc .meter i.half{background:linear-gradient(90deg,#1f9d63 50%,#e4e1d6 50%)}.gc .chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}.gc .chips span{font-size:.74rem;font-weight:700;padding:3px 9px;border-radius:99px;background:#eef3ef;color:#2d5a45;border:1px solid #d8e5dc}.gc .chips span.no{background:#f4f2ec;color:#8a8576;border-color:#e6e2d6;text-decoration:line-through}.gc .band{font-size:.72rem;letter-spacing:.05em;text-transform:uppercase;padding:4px 11px}.bh{padding:14px 18px;border-radius:16px;background:linear-gradient(90deg,#16352b,#1f5b45);color:#fff;margin:34px 0 16px}.bh b{font-size:1.15rem;color:#fff}.bh .note{color:#cfe6da;margin-left:auto}.bh .gr{box-shadow:0 0 0 3px rgba(255,255,255,.25)}
.btn.go{background:var(--acc);padding:13px 20px;border-radius:12px;box-shadow:0 8px 18px rgba(15,107,87,.25);white-space:nowrap}
.ct td.of{color:var(--ink);font-size:.95rem}.ct .st{padding:5px 10px;font-size:.85rem}.ct .btn.go{padding:11px 14px;white-space:nowrap}.ct .cn .sub,.ct .cn a{white-space:nowrap}
.lg{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:10px;background:#e8efe6;color:#2f5d3a;font:800 1.05rem 'Plus Jakarta Sans',sans-serif;flex:none}
.btn{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;font-weight:600;border-radius:10px;padding:11px 20px;border:0;cursor:pointer;font-size:.95rem}
.btn:hover{background:var(--acc2)}.btn.ghost{background:transparent;color:var(--acc2);border:1.5px solid var(--acc)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
.vc{display:flex;flex-direction:column;gap:10px}.vc .row{display:flex;align-items:center;gap:12px}
.vc img,.logo{width:44px;height:44px;border-radius:10px;border:1px solid var(--line);object-fit:cover;background:#fff}
.vc b{font-size:1.05rem}.big{font-family:"Plus Jakarta Sans","Inter",sans-serif;font-weight:800;letter-spacing:-.03em;font-size:2rem;color:var(--acc);line-height:1}
.tag{font-size:.75rem;background:var(--soft);color:var(--acc2);border-radius:6px;padding:2px 8px;font-weight:600}
.code{display:flex;align-items:center;justify-content:space-between;gap:10px;border:1.5px dashed var(--acc);border-radius:10px;padding:8px 12px;background:#fbfdfc}
.code code{font:700 1rem ui-monospace,Menlo,monospace;letter-spacing:.04em}
.code button{background:var(--gold);border:0;border-radius:7px;font-weight:700;padding:6px 12px;cursor:pointer}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:.94rem}
th,td{padding:12px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}th{background:#f0ede4;font-size:.78rem;text-transform:uppercase;letter-spacing:.05em;color:var(--mute)}
tr:last-child td{border-bottom:0}.scroll{overflow-x:auto}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.filters button{border:1px solid var(--line);background:#fff;border-radius:99px;padding:6px 14px;cursor:pointer;font-weight:600;color:var(--ink)}
.filters button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:720px){.two{grid-template-columns:1fr}nav a{margin-left:12px;font-size:.88rem}}
.good li::marker{color:var(--acc)}.watch li::marker{color:#b7791f}
.crumbs{font-size:.85rem;color:var(--mute);margin:22px 0 0}.crumbs a{color:var(--mute)}
.note{font-size:.85rem;color:var(--mute)}
.prose{max-width:740px}.prose p,.prose li{font-size:1.04rem}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}summary{cursor:pointer;font-weight:600}
footer{margin-top:70px;border-top:1px solid var(--line);padding:32px 0 50px;color:var(--mute);font-size:.9rem}
footer a{color:var(--mute);margin-right:18px;text-decoration:none}footer a:hover{color:var(--acc)}.fl{margin:0 0 10px}.fine{margin:0;font-size:.82rem}
.disc{background:#fdf6e3;border:1px solid #efdba3;border-radius:10px;padding:10px 14px;font-size:.88rem;color:#6b5513}
"""

JS = """<script>
document.addEventListener('click',function(e){var b=e.target.closest('[data-copy]');if(b){var c=b.getAttribute('data-copy');(navigator.clipboard?navigator.clipboard.writeText(c):Promise.reject()).catch(function(){}).finally(function(){var o=b.innerHTML;b.innerHTML=b.classList.contains('ic')?'&#10003;':'Copied';setTimeout(function(){b.innerHTML=o},1400)})}
var f=e.target.closest('[data-filter]');if(f){document.querySelectorAll('[data-filter]').forEach(function(x){x.classList.remove('on')});f.classList.add('on');var v=f.getAttribute('data-filter');document.querySelectorAll('[data-scope]').forEach(function(r){r.style.display=(v==='all'||r.getAttribute('data-scope')===v)?'':'none'})}});
</script>"""

def url(p): return f"{DOMAIN}/{p}" if p else f"{DOMAIN}/"

TT={"how-to-choose-a-reliable-peptide-vendor.html":"How to Choose a Research Peptide Vendor: 10 Checks",
"how-to-compare-peptide-prices-per-mg.html":"How to Compare Peptide Prices Per mg (Worked Examples)",
"how-peptide-coupon-codes-work.html":"How Peptide Coupon Codes Work: Sitewide vs Eligible",
"hplc-vs-mass-spectrometry-peptide-testing.html":"HPLC vs Mass Spectrometry: What Each Peptide Test Shows",
"peptide-shipping-times-and-customs.html":"Peptide Shipping Times and Customs: What to Expect",
"peptide-vendors-compared.html":"Peptide Vendors Compared: Discounts, Shipping, Testing",
"what-research-use-only-means.html":"What 'Research Use Only' Means on Peptide Labels",
"best-peptide-coupon-codes.html":"Best Peptide Coupon Codes: Which Vendor Wins at What",
"index.html":"Peptide Coupon Club: Research Peptide Coupon Codes"}
DD={"contact.html":"Contact Peptide Coupon Club to report a coupon code that no longer works, correct a vendor detail or suggest a research-peptide vendor to add.",
"disclosure.html":"How Peptide Coupon Club earns a commission from affiliate links, what that means for the price you pay and how it affects the vendors we list.",
"privacy.html":"How Peptide Coupon Club handles visitor data, cookies and the third-party affiliate links on this site."}
def head(title, desc, path, extra="", robots="index,follow,max-snippet:-1,max-image-preview:large"):
    title=TT.get(path,title);desc=DD.get(path,desc)
    sfx=" | "+BRAND
    if len(title)>60 and title.endswith(sfx): title=title[:-len(sfx)]
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="utunm33nXn_7o7hyPgfJy0zD3kIU_fuN4-B3JGvMOE4" />
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url(path)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url(path)}"><meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="robots" content="{robots}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet"><style>{CSS}</style>{extra}</head><body>"""

def header():
    return f"""<header class="top"><div class="w"><a class="brand" href="/"><span class="mark"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="32" height="32" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6b57"/><rect x="7" y="11.5" width="26" height="17" rx="3.2" fill="#fff"/><circle cx="7" cy="20" r="2.8" fill="#0f6b57"/><circle cx="33" cy="20" r="2.8" fill="#0f6b57"/><circle cx="15.8" cy="16.6" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><circle cx="24.2" cy="23.4" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><path d="M24.6 15.4 15.4 24.6" stroke="#f0c24b" stroke-width="2.2" stroke-linecap="round"/></svg></span>{E(BRAND)}</a>
<nav><a href="/coupons.html">Coupons</a><a href="/peptide-vendors-compared.html">Compare</a><a href="/peptide-price-per-mg.html">Prices</a><a href="/vendor-grades.html">Grades</a><a href="/guides.html">Guides</a></nav></div></header>"""

def footer():
    return f"""<footer><div class="w"><p class="fl"><a href="/about.html">About</a><a href="/guides.html">Guides</a><a href="/how-we-check-vendors.html">How we check vendors</a><a href="/disclosure.html">Affiliate disclosure</a><a href="/privacy.html">Privacy</a><a href="/contact.html">Contact</a></p>
<p class="fine">&copy; {E(BRAND)} &middot; Affiliate links &middot; For laboratory research use only. Codes and prices can change, so check your cart before paying.</p></div></footer>{JS}</body></html>"""

def jsonld(o): return f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False)}</script>'

def crumbs(items):
    h='<p class="crumbs">'+" › ".join(f'<a href="{u}">{E(n)}</a>' if u else E(n) for n,u in items)+"</p>"
    ld={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":url(u.lstrip('/')) if u else None} for i,(n,u) in enumerate(items)]}
    for it in ld["itemListElement"]:
        if it["item"] is None: del it["item"]
    return h, jsonld(ld)

def logo(v):
    if os.path.exists(os.path.join(OUT,"img","l",v["slug"]+".webp")):
        return f'<img src="/img/l/{v["slug"]}.webp" alt="{E(v["name"])} logo" width="44" height="44" loading="lazy">'
    if v.get("link"):
        from urllib.parse import urlparse
        host=urlparse(v["link"]).netloc
        ch=E(v["name"][:1].upper())
        oe="this.replaceWith(Object.assign(document.createElement(&quot;span&quot;),{className:&quot;lg&quot;,textContent:&quot;"+ch+"&quot;}))"
        return '<img src="https://www.google.com/s2/favicons?domain='+host+'&amp;sz=128" alt="'+E(v["name"])+' logo" width="44" height="44" loading="lazy" style="border-radius:10px;background:#fff" onerror="'+oe+'">'
    return f'<span class="lg" aria-hidden="true">{E(v["name"][:1].upper())}</span>'
def codebox(v): return f'<div class="code"><code>{E(v["code"])}</code><button type="button" data-copy="{E(v["code"])}">Copy</button></div>'
def deal(v,label="Get this deal"):
    if not v.get("link"): return '<span class="note">Enter at checkout</span>'
    return f'<a class="btn" href="{E(v["link"])}" target="_blank" rel="sponsored noopener">{label}</a>'

def write(path, content):
    fp=os.path.join(OUT,path); os.makedirs(os.path.dirname(fp),exist_ok=True)
    open(fp,"w",encoding="utf-8").write(content)

pages=[]
for _v in V: _v['lab']=_v['lab'].replace('third-party COA per lot','third-party testing per lot')

from urllib.parse import urlparse as _urlp
def _mk(t):
    n=t['name'];labs=t.get('labs') or '';c=t.get('coas','—')
    cnt=c if c not in ('—','') else 'Not stated'
    sc=t['scope'];eligible=sc.lower().startswith('eligible')
    good=[]
    if labs: good.append(f"Names its testing lab: {labs}.")
    if c.endswith('COAs'): good.append(f"Lists {c} on its site.")
    elif c=='COA library': good.append("Has a certificate of analysis library on its site.")
    good.append(f"{t['pct']}% off with {t['code']}." if t['pct'] else f"Offers the code {t['code']}.")
    watch=["Codes can change, so confirm the discount line in your cart before you pay."]
    if eligible: watch.append("The code covers eligible products only, so check that your items qualify.")
    if not labs: watch.append("We have not recorded a named testing lab for this vendor.")
    q=[(f"Does the {n} code work on the whole cart?", ("It is listed as a sitewide code, so it should apply to everything in the cart. Confirm the discount line at checkout." if not eligible else "It is listed for eligible products only, so some items may not qualify. Confirm the discount line at checkout."))]
    if labs: q.append((f"Which lab tests {n} products?", f"{n} lists {labs} as its testing provider."))
    q.append((f"How many COAs does {n} list?", ("It lists "+c+" on its site." if c.endswith('COAs') else ("It has a COA library on its site, but we have not counted the certificates." if c=='COA library' else "We have not found certificates listed for this vendor yet."))))
    lead=f"A {t['pct']}% code" if t['pct'] else "A coupon code"
    lead+=f" for {n}, {sc.lower()}."
    v=dict(slug=t['slug'],name=n,code=t['code'],pct=t['pct'],scope=sc,link=t.get('link'),ships="Not stated",delivery=(t.get('delivery') if t.get('delivery') not in (None,'—') else 'Not stated'),
      lab=labs or "Not named",coas=cnt,products="not stated",lead='',good=good,watch=watch,
      why=f"{n} is on the list because its code gives {t['pct']}% off" if t['pct'] else f"{n} is on the list because it has an active code",q=q,detail=True,coa_url=t.get('coa_url'),labs=labs)
    v['why']+=(f" and it names {labs} as its lab." if labs else ".")
    return v
EX=[_mk(t) for t in T]
EXS={v['slug'] for v in EX}
NOIDX='noindex,follow'
VALL=sorted(list(V)+EX,key=lambda v:(-v['pct'],v['name']))
INDEX_N=25
INDEX_EX={v['slug'] for v in VALL[:INDEX_N] if v['slug'] in EXS and v.get('labs') and v.get('coas')!='None listed'}
import statistics as _st
def _n(c):
    m=re.match(r"(\d+) COAs",c or "");return int(m.group(1)) if m else None
_counts=[x for x in (_n(v.get('coas')) for v in VALL) if x]
def grade(v):
    parts=[];s=0
    lab=(v.get('labs') or v.get('lab') or '').strip();ll=lab.lower()
    if not lab or ll.startswith('not named (says') or ll.startswith('not'):
        p=1 if ll.startswith('not named (says') else 0;why="Says tests are independent but names no lab" if p else "No testing lab named"
    elif ll.startswith('third-party'): p=1;why="Mentions a third-party lab without naming it"
    else: p=3;why="Names its testing lab"
    parts.append(("Testing lab",p,3,why));s+=p
    c=str(v.get('coas') or '').strip();cl=c.lower();m=re.match(r"(\d+)",c)
    if m:
        n=int(m.group(1));p=3 if n>=10 else 2 if n>=3 else 1;why=f"Lists {n} certificate{'s' if n!=1 else ''}"
    elif any(k in cl for k in ('library','archive','portal','every','published','filed','site')): p=2;why="Publishes certificates on its site"
    else: p=0;why="No certificates found"
    parts.append(("Certificates",p,3,why));s+=p
    d=str(v.get('delivery') or '')
    p=2 if (re.search(r"\d",d) or 'same' in d.lower()) else 0
    parts.append(("Delivery information",p,2,"Gives a delivery or dispatch estimate" if p else "No delivery estimate recorded"));s+=p
    sh=str(v.get('ships') or '')
    p=1 if sh and sh not in ('Not stated','Not listed','\u2014') else 0
    parts.append(("Shipping origin",p,1,"States where it ships from" if p else "Shipping origin not recorded"));s+=p
    p=1 if v.get('scope')!='Not confirmed' else 0
    parts.append(("Clear code terms",p,1,"States what the code covers" if p else "Scope of the code not stated"));s+=p
    L='A' if s>=9 else 'B' if s>=6 else 'C' if s>=4 else 'D'
    return s,L,parts
def gbadge(v):
    s,L,_=grade(v);return f'<span class="gr g{L}" title="Transparency grade {L} ({s}/10)">{L}</span>'
def grade_box(v):
    s,L,parts=grade(v)
    rows="".join(f"<tr><td>{E(a)}</td><td>{E(w)}</td><td>{p}/{m}</td></tr>" for a,p,m,w in parts)
    return f'<h2>Transparency grade: {L}</h2><div class="card" style="margin-bottom:26px"><div style="display:flex;gap:14px;align-items:center"><span class="gr g{L}" style="width:48px;height:48px;font-size:1.5rem">{L}</span><div><b>{s} out of 10</b><br><span class="note">How much {E(v["name"])} documents about testing and shipping. Not a rating of product quality or safety.</span></div></div><table style="margin-top:12px"><tbody>{rows}</tbody></table><p class="note">The grade is not affected by discounts or commissions. <a href="/how-we-check-vendors.html#grade">How it is scored</a>.</p></div>'
def _gkey(v):
    s,L,parts=grade(v);n=_n(v.get('coas')) or 0
    return (-s,-n,v['name'].lower())
_bands=[("A","9 to 10 points","Well documented"),("B","6 to 8 points","Good documentation"),("C","4 to 5 points","Partial documentation"),("D","0 to 3 points","Little published")]
def _meter(parts):
    segs="".join('<i class="on"></i>' if p>=m else ('<i class="half"></i>' if p>0 else '<i></i>') for a,p,m,w in parts)
    short={"Testing lab":"Named lab","Certificates":"Certificates","Delivery information":"Delivery","Shipping origin":"Ships from","Clear code terms":"Code terms"}
    chips="".join(f'<span class="{"" if p>0 else "no"}">{short.get(a,a)}</span>' for a,p,m,w in parts)
    return f'<div class="meter" aria-hidden="true">{segs}</div><div class="chips">{chips}</div>'

def _gcard(rank,v):
    s,L,parts=grade(v)
    top=(L=="A" and rank<=3)
    medal=f'<span class="medal m{rank}" aria-hidden="true">{rank}</span>' if top else f'<span class="medal" aria-hidden="true">#{rank}</span>'
    cls=f' m{rank}' if top else ''
    d={a:w for a,p,m,w in parts}
    meta=f"{d['Testing lab']}. {d['Certificates']}. {d['Delivery information']}."
    use=(f'<a class="btn" href="{E(v["link"])}" target="_blank" rel="sponsored noopener">Use code</a>' if v.get("link") else '')
    dp=(str(v['pct'])+'% off') if v['pct'] else 'Active code'
    return f'<div class="gc{cls}"><div class="top">{medal}{logo(v)}<h3>{E(v["name"])}</h3><span class="dpl">{dp}</span></div><div class="sc"><b class="t{L}">{s}</b><span class="sl">Grade score<br><small>/ 10</small></span><span class="band g{L}">Band {L}</span></div>{_meter(parts)}<p class="meta">{E(meta)}</p><div class="acts"><a class="vp" href="/{v["slug"]}-coupon-code.html">View profile <span aria-hidden="true">&rarr;</span></a>{use}</div></div>'

def vendor_depth(v):
    nT=len(VALL);pct=v['pct'];name=v['name']
    o=""
    # position
    if pct:
        higher=sum(1 for x in VALL if x['pct']>pct);tied=sum(1 for x in VALL if x['pct']==pct and x is not v)
        pos=f"{name} offers {pct}% off. On our list of {nT} vendors, {higher} offer a bigger percentage"+(f" and {tied} others offer the same." if tied else ".")
        sw=sum(1 for x in VALL if x['scope']=='Sitewide');elig=sum(1 for x in VALL if x['scope'].lower().startswith('eligible'))
        pos+=f" {sw} of the {nT} codes are sitewide and {elig} cover eligible products only; this one is {'sitewide' if v['scope']=='Sitewide' else 'limited to eligible products' if v['scope'].lower().startswith('eligible') else 'listed without a stated scope'}."
    else:
        pos=f"{name} lists a code but no percentage we could confirm, so we show it as an active code and rank it by name rather than size."
    o+=f"<h2>Where {E(name)} sits on our list</h2><div class=\"prose\"><p>{E(pos)}</p></div>"
    # worked example
    if pct:
        full=100*pct/100;half=50*pct/100
        ex=f"Illustrative arithmetic: on a $100 basket, {pct}% off is ${full:.2f} off if every item qualifies."
        if v['scope'].lower().startswith('eligible'): ex+=f" Because this code covers eligible products only, if just half the basket qualifies the saving falls to about ${half:.2f}. Check the discount line before you pay."
        else: ex+=" Because the code is sitewide, the saving should apply to the whole cart, before shipping."
        o+=f"<h2>What the code is worth in practice</h2><div class=\"prose\"><p>{E(ex)}</p></div>"
    # testing
    labs=v.get('labs');c=v.get('coas')
    tp=[]
    if labs and labs.lower().startswith('third-party'): tp.append(f"{name} says its products are tested by a third-party lab, but we have not recorded the lab's name. Ask the vendor which lab it is before you rely on the claim.")
    elif labs: tp.append(f"{name} names {labs} as its testing provider. Look up the lab's own site to see what it says it tests, and match the lot number on any certificate to the product you order.")
    n=_n(c)
    if n and _counts:
        med=_st.median(_counts);rk=1+sum(1 for x in _counts if x>n)
        tp.append(f"It lists {n} certificates. Among the {len(_counts)} vendors with a count we recorded, the median is {med:g} and this vendor ranks {rk} by count. A higher count is not a quality rating; it only shows how many certificates are published.")
    elif c=="COA library": tp.append("It publishes a library of certificates rather than a fixed number we could count. Check whether the certificates are organised by lot and whether recent lots are covered.")
    if tp: o+=f"<h2>Testing documentation</h2><div class=\"prose\">"+"".join(f"<p>{E(t)}</p>" for t in tp)+"</div>"
    # shared code
    same=[x for x in VALL if x['code']==v['code'] and x is not v]
    ask=[]
    if labs and labs.lower().startswith('third-party'): ask.append("Which lab tests your products, and can you show the report for the lot I will receive?")
    elif not labs: ask.append("Which lab tests your products, and where can I see the certificates?")
    else: ask.append("Does the certificate I can see match the lot number on the product I will receive?")
    if v['scope'].lower().startswith('eligible'): ask.append("Which products are excluded from the code?")
    if v.get('delivery') in (None,'Not stated','—'): ask.append("How long does delivery usually take to my country, and where do you ship from?")
    ask.append("Does the code combine with other offers or first-order discounts?")
    note=f" The code {v['code']} is also listed for {len(same)} other vendor{'s' if len(same)!=1 else ''} on this site. That is normal for a shared partner code, and it is the discount line in your cart that tells you whether it worked." if same else ""
    o+=f"<h2>Questions worth asking {E(name)} before you order</h2><ul>"+"".join(f"<li>{E(a)}</li>" for a in ask)+f"</ul><div class=\"prose\"><p>{E(note.strip())}</p></div>" if note else f"<h2>Questions worth asking {E(name)} before you order</h2><ul>"+"".join(f"<li>{E(a)}</li>" for a in ask)+"</ul>"
    # similar
    cand=[x for x in VALL if x is not v and x['scope']==v['scope']];cand.sort(key=lambda x:(abs(x['pct']-pct),x['name']));sim=cand[:3]
    if sim:
        li="".join(f'<li><a href="/{x["slug"]}-coupon-code.html">{E(x["name"])}</a>: {str(x["pct"])+"% off" if x["pct"] else "active code"}, {E(x["scope"].lower())}</li>' if (x["slug"] not in EXS or x["slug"] in INDEX_EX) else f'<li>{E(x["name"])}: {str(x["pct"])+"% off" if x["pct"] else "active code"}, {E(x["scope"].lower())}</li>' for x in sim)
        o+=f"<h2>Similar offers to compare</h2><ul>{li}</ul><p class=\"note\">Compare on price per mg for the product you want, not on the percentage alone. See <a href=\"/how-to-compare-peptide-prices-per-mg.html\">how to compare prices per mg</a>.</p>"
    return o
VS=sorted(V,key=lambda v:-v["pct"])

# ---------- HOME ----------
HQA=[("What is a peptide coupon code?","A promo code that takes a percentage off an order at a research-peptide vendor. Some apply to the whole cart and some only to eligible products."),
 ("How do I use a peptide coupon code?","Add your items to the cart, enter the code at checkout and check that the discount line shows before you pay."),
 ("Which vendor has the biggest discount?","Peptix USA at 25% with ALICEROS-WREW, on our current list."),
 ("Are the products for human use?","No. Everything these vendors sell is for laboratory research use only, and nothing on this site is medical advice."),
 ("Do you earn money from these links?","Yes. We earn a commission on some purchases at no extra cost to you. See the affiliate disclosure page.")]

cards="".join(f"""<div class="card vc"><div class="row">{logo(v)}<div><b>{E(v['name'])}</b> {gbadge(v)}<br>{'<span class="tag">'+E(v['scope'])+'</span>' if v['scope']!='Not confirmed' else '<span class="tag">Code listed</span>'}</div></div>
<div><span class="big">{v['pct']}% off</span></div><p class="note" style="margin:0">{E(v['lead'])}</p>{codebox(v)}
<div style="display:flex;gap:8px">{deal(v,'Get deal')}{('<a class="btn ghost" href="/'+v['slug']+'-coupon-code.html">Details</a>') if v['detail'] else ''}</div></div>""" for v in VS)
ld=[{"@context":"https://schema.org","@type":"WebSite","name":BRAND,"url":url(""),"description":TAGLINE},
    {"@context":"https://schema.org","@type":"Organization","name":BRAND,"url":url("")}]
h=head(f"{BRAND}: Research Peptide Coupon Codes", f"Coupon codes for {len(VALL)} research-peptide vendors, with delivery, testing lab and price-per-mg notes so you can compare before you buy.","",jsonld(ld[0])+jsonld(ld[1])+jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in HQA]}))
h+=header()+f"""<main><section class="hero"><div class="w"><span class="pill">{len(VALL)} vendor codes listed</span>
<h1>Peptide coupon codes, <span style="color:var(--acc)">all in one place</span></h1>
<p class="lead">Every code here comes with what it covers, the testing lab the vendor names, the certificates it lists, and delivery details where we found them. Start with the top codes below, or open the full table to sort through all of them.</p>
<p><a class="btn" href="/coupons.html">See all coupon codes</a> &nbsp; <a class="btn ghost" href="/guides.html">Read the guides</a></p></div></section>
<section><div class="w"><h2 style="margin-top:0">Top codes</h2><div class="grid">{cards}</div>
<p class="note">Codes can change without notice. Check the discount line in your cart before you pay.</p></div></section>
<section><div class="w two" style="margin-top:34px"><div class="card"><h3>What we compare</h3><p>Discount size and what it covers, delivery time, the named testing lab and how many certificates of analysis are listed, plus price per mg on products several vendors carry.</p></div>
<div class="card"><h3>What we do not do</h3><p>We do not give dosing, injection or results advice. Everything sold by these vendors is for laboratory research use only.</p></div></div></section>
<section><div class="w"><h2>Common questions</h2>{''.join('<details><summary>'+E(q)+'</summary><p>'+E(a)+'</p></details>' for q,a in HQA)}</div></section></main>"""+footer()
write("index.html",h); pages.append(("",1.0))

# ---------- COUPONS HUB ----------
ALL=VALL
ALLN=len(ALL)
_ic='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2.5"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>'
def _row(i,v):
    sub=('Top deal · ' if i<3 else '')+'View details'
    nm=f'<a href="/{v["slug"]}-coupon-code.html">{sub}</a>' if (v['slug'] not in EXS or v['slug'] in INDEX_EX) else f'<span class="sub">{"Top deal" if i<3 else "Coupon code"}</span>'
    nm=f'<a href="/{v["slug"]}-coupon-code.html">{sub}</a>'
    btn=(f'<a class="btn go" href="{E(v["link"])}" target="_blank" rel="sponsored noopener">Use code &#8599;</a>' if v.get("link") else '<span class="note">Enter at checkout</span>')
    return (f'<tr data-scope="{E(v["scope"])}"><td><div class="cl"><span class="rk">{i+1:02d}</span>{logo(v)}<div class="cn"><b>{E(v["name"])}</b>{nm}</div></div></td>'
      f'<td><div class="code2"><code>{E(v["code"])}</code><button type="button" class="ic" data-copy="{E(v["code"])}" aria-label="Copy code {E(v["code"])}">{_ic}</button></div></td>'
      f'<td><span class="dp">{(str(v["pct"])+"% Off") if v["pct"] else "Active code"}</span></td>'
      f'<td class="of">{E(v["scope"]) if v["scope"]!="Not confirmed" else "&mdash;"}</td><td>{gbadge(v)}</td><td><span class="st">Active</span></td><td>{btn}</td></tr>')
rows="".join(_row(i,v) for i,v in enumerate(ALL))
ld=jsonld({"@context":"https://schema.org","@type":"ItemList","name":f"Research peptide coupon codes","itemListElement":[{"@type":"ListItem","position":i+1,"name":f"{v['name']} coupon code","url":url(f"{v['slug']}-coupon-code.html")} for i,v in enumerate([x for x in VALL if x['slug'] not in EXS])]})
cr,crl=crumbs([("Home","/"),("Coupons",None)])
h=head(f"Peptide Coupon Codes: {ALLN} Vendors Compared | {BRAND}",f"Current peptide coupon codes for {ALLN} research vendors. Compare discount size, what each code covers, delivery time and testing documentation in one table.","coupons.html",ld+crl)
h+=header()+f"""<main><div class="w">{cr}<h1 style="margin-top:14px">Peptide coupon codes, side by side</h1>
<p class="prose"><b>Quick answer:</b> every code below is listed with its discount, what it covers and a link to the vendor's page. Sitewide means the whole cart; eligible products means only some items qualify. The first three rows are the biggest discounts. Use the filter to narrow the list.</p>
<p class="note">The grade shows how much a vendor documents about testing and shipping. It is not a rating of product quality or safety, and it is not affected by discounts or commissions. <a href="/how-we-check-vendors.html#grade">How it is scored</a>.</p>
<div class="filters"><button class="on" data-filter="all">All</button>{''.join('<button data-filter="'+sc+'">'+sc+'</button>' for sc in ['Sitewide','Eligible products'] if any(v['scope']==sc for v in V))}</div>
<div class="scroll"><table class="ct"><thead><tr><th>Vendor</th><th>Coupon code</th><th>Discount</th><th>Offer</th><th>Grade</th><th>Status</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Codes can change, so check the discount line in your cart before you pay.</p>
<h2>Top graded vendors</h2><p class="prose">The best-documented vendors on our list, ranked by transparency grade. <a href="/vendor-grades.html">See every grade</a> and <a href="/how-we-check-vendors.html#grade">how it is scored</a>.</p><div class="gcards">{"".join(_gcard(i+1,v) for i,v in enumerate(sorted(VALL,key=_gkey)[:4]))}</div>
<h2>What the columns mean</h2><div class="prose"><p><b>Coupon code</b> is what you type at checkout. <b>Discount</b> is the percentage the vendor states; some vendors do not state one, so we show "Active code". <b>Offer</b> says whether it applies to the whole cart or only eligible products. <b>Status</b> means the code was listed as live when we last checked, but vendors can change or end codes without notice, so look for the discount line in your cart before you pay.</p>
<p>Each vendor has a details page with the testing lab it names, certificates it lists and delivery information where we found it. We do not rank vendors on quality. The order of the table is by discount size only.</p></div>
<h2>How to pick between them</h2><div class="prose"><p>Start with what you want to buy, not with the biggest percentage. A 50% code on a vendor that does not stock your product is worth nothing, and a 20% code on the cheapest listed price can beat a larger discount on an expensive one. Our <a href="/how-to-compare-peptide-prices-per-mg.html">price-per-mg guide</a> shows how to do the sum in a minute.</p>
<p>Then look at testing. Vendors that name a lab and publish certificates let you check the report for your product. Our <a href="/how-to-read-a-peptide-coa.html">COA checklist</a> explains what to look for.</p></div></div></main>"""+footer()
write("coupons.html",h); pages.append(("coupons.html",0.9))

# ---------- VENDOR PAGES ----------
for v in VALL:
    others=[o for o in VALL if o["slug"]!=v["slug"]][:3]
    alt="".join(f'<a class="card" style="text-decoration:none;color:inherit" href="/{o["slug"]}-coupon-code.html"><div class="row" style="display:flex;gap:10px;align-items:center">{logo(o)}<div><b>{E(o["name"])}</b><br><span class="note">{o["pct"]}%{(' · '+E(o["scope"])) if o["scope"]!='Not confirmed' else ''}</span></div></div></a>' for o in others)
    faq=v["q"]+[(f"How do I use the {v['name']} coupon code?",f"Add your items to the cart, enter {v['code']} at checkout and confirm the discount line before you pay. If it does not apply, the vendor may have changed or ended it.")]
    fld=jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    art=jsonld({"@context":"https://schema.org","@type":"Article","headline":(f"{v['name']} coupon code: {v['pct']}% off" if v['pct'] else f"{v['name']} coupon code"),"author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND},"mainEntityOfPage":url(f"{v['slug']}-coupon-code.html")})
    cr,crl=crumbs([("Home","/"),("Coupons","/coupons.html"),(v["name"],None)])
    PCT=(f"{v['pct']}% Off with {v['code']}" if v['pct'] else f"Code {v['code']}")
    title=f"{v['name']} Coupon Code: {PCT} | {BRAND}"
    if len(title)>60: title=f"{v['name']} Coupon Code: {PCT}"
    if len(title)>60: title=f"{v['name']} Coupon Code"
    _bits=[]
    if v.get('lab') and not v['lab'].startswith('Not named'): _bits.append("tested by "+v['lab'])
    if v.get('delivery') and v['delivery'][:1].isdigit(): _bits.append("delivery in "+v['delivery'])
    _sc=f" ({v['scope'].lower()})" if v['scope']!='Not confirmed' else ""
    _extra=("; "+", ".join(_bits)) if _bits else ""
    desc=(f"Use {v['code']} for {v['pct']}% off at {v['name']}{_sc}{_extra}. See what to check first." if v['pct'] else f"{v['name']} code {v['code']}: what it covers{_extra}. See what to check first.")
    if len(desc)>158: desc=(f"Use {v['code']} for {v['pct']}% off at {v['name']}{_sc}. See the testing lab, delivery and what to check first." if v['pct'] else f"{v['name']} code {v['code']}: what it covers, the testing lab and what to check first.")
    if len(desc)>158: desc=f"{v['name']} coupon code {v['code']}: what it covers and what to check first."
    h=head(title,desc,f"{v['slug']}-coupon-code.html",fld+art+crl,robots=(NOIDX if (v['slug'] in EXS and v['slug'] not in INDEX_EX) else "index,follow,max-snippet:-1,max-image-preview:large"))
    h+=header()+f"""<main><div class="w">{cr}
<div style="display:flex;gap:14px;align-items:center;margin:16px 0 8px">{logo(v)}<h1 style="margin:0">{E(v['name'])} coupon code</h1></div>
<p class="prose"><b>Quick answer:</b> use <b>{E(v['code'])}</b> {('for '+str(v['pct'])+'% off') if v['pct'] else 'for a discount'} at {E(v['name'])}. {('It covers eligible products only.' if v['scope'].lower().startswith('eligible') else 'It is a sitewide code, so it applies to the whole cart.') if v['scope']!='Not confirmed' else 'Check the discount line in your cart after applying it.'} {E(v['lead'])}</p>
<div class="two"><div class="card"><div class="big">{(str(v['pct'])+'% off') if v['pct'] else 'Active code'}</div><p class="note">{E(v['scope']) if v['scope']!='Not confirmed' else 'Use at checkout'}</p>{codebox(v)}<p style="margin:12px 0 0">{deal(v)}</p></div>
<div class="card"><table><tbody>{'<tr><td>Ships from</td><td>'+E(v['ships'])+'</td></tr>' if v['ships']!='Not stated' else ''}{'<tr><td>Delivery quote</td><td>'+E(v['delivery'])+'</td></tr>' if v['delivery']!='Not stated' else ''}<tr><td>Testing lab</td><td>{E(v['lab'])}</td></tr><tr><td>COAs</td><td>{(('<a href="'+E(v['coa_url'])+'" target="_blank" rel="noopener nofollow">'+E(v['coas'])+'</a>') if v.get('coa_url') else E(v['coas']))}</td></tr>{'<tr><td>Catalogue</td><td>'+E(v['products'])+' products</td></tr>' if v['products']!='not stated' else ''}</tbody></table></div></div>
{('<h2>Why it is on the list</h2><div class="prose"><p>'+E(v['why'])+'</p></div>') if v['why'] else ''}
{grade_box(v)}
{vendor_depth(v) if v['slug'] in EXS else ''}
<div class="two"><div><h3>What stands out</h3><ul class="good">{''.join(f'<li>{E(x)}</li>' for x in v['good'])}</ul></div>
<div><h3>Check first</h3><ul class="watch">{''.join(f'<li>{E(x)}</li>' for x in v['watch'])}</ul></div></div>
<p class="note">Any prices we mention are what the vendor's site showed when we checked, and some may already include a store sale. They change often, so apply the code and confirm the total in your cart.</p>
<h2>Questions</h2>{''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)}
<h2>Other codes worth comparing</h2><div class="grid">{alt}</div>
<p class="note" style="margin-top:20px">For laboratory research use only. We earn a commission on some purchases through the links on this page.</p></div></main>"""+footer()
    write(f"{v['slug']}-coupon-code.html",h)
    if v['slug'] not in EXS or v['slug'] in INDEX_EX: pages.append((f"{v['slug']}-coupon-code.html",0.8 if v['slug'] not in EXS else 0.6))

# ---------- GUIDES ----------
from guides_content import G2
from guides_extra import X as _X, NEW as _NEW
for _g in G2:
    _e=_X.get(_g["slug"])
    if _e: _g["secs"]=_g["secs"]+_e["secs"]; _g["faq"]=_g["faq"]+_e["faq"]
G2.extend(_NEW)
_LINKS={"how-to-compare-peptide-prices-per-mg":["peptide-buying-glossary"],"how-to-read-a-peptide-coa":["how-to-verify-a-peptide-vendors-lab-claims","peptide-buying-glossary","peptide-purity-vs-net-peptide-content"],"how-peptide-coupon-codes-work":["referral-links-vs-coupon-codes"],"peptide-coupon-code-not-working":["referral-links-vs-coupon-codes"],"how-to-choose-a-reliable-peptide-vendor":["how-to-verify-a-peptide-vendors-lab-claims"],"what-research-use-only-means":["peptide-buying-glossary"]}
for _g in G2:
    for _r in _LINKS.get(_g["slug"],[]):
        if _r not in _g["related"] and len(_g["related"])<5: _g["related"].append(_r)
GT={g["slug"]:g for g in G2}
_A=re.compile(r'<a href="(/[a-z0-9\-\.]+)">(.*?)</a>')
def rich(s):
    o="";i=0
    for m in _A.finditer(s):
        o+=E(s[i:m.start()])+f'<a href="{m.group(1)}">{E(m.group(2))}</a>';i=m.end()
    return o+E(s[i:])
def blocks_html(bl):
    o=""
    for b in bl:
        if isinstance(b,str): o+=f"<p>{rich(b)}</p>"
        else: o+="<ul>"+"".join(f"<li>{rich(x)}</li>" for x in b)+"</ul>"
    return o
gcards=""
for g in G2:
    slug,title,desc=g["slug"],g["title"],g["desc"]
    cr,crl=crumbs([("Home","/"),("Guides","/guides.html"),(title.split(":")[0].split("(")[0].strip(),None)])
    art=jsonld({"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"author":{"@type":"Organization","name":BRAND,"url":url("about.html")},"publisher":{"@type":"Organization","name":BRAND},"mainEntityOfPage":url(slug+".html")})
    fq=jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faq"]]})
    h=head(f"{title} | {BRAND}",desc,slug+".html",art+fq+crl)+header()
    toc="".join(f'<li><a href="#s{i}">{E(hd)}</a></li>' for i,(hd,_) in enumerate(g["secs"]))
    h+=f"""<main><div class="w prose">{cr}<h1 style="margin-top:14px">{E(title)}</h1><p><b>Quick answer:</b> {E(g['quick'])}</p><nav aria-label="In this guide"><p class="note"><b>In this guide</b></p><ol>{toc}</ol></nav>"""
    for i,(hd,bl) in enumerate(g["secs"]): h+=f'<h2 id="s{i}">{E(hd)}</h2>'+blocks_html(bl)
    h+="<h2>Frequently asked questions</h2>"+"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in g["faq"])
    rel="".join(f'<li><a href="/{r}.html">{E(GT[r]["title"])}</a></li>' for r in g["related"])
    h+=f"""<h2>Keep reading</h2><ul>{rel}</ul><p class="note">For laboratory research use only. Not medical advice. Managed by {E(BRAND)}; see <a href="/how-we-check-vendors.html">how we check vendors</a>.</p><p><a class="btn" href="/coupons.html">See the coupon codes</a></p></div></main>"""+footer()
    write(slug+".html",h); pages.append((slug+".html",0.7))
    gcards+=f'<a class="card" style="text-decoration:none;color:inherit" href="/{slug}.html"><h3>{E(title)}</h3><p class="note">{E(desc)}</p></a>'
cr,crl=crumbs([("Home","/"),("Guides",None)])
h=head(f"Peptide Buying Guides | {BRAND}","Practical guides on comparing peptide prices per mg, reading certificates of analysis, HPLC vs mass spectrometry, coupon codes, shipping and choosing a vendor.","guides.html",crl)+header()
h+=f'<main><div class="w">{cr}<h1 style="margin-top:14px">Peptide buying guides</h1><p class="prose">Plain-English answers to the questions people ask before they buy research peptides: how to compare prices, how to read a certificate, how codes work and what to check in a vendor. No dosing or medical advice.</p><div class="grid">{gcards}</div></div></main>'+footer()
write("guides.html",h); pages.append(("guides.html",0.6))
G=[(g["slug"],g["title"],g["desc"],None,None) for g in G2]

# ---------- TRUST PAGES ----------
def simple(slug,title,desc,body):
    cr,crl=crumbs([("Home","/"),(title,None)])
    h=head(f"{title} | {BRAND}",desc,slug+".html",crl)+header()+f'<main><div class="w prose">{cr}<h1 style="margin-top:14px">{E(title)}</h1>{body}</div></main>'+footer()
    write(slug+".html",h); pages.append((slug+".html",0.4))

# ---------- GRADES LEADERBOARD ----------
sections="";itl=[];pos=0
for L,rng,lbl in _bands:
    vs=sorted([v for v in VALL if grade(v)[1]==L],key=_gkey)
    if not vs: continue
    cards="".join(_gcard(i+1,v) for i,v in enumerate(vs))
    sections+=f'<div class="bh"><span class="gr g{L}">{L}</span><b>{lbl}</b><span class="note">{rng} &middot; {len(vs)} vendor{"s" if len(vs)!=1 else ""}</span></div><div class="gcards">{cards}</div>'
    for v in vs:
        pos+=1;itl.append({"@type":"ListItem","position":pos,"name":v["name"],"url":url(f"{v['slug']}-coupon-code.html")})
GQA=[("What is the transparency grade?","A score out of 10 for how much a vendor documents about its testing and shipping: a named lab, published certificates, a delivery estimate, a stated shipping origin and clear code terms."),
 ("Is a high grade a guarantee of quality?","No. The grade measures documentation, not product quality or safety. A certificate only describes the lot it was run on, so read it and match the lot number."),
 ("Do discounts or commissions change the grade?","No. The score uses only the five documentation checks. Vendors with the same score are ordered by how many certificates they list, then by name."),
 ("Why did a vendor get a low grade?","Usually because we have not recorded a named lab, certificates or a delivery estimate for it. If you can show it publishes more, tell us on the contact page and we will update it.")]
gcr,gcrl=crumbs([("Home","/"),("Grades",None)])
gh=head("Peptide Vendor Transparency Grades, Ranked",f"A to D transparency grades for {len(VALL)} research-peptide vendors, based on named labs, published certificates, delivery details and clear code terms.","vendor-grades.html",jsonld({"@context":"https://schema.org","@type":"ItemList","name":"Peptide vendor transparency grades","itemListElement":itl[:50]})+jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in GQA]})+gcrl)+header()
gh+=f"""<main><div class="w">{gcr}<h1 style="margin-top:14px">Vendor transparency grades</h1>
<p class="prose"><b>Quick answer:</b> every vendor is scored out of 10 for how much it documents about testing and shipping, then placed in band A, B, C or D. Within a band, vendors are ordered by score, then by how many certificates they list. The grade is not a rating of product quality and is not affected by discounts or commissions.</p>
<div class="card" style="margin:14px 0"><b>How the 10 points are earned</b><table style="margin-top:8px"><tbody><tr><td>Names its testing lab</td><td>up to 3</td></tr><tr><td>Publishes certificates</td><td>up to 3</td></tr><tr><td>Gives a delivery estimate</td><td>2</td></tr><tr><td>States where it ships from</td><td>1</td></tr><tr><td>States what the code covers</td><td>1</td></tr></tbody></table><p class="note">Full method on <a href="/how-we-check-vendors.html#grade">how we check vendors</a>.</p></div>
{sections}
<h2>Questions</h2>{''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in GQA)}
<p class="note">For laboratory research use only. Not medical advice. Grades use the details we have recorded and can lag behind a vendor's latest changes.</p></div></main>"""+footer()
write("vendor-grades.html",gh); pages.append(("vendor-grades.html",0.8))

simple("about","About",f"About {BRAND}: an independent coupon directory for research-peptide vendors, how we choose vendors and how we make money.",
 f"<p><b>Quick answer:</b> {E(BRAND)} is an independent directory of coupon codes for research-peptide vendors. We list a code only with the facts we have found about the vendor: what the code covers, where it ships from, which lab tests its products and how its prices compare.</p>"
 "<h2>What we do</h2><p>We collect current coupon codes, check what each one applies to, and record the vendor details that help you decide: shipping origin and delivery estimates, the testing lab named, and the certificates listed. For products several vendors carry, we compare price per mg so you can see how a vendor sits against the middle of the market.</p>"
 "<h2>Who runs this site</h2><p>This site is managed by "+E(BRAND)+". We are not a laboratory and we do not sell peptides. We read vendor pages and the certificates they publish, take codes from the vendors' own partner programmes, and update an entry when we learn something has changed. We have not tested every code on a live order, so confirm the discount line at checkout.</p>"
 "<h2>How we choose vendors</h2><p>Our selection and checking steps are set out on the <a href=\"/how-we-check-vendors.html\">how we check vendors</a> page. In short, we look at whether the code works, what it covers, where the vendor ships from, whether it names a testing lab and publishes certificates, and how its prices compare.</p>"
 "<h2>How we make money</h2><p>We earn a commission when you buy through some links, marked as sponsored. It never changes the price you pay, and it does not decide which vendors we list or how we describe them. Details are on the <a href=\"/disclosure.html\">affiliate disclosure</a> page.</p>"
 "<h2>What we do not cover</h2><p>We do not give dosing, injection, reconstitution or results advice, and nothing here is medical advice. All products mentioned are sold for laboratory research use only. See our guide on <a href=\"/what-research-use-only-means.html\">what research use only means</a>.</p>"
 "<h2>Corrections</h2><p>If a code has stopped working or a detail is wrong, tell us through the <a href=\"/contact.html\">contact page</a> and we will check it.</p>")
simple("how-we-check-vendors","How We Check Vendors and Coupon Codes",f"How {BRAND} checks coupon codes, testing documents, shipping details and prices before listing a research-peptide vendor.",
 "<p><b>Quick answer:</b> For each vendor we check the coupon code and what it covers, the shipping origin and delivery estimate, the testing lab named and the certificates listed, and the prices of products several vendors carry. Where we cannot confirm something, we say so.</p>"
 "<h2>1. The coupon code</h2><p>We record the code, the percentage and whether it is sitewide or limited to eligible products. We take codes from the vendors' partner programmes and check what each one covers against the vendor's own page. We have not tested every code on a live order. Vendors control their codes and can change them at any time, so always confirm the discount line before you pay.</p>"
 "<h2>2. Testing documents</h2><p>We look for the lab a vendor names and the certificates of analysis it lists. We note the lab and the number of certificates when we find them. These details come from vendor pages and public summaries of them, so they can lag behind a vendor's latest changes. This is not a rating of quality: a certificate only describes the batch it was run on. Our guides on <a href=\"/how-to-read-a-peptide-coa.html\">reading a COA</a> and <a href=\"/hplc-vs-mass-spectrometry-peptide-testing.html\">HPLC vs mass spectrometry</a> explain what to look for.</p>"
 "<h2 id=\"grade\">Transparency grade</h2><p>Each vendor gets a grade from A to D that shows how much it documents, out of 10 points. It rewards a named testing lab (up to 3), published certificates (up to 3, with only 1 or 2 listed earning less), a delivery estimate (2), a stated shipping origin (1) and clear code terms (1). A is 9 to 10 points, B is 6 to 8, C is 4 to 5 and D is 0 to 3.</p><p>The grade measures transparency only. It says nothing about product quality or safety, and it is not affected by discount size or by whether we earn a commission. It uses the details we have recorded, so a vendor with missing information may score lower than it would with a fuller check. If you can show us a vendor documents more than we have recorded, tell us and we will update it.</p>"
 "<h2>3. Shipping</h2><p>We note where the vendor ships from and the delivery estimate it gives. Read the vendor's own terms for dispatch cutoffs, customs and fees. See our <a href=\"/peptide-shipping-times-and-customs.html\">shipping guide</a>.</p>"
 "<h2>4. Prices</h2><p>For widely sold compounds we record listed prices and convert them to price per mg, so you can compare vendors on one scale. Prices change often, so treat our figures as a starting point. The method is in our <a href=\"/how-to-compare-peptide-prices-per-mg.html\">price-per-mg guide</a>.</p>"
 "<h2>5. What we do not do</h2><p>We do not buy and test products ourselves, we do not guarantee any vendor, and we do not give dosing or medical advice. Everything listed is for laboratory research use only.</p>"
 "<h2>6. How vendors get listed</h2><p>A vendor appears on the site when it has an active code we can reference. Vendors where we have verified more details have their own full page. Others appear in the coupons table with the information we have, and we add detail as we confirm it. Being listed does not mean we endorse a vendor, and affiliate commissions do not change how we describe one. See our <a href=\"/disclosure.html\">affiliate disclosure</a>.</p>")
simple("disclosure","Affiliate Disclosure",f"How {BRAND} earns a commission from affiliate links, what that means for the price you pay and how it affects the vendors we list.",
 f"<p><b>Quick answer:</b> some links on {E(BRAND)} are affiliate links. If you buy through one, the vendor may pay us a commission. It does not change the price you pay.</p>"
 "<h2>How it works</h2><p>Links to vendors are marked as sponsored in the page code (rel=\"sponsored\"). When you click one and place an order, the vendor can tell the order came from this site and may pay us a share of the sale out of its own margin. You pay the same price as someone who went to the vendor directly.</p>"
 "<h2>What it does not change</h2><ul><li>It does not decide which vendors we list. We list vendors that have a code and enough public information to describe.</li><li>It does not change how we describe a vendor. If documentation is thin, we say so.</li><li>It does not make a code more or less likely to work. Vendors set their own codes and can change them at any time.</li></ul>"
 "<h2>Codes, prices and accuracy</h2><p>We collect codes and vendor details from the vendors' own programmes and pages, and we update entries when we learn something has changed. Prices and discounts are set by the vendors and can change without notice, so always confirm the discount line in your cart before you pay.</p>"
 "<h2>Research use only</h2><p>The products these vendors sell are for laboratory research use only. Nothing on this site is medical advice. See <a href=\"/what-research-use-only-means.html\">what research use only means</a>.</p>"
 "<h2>Questions</h2><p>If you have a question about this disclosure, use the <a href=\"/contact.html\">contact page</a>.</p>")
simple("privacy","Privacy Policy",f"How {BRAND} handles visitor data, cookies and the third-party affiliate links on this site.",
 "<p><b>Quick answer:</b> this site has no accounts, no forms and no sign-up. We do not ask for personal details, and we do not run advertising trackers.</p>"
 "<h2>What we collect</h2><p>We do not collect personal information through the pages themselves. Like any website, the hosting provider may keep standard server logs, such as IP address, browser type and the pages requested, for security and operation. We do not control those logs.</p>"
 "<h2>Cookies and analytics</h2><p>We do not currently set cookies of our own or run analytics. If we add privacy-friendly analytics later, we will update this page to say what is measured.</p>"
 "<h2>Third-party content</h2><p>The pages load fonts from Google Fonts, which means your browser contacts Google's servers to fetch them. Google's own privacy policy applies to that request.</p>"
 "<h2>Links to vendors</h2><p>When you click a link to a vendor, you leave this site. The vendor's own privacy policy applies from then on, and affiliate links may let the vendor set a cookie so it knows the visit came from us. We do not receive your name, email or payment details.</p>"
 "<h2>Your choices</h2><p>You can block cookies in your browser settings, and you can decline to click affiliate links by going to a vendor's website directly. If you have a privacy question, use the <a href=\"/contact.html\">contact page</a>.</p>")
simple("contact","Contact",f"How to report a coupon code that no longer works, correct a vendor detail or suggest a research-peptide vendor for {BRAND}.",
 "<p><b>Quick answer:</b> the quickest way to reach us is to open an issue on this site's <a href=\"https://github.com/peptidecouponclub/peptidecouponclub.github.io/issues\" rel=\"noopener\">GitHub page</a>. Use it to report a code that has stopped working, point out a mistake or suggest a vendor.</p>"
 "<h2>Useful things to include</h2><ul><li>For a broken code: the vendor name, the code, what was in your cart and the message the store showed.</li><li>For a correction: the page, what is wrong and a link to the vendor page that shows the right information.</li><li>For a vendor suggestion: the vendor's website and the coupon or partner programme it offers.</li></ul>"
 "<h2>What we cannot help with</h2><p>We are a coupon directory, not a store. We cannot track orders, process refunds or answer questions about a vendor's products, and we do not give dosing or medical advice. For anything about an order, contact the vendor directly.</p>")


# ---------- COMPARE / BEST / PRICES ----------
BYN={v["name"]:v for v in V}
def faq_ld(qa): return jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]})
def faq_html(qa): return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in qa)
def vlink(v): return f'<a href="/{v["slug"]}-coupon-code.html">{E(v["name"])}</a>' if v["detail"] else E(v["name"])
def art_ld(title,desc,path): return jsonld({"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND},"mainEntityOfPage":url(path)})

# compare
named=[v for v in V if not v["lab"].startswith(("Not","Not "))]
rows="".join(f"""<tr><td>{vlink(v)}</td><td>{E(v['ships'])}</td><td>{E(v['delivery'])}</td><td>{E(v['lab'])}</td><td>{v['pct']}%</td></tr>""" for v in VS)
qa=[("Which peptide vendor has the biggest discount code?",f"{VS[0]['name']} has the largest code on our list, {VS[0]['pct']}% off with {VS[0]['code']}."),
    ("Which vendors name their testing lab?","; ".join(f"{v['name']} ({v['lab']})" for v in named)+". Others describe independent testing without naming the lab."),
    ("Which vendor lists the most certificates of analysis?","MsAmino lists 25 certificates from Horizon Analytical, the highest count we have recorded. Some vendors publish a library or portal instead of a number."),
    ("Which vendors ship outside the United States?","Great Northern Peptides ships from Canada, Omega Peptides Australia from Australia, and PSPeptides lists the US, Canada, the EU, the UK and Australia as destinations.")]
t="Peptide Vendors Compared: Discounts, Shipping and Testing"
d="Side-by-side comparison of research-peptide vendors: discount code, shipping origin, delivery quote and named testing lab."
cr,crl=crumbs([("Home","/"),("Compare",None)])
h=head(f"{t} | {BRAND}",d,"peptide-vendors-compared.html",faq_ld(qa)+art_ld(t,d,"peptide-vendors-compared.html")+crl)+header()
h+=f"""<main><div class="w">{cr}<h1 style="margin-top:14px">Peptide vendors compared</h1>
<p class="prose"><b>Quick answer:</b> {E(qa[0][1])} For documentation, {E(qa[2][1])}</p>
<div class="scroll"><table><thead><tr><th>Vendor</th><th>Ships from</th><th>Delivery</th><th>Testing lab</th><th>Code</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Delivery is the vendor's own quote. "Not named" means the vendor describes independent testing but does not say which lab.</p>
<h2>Questions</h2>{faq_html(qa)}
<p style="margin-top:22px"><a class="btn" href="/coupons.html">See the coupon codes</a></p></div></main>"""+footer()
write("peptide-vendors-compared.html",h); pages.append(("peptide-vendors-compared.html",0.8))

# best
best=[("Biggest discount",f"{VS[0]['name']}",f"{VS[0]['pct']}% off with {VS[0]['code']}",VS[0]),
      ("Cheapest retatrutide 10 mg we tracked","Peptix USA","$4.42 per mg, against a $7.20 median across 7 vendors",BYN["Peptix USA"]),
      ("Cheapest IGF-1 LR3 1 mg we tracked","Amino Club","$35, against an $88.99 median across 10 vendors",BYN["Amino Club"]),
      ("Named lab and Australian stock","Omega Peptides Australia","Tested by Janoshik",BYN["Omega Peptides Australia"]),
      ("Shipping from inside Canada","Great Northern Peptides","Ships from within Canada",BYN["Great Northern Peptides"]),
      ("Ships to the most countries","PSPeptides","US, Canada, EU, UK and Australia are listed destinations",BYN["PSPeptides"])]
qa=[("What is the best peptide coupon code right now?",f"By size, {VS[0]['name']}: {VS[0]['pct']}% off with {VS[0]['code']}. The best code for you depends on what you buy, so check the product's price per mg as well."),
    ("Is a bigger discount always better?","No. A 25% code on a dearer vial can cost more per mg than a 10% code on a cheaper one. Compare the price after the code."),
    ("Do these codes work on every product?","Some are sitewide and some cover eligible products only. Each vendor page says what is known, and the cart's discount line is the final check.")]
t="Best Peptide Coupon Codes: Which Vendor Wins at What"
d="The best peptide coupon codes by category: biggest discount, cheapest tracked prices and best regional shipping."
cr,crl=crumbs([("Home","/"),("Best coupon codes",None)])
cards="".join(f"""<a class="card" style="text-decoration:none;color:inherit" href="/{x[3]['slug']}-coupon-code.html"><span class="tag">{E(x[0])}</span><h3 style="margin:.5em 0 .2em">{E(x[1])}</h3><p class="note" style="margin:0">{E(x[2])}</p></a>""" for x in best)
h=head(f"{t} | {BRAND}",d,"best-peptide-coupon-codes.html",faq_ld(qa)+art_ld(t,d,"best-peptide-coupon-codes.html")+crl)+header()
h+=f"""<main><div class="w">{cr}<h1 style="margin-top:14px">Best peptide coupon codes</h1>
<p class="prose"><b>Quick answer:</b> {E(qa[0][1])}</p><div class="grid" style="margin-top:20px">{cards}</div>
<p class="note">Price figures come from our own comparison of listed prices; confirm them in the cart.</p>
<h2>Questions</h2>{faq_html(qa)}<p style="margin-top:22px"><a class="btn" href="/coupons.html">See every code</a></p></div></main>"""+footer()
write("best-peptide-coupon-codes.html",h); pages.append(("best-peptide-coupon-codes.html",0.8))

# prices
P=[("Retatrutide 10 mg",[("Peptix USA",44.25,4.42),("Pure Amino",55.99,5.60),("PepVida Labs",79.20,7.92)],"7","$7.20"),
   ("Tesamorelin 10 mg",[("Peptix USA",46.50,4.65),("Pure Amino",55.99,5.60)],"7","$6.75"),
   ("IGF-1 LR3 1 mg",[("Amino Club",35.00,35.00),("PepVida Labs",68.00,68.00),("MsAmino",87.99,87.99)],"10","$88.99"),
   ("GLOW Blend 70 mg",[("Peptix USA",63.75,0.91),("MsAmino",87.99,1.26)],"18","$1.24")]
qa=[("How do I calculate peptide price per mg?","Divide the listed price by the milligrams in the vial. A 10 mg vial at $50 is $5.00 per mg."),
    ("Are these prices before or after the coupon code?","They already include each vendor's displayed discount, so do not subtract the code a second time unless the cart shows it."),
    ("Which vendor was cheapest for retatrutide 10 mg?","Peptix USA at $44.25, or $4.42 per mg, compared with a $7.20 per mg median across 7 vendors we compared.")]
t="Peptide Price Per mg: Vendor Comparison"
d="Price per mg for retatrutide, tesamorelin, IGF-1 LR3 and GLOW Blend across the vendors we list, with the market median for context."
cr,crl=crumbs([("Home","/"),("Prices",None)])
secs=""
for prod,rs,n,med in P:
    rr="".join(f"<tr><td>{vlink(BYN[a])}</td><td>${b:,.2f}</td><td>${c:,.2f}/mg</td></tr>" for a,b,c in sorted(rs,key=lambda x:x[2]))
    secs+=f"<h2>{E(prod)}</h2><div class='scroll'><table><thead><tr><th>Vendor</th><th>Listed price</th><th>Per mg</th></tr></thead><tbody>{rr}</tbody></table></div><p class='note'>Median across {n} vendors we compared: {med} per mg.</p>"
h=head(f"{t} | {BRAND}",d,"peptide-price-per-mg.html",faq_ld(qa)+art_ld(t,d,"peptide-price-per-mg.html")+crl)+header()
h+=f"""<main><div class="w">{cr}<h1 style="margin-top:14px">Peptide price per mg</h1>
<p class="prose"><b>Quick answer:</b> {E(qa[2][1])} Prices already include each vendor's displayed discount.</p>{secs}
<p class="note">Listed prices are from our latest check and change often. Confirm in the cart before you buy. Products are for laboratory research use only.</p>
<h2>Questions</h2>{faq_html(qa)}<p style="margin-top:22px"><a class="btn" href="/how-to-compare-peptide-prices-per-mg.html">How to do the sum yourself</a></p></div></main>"""+footer()
write("peptide-price-per-mg.html",h); pages.append(("peptide-price-per-mg.html",0.8))

# home FAQ block
# ---------- SITEMAP / ROBOTS / LLMS ----------
sm='<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{url(p)}</loc><priority>{pr}</priority></url>" for p,pr in pages)+"</urlset>"
write("sitemap.xml",sm)
write("favicon.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="32" height="32" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6b57"/><rect x="7" y="11.5" width="26" height="17" rx="3.2" fill="#fff"/><circle cx="7" cy="20" r="2.8" fill="#0f6b57"/><circle cx="33" cy="20" r="2.8" fill="#0f6b57"/><circle cx="15.8" cy="16.6" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><circle cx="24.2" cy="23.4" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><path d="M24.6 15.4 15.4 24.6" stroke="#f0c24b" stroke-width="2.2" stroke-linecap="round"/></svg>')
write("logo.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="256" height="256" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6b57"/><rect x="7" y="11.5" width="26" height="17" rx="3.2" fill="#fff"/><circle cx="7" cy="20" r="2.8" fill="#0f6b57"/><circle cx="33" cy="20" r="2.8" fill="#0f6b57"/><circle cx="15.8" cy="16.6" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><circle cx="24.2" cy="23.4" r="1.9" fill="none" stroke="#0f6b57" stroke-width="1.7"/><path d="M24.6 15.4 15.4 24.6" stroke="#f0c24b" stroke-width="2.2" stroke-linecap="round"/></svg>')
write("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {url('sitemap.xml')}\n")
llms=f"# {BRAND}\n> {TAGLINE}. Coupon codes for {len(VALL)} research-peptide vendors, with delivery, testing lab and price-per-mg notes. For laboratory research use only; no dosing or medical advice.\n\n## Coupon codes\n"
llms+="".join(f"- [{v['name']} coupon code]({url(v['slug']+'-coupon-code.html')}): {v['pct']}% off{(' ('+v['scope'].lower()+')') if v['scope']!='Not confirmed' else ''}\n" for v in VALL if (v['slug'] not in EXS or v['slug'] in INDEX_EX))
llms+="\n## Comparisons\n- [Vendors compared]("+url("peptide-vendors-compared.html")+"): shipping origin and lab side by side\n- [Best coupon codes]("+url("best-peptide-coupon-codes.html")+"): best code by category\n- [Price per mg]("+url("peptide-price-per-mg.html")+"): price per mg for retatrutide, tesamorelin, IGF-1 LR3 and GLOW Blend\n"
llms+="\n## Guides\n"+"".join(f"- [{t}]({url(s+'.html')}): {d}\n" for s,t,d,_,_ in G)
write("llms.txt",llms)
print(len(pages),"pages")
