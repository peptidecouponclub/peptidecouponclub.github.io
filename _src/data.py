# Brand + vendor data. Change BRAND/DOMAIN here and rebuild; nothing else needs editing.
BRAND = "Peptide Coupon Club"
SHORT = "PCC"
DOMAIN = "https://peptidecouponclub.github.io"
TAGLINE = "Verified research-peptide coupon codes, with the numbers behind them"
EMAIL = "hello@peptidecouponclub.com"      # placeholder

V = [
 dict(slug="ascension-peptides", name="Ascension Peptides", code="ALICEROSE", pct=50, scope="Sitewide",
  link="https://ascensionpeptides.com/ref/alice.roselen/?ref=ALICEROSE", ships="United States", delivery="2–5 days",
  lab="Kovera Labs", coas="13", products="about 17",
  lead="The biggest discount we list, and the prices underneath it are already low on blends.",
  good=["GLOW Blend 70 mg is the lowest price per mg of the 18 vendors we compared, at $0.79 before the code.",
        "Klow Stack 80 mg is $0.75 per mg, third-lowest of 24, where the middle of the market is $1.26.",
        "A named lab (Kovera Labs) and 13 listed certificates of analysis."],
  watch=["The range is narrow, so confirm your product is stocked before you plan around the 50%."],
  why="Half off a store that is already cheap on blends is the combination you rarely see. The catch is range: it is a focused shop, not a general one.",
  q=[("Does the Ascension Peptides code work on the whole cart?","It is listed as a sitewide code, so it should apply to everything in the cart. Check the discount line before you pay."),
     ("Where does Ascension Peptides ship from?","The United States, with a quoted delivery time of 2–5 days.")]),
 dict(slug="peptix-usa", name="Peptix USA", code="ALICEROS-WREW", pct=25, scope="Sitewide",
  link="https://peptixusa.com/?ref=aliceros-wrew", ships="United States", delivery="3–5 days",
  lab="ILS Labs and Freedom Diagnostics", coas="8", products="about 6",
  lead="A very small store with the lowest retatrutide and tesamorelin prices we found.",
  good=["Retatrutide 10 mg is $4.42 per mg, the cheapest of 7 vendors, against a $7.20 median.",
        "Tesamorelin 10 mg is $4.65 per mg, also lowest of 7.",
        "25% off sitewide, the second-largest discount here."],
  watch=["Only about six products, so it suits a shopper who wants exactly those items."],
  why="If retatrutide or tesamorelin is the whole shopping list, this is the first price to check. If you need anything else, you will probably end up elsewhere.",
  q=[("What does the Peptix USA code take off?","25% off the whole cart, according to the vendor."),
     ("Which labs does Peptix USA name?","ILS Labs and Freedom Diagnostics, with 8 reports covering 6 products listed on its certificates page.")]),
 dict(slug="amino-club", name="Amino Club", code="PEPGRADING", pct=20, scope="Sitewide",
  link="https://aminoclub.com/?utm_source=affiliate_marketing&code=PEPGRADING&ref=PEPGRADING", ships="United States", delivery="1–4 days",
  lab="ILS Labs", coas="173", products="about 20",
  lead="Standout pricing on IGF-1 LR3, backed by a large public certificate library.",
  good=["IGF-1 LR3 1 mg is $35, the lowest of 10 vendors (the middle is $88.99).",
        "BPC-157 + TB-500 10 mg works out at $5.20 per mg, lowest of 6.",
        "Quoted delivery of 1–4 days from the United States."],
  watch=["The certificate library is large, so search it for your exact product and lot before ordering."],
  why="Clear price leader on one compound, with a searchable library of lot-level lab reports from ILS Laboratories.",
  q=[("Can the Amino Club code be combined with other offers?","The vendor says it can, but test it in your cart because offers change."),
     ("How many lab reports does Amino Club publish?","Its certificates page lists 173 reports across 51 compounds, from ILS Laboratories. Match the lot number to your vial.")]),
 dict(slug="axis-peptide-labs", name="Axis Peptide Labs", code="PEPTIDEGRADING", pct=20, scope="Eligible products",
  link="https://axispeptidelabs.com/ref/PEPTIDEGRADING/?ref=PEPTIDEGRADING", ships="United States", delivery="2 days",
  lab="Freedom Diagnostics and Janoshik Analytical", coas="20", products="about 28",
  lead="A wide range, two named labs and some of the fastest shipping on the list.",
  good=["Lists survodutide at $124.80 for 10 mg, which few vendors carry.",
        "20 certificates across two named labs.",
        "A 2-day delivery quote from the United States."],
  watch=["The 20% applies to eligible products only, so check each item's price in the cart.",
         "Prices on the common blends sit just under the middle rather than at the bottom."],
  why="Pick it for range, testing detail and speed, not for the cheapest blend. The code only counts on items it covers.",
  q=[("Does the Axis Peptide Labs code apply to every product?","No. It is listed for eligible products, so confirm the discount on each line."),
     ("How fast does Axis Peptide Labs deliver?","It quotes 2 days, from the United States.")]),
 dict(slug="msamino", name="MsAmino", code="XAGSNK2G", pct=20, scope="Eligible products",
  link="https://msamino.com/?ref=XAGSNK2G", ships="United States", delivery="2–5 days",
  lab="Horizon Analytical", coas="25", products="about 30",
  lead="Big catalogue, 25 certificates, and prices that track the middle of the market.",
  good=["About 30 products, one of the widest ranges we follow.",
        "25 listed certificates from Horizon Analytical.",
        "Klow Stack 80 mg at $1.24 per mg and GLOW Blend 70 mg at $1.26, both close to the median."],
  watch=["It is rarely the cheapest on any single item, so compare before buying a specific compound."],
  why="A sensible default when you want choice and documentation more than a rock-bottom price.",
  q=[("What does the MsAmino code cover?","Eligible products. Check the discount line in the cart."),
     ("Which lab does MsAmino name?","Horizon Analytical, with 25 certificates listed.")]),
 dict(slug="nura-peptide", name="Nura Peptide", code="PEPTIDE20", pct=20, scope="Sitewide",
  link="https://nurapeptide.com/?ref=peptidepeptide-5b5c5a35", ships="Not listed", delivery="Contact vendor",
  lab="Not stated", coas="Published on its site", products="not counted",
  lead="A newer store with a 20% code on eligible products and a public COA page.",
  good=["20% off eligible products.",
        "Certificates of analysis are published at nurapeptide.com/coa, so you can read the report before ordering."],
  watch=["We have not recorded its prices, shipping origin or delivery time yet, so we cannot rank it on price."],
  why="Treat it as a store to check yourself: add your items, apply the code and look at the final price and the COA page.",
  q=[("Where are the Nura Peptide COAs?","On the vendor's own site at nurapeptide.com/coa."),
     ("Does the Nura code cover the whole cart?","It is listed for eligible products only, so some items may not qualify. Check the discount line in your cart.")]),
 dict(slug="pepvida-labs", name="PepVida Labs", code="PEPGRADING", pct=20, scope="Sitewide",
  link="https://pepvidalabs.com/aff/28/?ref=PEPGRADING", ships="United States", delivery="1–3 days",
  lab="Vanguard Laboratory", coas="Not stated", products="about 20",
  lead="One of the few vendors listing tirzepatide, with quick US delivery.",
  good=["Tirzepatide 12 mg is $79.20, or $6.60 per mg.",
        "IGF-1 LR3 1 mg at $68 is third-lowest of 10.",
        "A 1–3 day delivery quote from the United States."],
  watch=["Retatrutide 10 mg is $7.92 per mg, above the $7.20 median.",
         "It names Vanguard Laboratory but does not give a COA count."],
  why="Worth a look for tirzepatide or IGF-1 LR3. For retatrutide, Peptix USA and Pure Amino are cheaper.",
  q=[("What is the PepVida Labs code worth?","20% off sitewide, according to the vendor."),
     ("Does PepVida Labs publish COAs?","It names Vanguard Laboratory for testing but does not state how many certificates it lists.")]),
 dict(slug="pure-amino", name="Pure Amino", code="PEPTIDEGRADING", pct=20, scope="Eligible products",
  link="https://www.pureamino.com/?ref=PEPTIDEGRADING", ships="United States", delivery="Contact vendor",
  lab="ILS Laboratories", coas="11", products="about 10",
  lead="A short list priced low, and the natural second stop after Peptix USA for retatrutide.",
  good=["Retatrutide 10 mg is $5.60 per mg, second-lowest of 7.",
        "Tesamorelin 10 mg is $5.60 per mg, third of 7.",
        "11 certificates from ILS Laboratories."],
  watch=["No delivery time is quoted.", "The code covers eligible products only."],
  why="Good value on a few compounds. Ask about delivery before you order since none is quoted.",
  q=[("Does the Pure Amino code cover everything?","It is listed for eligible products, so check the cart."),
     ("How many certificates does Pure Amino list?","11, from ILS Laboratories.")]),
]

# ---- changes 1 Dec: remove two vendors, add eight ----
V = [v for v in V if v["slug"] not in ("ascension-peptides", "axis-peptide-labs", "nuvion-health")]
V += [
 dict(slug="great-northern-peptides", name="Great Northern Peptides", code="PEPGRADING", pct=10, scope="Not confirmed",
  link="https://greatnorthernpeptides.com/?coupon=PEPGRADING", ships="Canada", delivery="1–3 days",
  lab="Not named (says independent labs)", coas="COA archive on site", products="not stated",
  lead="A Canadian store that ships from inside Canada and keeps a public COA archive.",
  good=["Ships from within Canada, which helps if you want to avoid cross-border customs.",
        "Certificates sit in a COA archive on the site, and each vial label carries a COA number.",
        "Orders are processed within one business day."],
  watch=["No testing lab is named, only independent lab testing.",
         "Two pages quote slightly different delivery times (2–3 days and 1–3 business days)."],
  why="For Canadian buyers the home-country shipping is the draw. The 10% code is modest, so judge the store on shipping and paperwork.",
  q=[("Where does Great Northern Peptides ship from?","From within Canada, according to the vendor."),
     ("Does Great Northern Peptides publish COAs?","Yes, it links a COA archive and says each vial label carries a COA number. It does not name the lab.")],
  detail=True),
 dict(slug="pspeptides", name="PSPeptides", code="PEPTIDEGRADING", pct=10, scope="Not confirmed",
  link="https://pspeptides.com/?ref=peptidegrading-com", ships="California, United States", delivery="Same-day dispatch before 2 PM EST",
  lab="Not named (says independent labs, HPLC and MS)", coas="Library on site", products="not stated",
  lead="US-made stock that ships to several countries, with batch results on each product page.",
  good=["Ships from Temecula, California, and lists the US, Canada, the EU, the UK and Australia as destinations.",
        "Orders placed before 2 PM EST ship the same business day.",
        "Batch results are posted on each product page, with a certificate library on its Certifications page."],
  watch=["It says testing is by independent laboratories but does not name them.",
         "The code is listed at 10%; check the cart to see which items it covers."],
  why="Worth a look if you are outside the US and want a vendor that lists your country, or if same-day dispatch matters to you.",
  q=[("Where does PSPeptides ship from?","Temecula, California, and it lists the US, Canada, the EU, the UK and Australia."),
     ("How fast does PSPeptides dispatch?","Orders placed before 2 PM EST ship the same business day, according to the vendor.")],
  detail=True),
 dict(slug="eon-peptides", name="Eon Peptides", code="PEPTIDEGRADIN", pct=10, scope="Not confirmed",
  link="https://eonpeptides.com/?utm_source=affiliate_marketing&code=PEPTIDEGRADIN", ships="Not stated", delivery="Same-day dispatch before cutoff",
  lab="Not named (says ISO/IEC 17025 lab)", coas="COA library, per lot", products="about 31",
  lead="A lot-by-lot testing pitch: every lot has its own COA and a QR code on the vial.",
  good=["Each lot has its own certificate in a COA library, and every vial carries a QR code.",
        "Says lots are tested by an independent ISO/IEC 17025 laboratory.",
        "About 31 compounds, with a few uncommon ones such as Cartalax."],
  watch=["Shipping origin and delivery times are not stated on its home page.",
         "Retatrutide and tirzepatide are not listed, so it will not suit every shopping list.",
         "The lab is not named."],
  why="The per-lot COA approach is the reason to look at Eon. Check the shipping terms in the cart before you commit.",
  q=[("How does Eon Peptides document testing?","It says each lot has its own COA in a COA library and that vials carry a QR code linking to it."),
     ("Does Eon Peptides sell retatrutide?","Not on its home page. Check the catalogue for the compound you need.")],
  detail=True),
 dict(slug="omega-peptides-australia", name="Omega Peptides Australia", code="peptidegrading", pct=10, scope="Not confirmed",
  link="https://omegapeptidesaustralia.com/?ref=PEPTIDEGRADING", ships="Australia", delivery="1–3 business days (metro)",
  lab="Janoshik", coas="Published for every batch", products="40+",
  lead="Australian stock only, with Janoshik named as the testing lab.",
  good=["Ships from an Australian warehouse, with no overseas shipping.",
        "Names Janoshik as its independent lab and publishes COAs for each batch.",
        "Orders before 12 pm AEST dispatch the same day, and many metro orders arrive in 1–3 business days."],
  watch=["Australia only, so it is no use outside the country.",
         "The site gives two different product counts, 50+ and 40+."],
  why="The local-stock angle is what matters. For Australian buyers it avoids customs delays, and the named lab is a plus.",
  q=[("Does Omega Peptides Australia ship overseas?","No. The site says it ships from its Australian warehouse and does not ship overseas."),
     ("Which lab does Omega Peptides Australia use?","Janoshik, which the site describes as an independent third-party lab.")],
  detail=True),
 dict(slug="alpha-peptides", name="Alpha Peptides", code="PEPTIDEGRADING", pct=10, scope="Not confirmed",
  link="https://alpha-peptides.com/aff/893/", ships="East Coast, United States", delivery="Dispatch within 24 hours",
  lab="Not named (third-party COA per lot)", coas="Filed against every lot", products="not stated",
  lead="US-only, East Coast dispatch, with a stated 99% purity floor for every lot.",
  good=["Dispatches from an East Coast US facility within 24 hours, according to the site.",
        "Says a third-party COA is filed against every lot.",
        "States that any lot under 99.0% purity is rejected rather than sold."],
  watch=["US-only shipping.", "The testing lab is not named, and the site sits behind an age check."],
  why="A straightforward US option. The purity claim is the vendor's own, so check the COA for your lot.",
  q=[("Does Alpha Peptides ship outside the US?","The site says US-only."),
     ("What purity does Alpha Peptides say it requires?","It says any lot below 99.0% is rejected. Check the COA for your lot to confirm.")],
  detail=True),
 dict(slug="ez-peptides", name="EZ Peptides", code="peptidegrading", pct=10, scope="Not confirmed",
  link="https://ezpeptides.com/?ref=Peptidegrading", ships="United States", delivery="Not stated",
  lab="Not named (says independent labs)", coas="COA portal, by product", products="not stated",
  lead="Lyophilized in the USA, with a COA portal you can search by product.",
  good=["Says its peptides are lyophilized in the USA.",
        "A COA portal and a by-product COA lookup are linked from the site.",
        "Free shipping on orders over $200."],
  watch=["Testing labs are not named.", "No delivery time is quoted on the home page."],
  why="The COA portal makes it easy to check a report before you buy, which is the main reason to look at it.",
  q=[("Does EZ Peptides offer free shipping?","The site advertises free shipping on orders over $200."),
     ("Where can I find EZ Peptides COAs?","In its COA portal, which you can also browse by product.")],
  detail=True),
 dict(slug="pure-peptides-uk", name="Pure Peptides UK", code="PEPTIDEGRADING", pct=10, scope="Not confirmed",
  link="https://purepeptidesuk.com/partner/XbHslf7/", ships="United Kingdom", delivery="Not stated",
  lab="Not recorded", coas="Not recorded", products="not stated",
  lead="A UK-based store with free UK shipping over £50.",
  good=["Free shipping on UK orders over £50."], watch=["We have not recorded its testing or delivery details."],
  why="", q=[], detail=False),
 dict(slug="nuvion-health", name="Nuvion Health", code="PEPTIDEGRADING", pct=15, scope="Not confirmed",
  link="https://nuvion.health/ref/152/", ships="Not recorded", delivery="Not recorded",
  lab="Not recorded", coas="Not recorded", products="not stated",
  lead="A 15% code; we have not yet recorded its shipping or testing details.",
  good=[], watch=["We have not recorded its details yet."],
  why="", q=[], detail=False),
]
for _v in V: _v.setdefault("detail", True)
V = [v for v in V if v["slug"] != "nuvion-health"]


# ---- codes pasted by owner (table-only vendors; no referral link supplied yet) ----
T = [
 {
  "slug": "my-peptides",
  "name": "MY PEPTIDES",
  "code": "PEPTIDEGRADING",
  "pct": 20,
  "scope": "Eligible products"
 },
 {
  "slug": "apex-peptides-lab",
  "name": "Apex Peptides Lab",
  "code": "PEPTIDEGRADING",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "averix-labs",
  "name": "Averix Labs",
  "code": "PEPTIDEGRADING",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "evolve-peptides",
  "name": "Evolve Peptides",
  "code": "PEPTIDEGRADING",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "hlx-labs",
  "name": "HLX LABS",
  "code": "PEPTIDEGRADING",
  "pct": 15,
  "scope": "Sitewide"
 },
 {
  "slug": "purity-peptides",
  "name": "Purity Peptides",
  "code": "PEPGRADING",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "rejuven8-peptides",
  "name": "Rejuven8 Peptides",
  "code": "PEPTIDE15",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "sparta-labs",
  "name": "Sparta Labs",
  "code": "PEPTIDEGRADING",
  "pct": 15,
  "scope": "Eligible products"
 },
 {
  "slug": "trulab-peptides",
  "name": "Trulab Peptides",
  "code": "WELCOME15",
  "pct": 15,
  "scope": "Sitewide"
 },
 {
  "slug": "99-purity-peptides",
  "name": "99 Purity Peptides",
  "code": "ALICE10",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "alera-research",
  "name": "Alera Research",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "american-peptides",
  "name": "American Peptides",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "aminexa",
  "name": "AmiNexa",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "axon-chems",
  "name": "Axon Chems",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "bioinfinity",
  "name": "bioinfinity",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "biologix-labs",
  "name": "Biologix Labs",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "bionova-peptides",
  "name": "Bionova Peptides",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "blank-peptides",
  "name": "Blank Peptides",
  "code": "PEPTIDE10",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "blue-ridge-peptides",
  "name": "Blue Ridge Peptides",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "canada-peptide-supply",
  "name": "Canada Peptide Supply",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "crownwell-research",
  "name": "Crownwell Research",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "elevate-research-labs",
  "name": "Elevate Research Labs",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "elite-edge-biotech",
  "name": "Elite Edge Biotech",
  "code": "10PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "firstform-peptides",
  "name": "FirstForm Peptides",
  "code": "PGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "genpeptide",
  "name": "GenPeptide",
  "code": "ALICE",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "giga-compounds",
  "name": "Giga Compounds",
  "code": "WELCOME10",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "glow-peptides",
  "name": "Glow Peptides",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "idunpeptides",
  "name": "idunpeptides",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "ignite-peptides",
  "name": "Ignite Peptides",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "la-peptides",
  "name": "LA Peptides",
  "code": "ALICEROSELEN",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "lyra-vital",
  "name": "Lyra Vital",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "neurolabs-research",
  "name": "NeuroLabs Research",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "nupeps",
  "name": "NUPEPS",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "pepspan",
  "name": "Pepspan",
  "code": "GRADE10",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "peptide-confidential",
  "name": "Peptide Confidential",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "pepvida",
  "name": "Pepvida",
  "code": "ALICE",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "prime-pep-solutions",
  "name": "Prime Pep Solutions",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "prpeps",
  "name": "PRPEPS",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "pure-peptides",
  "name": "Pure Peptides",
  "code": "PEPTIDE1895",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "studzpeptides",
  "name": "StudzPeptides",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "synthesis-peptides",
  "name": "Synthesis Peptides",
  "code": "PEPGRADING",
  "pct": 0,
  "scope": "Sitewide"
 },
 {
  "slug": "the-peppen",
  "name": "The PepPen",
  "code": "PEPTIEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "trustedpeps",
  "name": "TrustedPeps",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "validated-peptides",
  "name": "Validated Peptides",
  "code": "PEPTIDEGRADINGM",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "vantage-aminos",
  "name": "Vantage Aminos",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "ventra-sciences",
  "name": "Ventra Sciences",
  "code": "PEPTIDEGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "vertex-labs",
  "name": "Vertex Labs",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Sitewide"
 },
 {
  "slug": "vitality-chems",
  "name": "Vitality Chems",
  "code": "PEPGRADING",
  "pct": 10,
  "scope": "Eligible products"
 },
 {
  "slug": "hospira-bacteriostatic-water",
  "name": "Hospira Bacteriostatic Water",
  "code": "PEPTIDEGRADING",
  "pct": 8,
  "scope": "Eligible products"
 },
 {
  "slug": "reta-one-labs",
  "name": "Reta One Labs",
  "code": "PEPGRADING",
  "pct": 5,
  "scope": "Sitewide"
 }
]

_UPD = {"Peptix USA": {"name": "Peptix USA", "code": "ALICEROS-WREW", "pct": 25, "scope": "Sitewide"}, "Amino Club": {"name": "Amino Club", "code": "PEPGRADING", "pct": 20, "scope": "Sitewide"}, "MsAmino": {"name": "MsAmino", "code": "SPJKPF2Q", "pct": 20, "scope": "Eligible products"}, "Nura Peptide": {"name": "Nura Peptide", "code": "PEPGRADING", "pct": 20, "scope": "Eligible products"}, "PepVida Labs": {"name": "PepVida Labs", "code": "PEPGRADING", "pct": 20, "scope": "Sitewide"}, "Pure Amino": {"name": "Pure Amino", "code": "PEPTIDEGRADING", "pct": 20, "scope": "Eligible products"}, "Eon Peptides": {"name": "Eon Peptides", "code": "PEPTIDEGRADIN", "pct": 10, "scope": "Eligible products"}, "Great Northern Peptides": {"name": "Great Northern Peptides", "code": "PEPGRADING", "pct": 10, "scope": "Eligible products"}, "Omega Peptides Australia": {"name": "Omega Peptides Australia", "code": "PEPTIDEGRADING", "pct": 10, "scope": "Eligible products"}}
for _v in V:
    _u=_UPD.get(_v['name'])
    if _u: _v['code']=_u['code']; _v['pct']=_u['pct']; _v['scope']=_u['scope']

_LINKS = {'apex-peptides-lab': 'https://apexpeptideslab.com/?coupon=PEPTIDEGRADING&ref=PEPTIDEGRADING', 'averix-labs': 'https://averixlabs.com/?utm_source=affiliate_marketing&code=PEPTIDEGRADING&ref=PEPTIDEGRADING', 'hlx-labs': 'https://hlxlabs.shop/?ref=peptidegrading', 'purity-peptides': 'https://99puritypeptides.com/ref/alice?ref=ALICE10', 'sparta-labs': 'https://spartalabs.net/us/store?aff=PEPTIDEGRADING&ref=PEPTIDEGRADING', 'trulab-peptides': 'https://trulabpeptides.com/?save=pepgrading1&ref=WELCOME15', '99-purity-peptides': 'https://99puritypeptides.com/ref/alice?ref=ALICE10', 'american-peptides': 'https://www.americanpeptides.us/pepgrading?ref=ALICE101091', 'aminexa': 'https://aminexa.net/r/peptidegrading?ref=PEPTIDEGRADING', 'bioinfinity': 'https://bioinfinity.co/?ref=alicerOZB6', 'biologix-labs': 'https://www.biologixlabsresearch.com/r/PEPTIDEGRADING?ref=PEPTIDEGRADING', 'bionova-peptides': 'https://bionovapeptides.com/?fpr=peptidegrading&ref=LASTNAME10', 'blue-ridge-peptides': 'https://blueridgepeptides.com/?coupon=pepgrading&ref=PEPGRADING', 'crownwell-research': 'https://crownwellresearch.com/afref/a169/?ref=PEPGRADING', 'elevate-research-labs': 'https://elevateresearchco.com/?ref=PEPTIDEGRADING', 'elite-edge-biotech': 'https://eliteedgebiotech.com/ref/77/?ref=10PEPGRADING', 'genpeptide': 'https://www.genpeptide.com/?ref=zyuddxqe', 'giga-compounds': 'https://gigacompounds.com/?ref=GC-XEE13', 'glow-peptides': 'https://glowpeptides.com/?ref=PEPTIDEGRADING', 'idunpeptides': 'https://idunpeptides.com/?ref=alice%40peptidegrading.com', 'ignite-peptides': 'https://ignitepeptides.com/ref/alice.roselen/?ref=PEPGRADING', 'la-peptides': 'https://lapeptides.net/?ref=PEPGRADING', 'neurolabs-research': 'https://neurolabsresearch.com/?ref=PEPTIDEGRADING', 'pepvida': 'https://pepvida.com/?ref=PEPGRADING', 'prime-pep-solutions': 'https://primepepsolutions.com/?ref=PEPGRADING', 'prpeps': 'https://prpeps.com/?ref=78&coupon=peptidegrading', 'pure-peptides': 'https://purepeptides.com/?ref=PEPTIDE1895', 'synthesis-peptides': 'https://synthesispeptides.co/?synthaff=PEPGRADING&ref=PEPGRADING', 'trustedpeps': 'https://trustedpeps.us/?aff=15&ref=PEPGRADING', 'ventra-sciences': 'https://ventrasciences.com/r/PEPTIDEGRADING?ref=PEPTIDEGRADING', 'reta-one-labs': 'https://retaonelabs.com/ref/t2aw5/?ref=PEPGRADING'}
for _t in T:
    _t['link']=_LINKS.get(_t['slug'])

_INFO = {
 "apex-peptides-lab": ("US shipping", "COA page", "/coas"),
 "averix-labs": ("Ships same day", "Lot COAs", "/coa/"),
 "hlx-labs": ("Ships same day", "Batch COAs · Freedom Diagnostics", "/coas/"),
 "purity-peptides": ("—", "Certificates", "/certificates"),
 "99-purity-peptides": ("—", "Certificates", "/certificates"),
 "trulab-peptides": ("Same day before 4 PM ET", "Lab testing page", "/lab-testing-service/"),
 "sparta-labs": ("—", "Lab results", "/us/lab-results"),
}
from urllib.parse import urlparse as _up
for _t in T:
    _i=_INFO.get(_t["slug"])
    if _i:
        _t["delivery"],_t["coas"]=_i[0],_i[1]
        _t["coa_url"]=(_up(_t["link"]).scheme+"://"+_up(_t["link"]).netloc+_i[2]) if _t.get("link") else None

# ---- COA facts (count, labs) gathered by the owner's data; None = library exists, count not listed ----
_COA = {
 "averix-labs":(35,"Shimadzu Lab Solutions, Horizon Analytical"),"99-purity-peptides":(30,"Eagle Analytical"),
 "vertex-labs":(28,"BT Labs"),"american-peptides":(26,"BIOVIRIDIAN"),"neurolabs-research":(22,"Kovera Labs"),
 "lyra-vital":(21,"Janoshik Analytical"),"pure-peptides":(20,"Kovera Labs"),"apex-peptides-lab":(19,"MZ BioLabs, BioRegen"),
 "glow-peptides":(18,"Freedom Diagnostics"),"prime-pep-solutions":(13,"ILS Labs, Kovera Labs"),"studzpeptides":(13,"Freedom Diagnostics"),
 "crownwell-research":(12,"Freedom Diagnostics"),"elevate-research-labs":(12,"ILS Laboratories"),"ventra-sciences":(10,"Freedom Diagnostics, Accumark Labs"),
 "bioinfinity":(8,"Verum Analytics"),"trulab-peptides":(8,"Third-party lab"),"hlx-labs":(7,"Janoshik Analytical, Freedom Diagnostics"),
 "idunpeptides":(7,"Kovera Labs"),"pepspan":(6,"Janoshik Analytical"),"synthesis-peptides":(6,"Freedom Diagnostics, Kovera Labs"),
 "bionova-peptides":(5,"Freedom Diagnostics"),"la-peptides":(5,"Freedom Diagnostics, BIOVIRIDIANS Analytical"),"giga-compounds":(4,"Janoshik Analytical"),
 "reta-one-labs":(4,"Kovera Labs"),"pepvida":(3,"Testides"),"purity-peptides":(2,"Horizon Analytical, Optiq Health Labs"),
 "biologix-labs":(3,"Third-party lab"),"vitality-chems":(1,"Vanguard Laboratory"),
 "alera-research":(None,"Janoshik Analytical"),"aminexa":(None,"Optiq Health Labs, Vanguard Laboratory"),"axon-chems":(None,"Freedom Diagnostics, Kovera Labs"),
 "blank-peptides":(None,"Horizon Analytical, Freedom Diagnostics"),"blue-ridge-peptides":(None,"Freedom Diagnostics, Kovera Labs"),
 "elite-edge-biotech":(None,"Janoshik Analytical"),"evolve-peptides":(None,"Janoshik Analytical"),"firstform-peptides":(None,"Freedom Diagnostics"),
 "genpeptide":(None,"Chromate, Freedom Diagnostics, Kovera Labs, Janoshik"),"ignite-peptides":(None,"Freedom Diagnostics, Janoshik, Kovera Labs"),
 "my-peptides":(None,"Third-party lab"),"nupeps":(None,"Janoshik Analytical"),"peptide-confidential":(None,"Janoshik Analytical"),
 "rejuven8-peptides":(None,"Freedom Diagnostics"),"sparta-labs":(None,"Third-party lab"),"the-peppen":(None,"Janoshik Analytical"),
 "trustedpeps":(None,"ILS Laboratories, Freedom Diagnostics"),"validated-peptides":(None,"Janoshik Analytical"),"vantage-aminos":(None,"PrymaLab Analytical (in-house)"),
 "prpeps":(None,""),"canada-peptide-supply":(0,""),"hospira-bacteriostatic-water":(0,"Janoshik Analytical"),
}
for _t in T:
    _c=_COA.get(_t["slug"])
    if _c:
        _n,_l=_c
        _t["labs"]=_l
        if _n and not _t.get("coa_url"): _t["coas"]=f"{_n} COAs"
        elif _n: _t["coas"]=f"{_n} COAs"
        elif _n is None: _t["coas"]="COA library"
        else: _t["coas"]="None listed"
for _v in V:
    if _v["lab"] and not _v["lab"].startswith("Not"): _v["labs"]=_v["lab"]

_L2 = {
 "my-peptides":"https://my-peptides.co.uk/ref/peptidegrading?coupon=PEPTIDEGRADING&ref=PEPTIDEGRADING",
 "evolve-peptides":"https://www.evolvepeptides.com/?ref=PEPTIDEGRADING",
 "rejuven8-peptides":"https://rejuven8peptides.com/?aff=94&ref=PEPTIDE15",
 "alera-research":"https://www.aleraresearch.com/sale/209/?ref=PEPTIDEGRADING",
 "axon-chems":"https://axonchems.com/aff/nEmKwBk?ref=PEPTIDEGRADING",
 "blank-peptides":"https://blankpeptides.com/?ref=peptide10",
 "canada-peptide-supply":"https://canadapeptidesupply.ca/?coupon=PEPGRADING&ref=PEPGRADING",
 "firstform-peptides":"https://firstformpeptides.com/?ref=PGRADING",
 "lyra-vital":"https://lyravital.com/?ref=pepgrading",
 "nupeps":"https://nupeps.com/shop?ref=PEPTIDEGRADING",
 "pepspan":"https://pepspan.com/en/?ref=GRADE10",
 "peptide-confidential":"https://peptideconfidential.com/?fpr=peptidegrading&ref=PEPGRADING",
 "studzpeptides":"https://www.studzpeptides.com/products?ref=PEPGRADING",
 "the-peppen":"https://thepeppen.com/?coupon=PEPTIEGRADING&ref=PEPTIEGRADING",
 "validated-peptides":"https://validatedpeptides.com/r/PEPTIDEGRADINGM?ref=PEPTIDEGRADINGM",
 "vantage-aminos":"https://vantageaminos.co/ref/peptidegrading/?ref=PEPTIDEGRADING",
 "vertex-labs":"https://vertexpeptideslab.org/?coupon=PEPGRADING&ref=PEPGRADING",
 "vitality-chems":"https://vitalitychems.com/?utm_source=peptidegrading&utm_medium=referral&ref=PEPGRADING",
 "hospira-bacteriostatic-water":"https://hospirabacteriostaticwater.com/?ref=PEPTIDEGRADING",
}
for _t in T:
    if not _t.get("link") and _t["slug"] in _L2: _t["link"]=_L2[_t["slug"]]

for _t in T:
    if _t["slug"]=="purity-peptides": _t["link"]="https://puritypeptidesllc.com/?utm_source=peptidegrading&utm_medium=referral&ref=PEPGRADING"

# ---- Facts re-checked on vendors' own sites (certificates / shipping pages) ----
_VER = {
 "my-peptides": dict(delivery="Same-day UK dispatch; about 3 working days", ships="United Kingdom"),
}
for _t in T:
    _x=_VER.get(_t["slug"])
    if _x: _t.update(_x)
