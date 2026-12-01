# Extra original sections appended to the guides in guides_content.G2 (matched by slug).
# Format: slug -> dict(secs=[(h2,[para or list])], faq=[(q,a)])
# All numbers marked "illustrative" are made-up examples to show the arithmetic, not real prices.
X = {

"how-to-compare-peptide-prices-per-mg": dict(secs=[
 ("A third worked example: the code that looks smaller but wins",[
  "Illustrative numbers only. Vendor A lists a 10 mg vial at $90 and offers 25% off. Vendor B lists the same product at the same stated purity for $72 and offers 10% off.",
  ["Vendor A after the code: $90 x 0.75 = $67.50, so $6.75 per mg.",
   "Vendor B after the code: $72 x 0.90 = $64.80, so $6.48 per mg.",
   "Vendor B is about 4% cheaper per mg even though its code is less than half the size."],
  "The lesson is not that big codes are bad. It is that the code and the list price work together, and you only see the real result when you do the sum for the exact product you want."]),
 ("Rounding, minimums and the order-size trap",[
  "Many stores set a free-shipping threshold or a minimum order. If a vendor is cheaper per mg but you have to add a second product to reach free shipping, you may end up buying more than you wanted. Decide the basket first, then compare the whole basket, not just one item.",
  "Also watch for vials that list a nominal amount but price a different size as the default option. Always select the size in the drop-down before you read the price, because the page often loads with the cheapest or smallest option showing."]),
 ("Reading a price table without being misled",[
  ["Check the unit. A few stores quote per vial, some per mg and some per 'kit'. Convert everything to per mg yourself.",
   "Check the purity line. A listing that claims a lower purity is not the same product, even if the name matches.",
   "Check whether the price shown already includes the coupon. Some storefronts show a crossed-out price and a sale price; applying a code on top may or may not stack.",
   "Check the currency and whether tax or duties are added at checkout."],
  "If a number looks too good to be true, open the listing for that product and read the fine print before you celebrate."]),
 ("A simple spreadsheet you can build in five minutes",[
  "Make four columns: vendor, total mg in the vial, price after the code, and price per mg (the third column divided by the second). Add one row per vendor for the same product. Sort by the last column. Add a fifth column for shipping and a sixth for the total cost of the basket if you plan to buy more than one thing.",
  "Keep the sheet and refresh the prices before each order. Prices and codes move, so a table that is a month old is a guide, not a quote."]),
], faq=[
 ("Should I include shipping in price per mg?","Compare price per mg first to rank vendors for the same product, then add shipping and any duties to the basket total. Shipping does not scale with mg, so it belongs in the basket cost, not the per-mg figure."),
 ("Is the lowest price per mg always the best choice?","No. It is the cheapest for that listing. Testing documents, delivery time, support and how the vendor handles problems can matter more than a few cents per mg."),
]),

"how-to-read-a-peptide-coa": dict(secs=[
 ("A walk-through of a typical certificate, section by section",[
  "Certificates look different from lab to lab, but most follow the same order. Reading them in this order saves time.",
  ["Header: lab name, address or accreditation, report number and date of analysis.",
   "Sample block: product name, lot or batch number, and sometimes the sample's received date and condition.",
   "Method block: the technique used (for example reversed-phase HPLC) and sometimes the column, solvent and wavelength.",
   "Results block: a purity percentage and a chromatogram, plus any identity result such as a measured mass.",
   "Sign-off: the analyst's name or signature and a statement of what the report does and does not cover."],
  "If a block is missing, ask why. A certificate with only a purity number and nothing else is much harder to trust than one that shows the chromatogram and the method."]),
 ("What a chromatogram is telling you",[
  "A chromatogram is a graph of signal over time. A clean sample shows one tall peak for the main compound and small, low peaks for impurities. Purity is roughly the area of the main peak divided by the total area of all peaks.",
  "A few things to look for: a single dominant peak, a flat baseline, and peak labels that match the stated compound. If the chart is a screenshot with the axes cropped out, or if the printed purity does not look consistent with the chart, treat that as a reason to ask questions."]),
 ("Questions worth asking a vendor about its certificates",[
  ["Is the certificate for the same lot number that is printed on the vial I will receive?",
   "Was the sample tested by an independent lab, and can I see the lab's own page or contact details?",
   "Is every lot tested, or only some of them?",
   "Do you publish the full report or only a summary?"],
  "A vendor that answers plainly and quickly is showing you something useful. A vendor that avoids the question is showing you something too."]),
 ("Limits of what a certificate can prove",[
  "A certificate describes one sample from one lot on one day. It cannot show what happens to the product during storage and shipping. It cannot confirm that the vial you receive was filled from the tested batch unless the lot numbers match. And a purity figure says nothing about whether the product suits your purpose.",
  "That is why we describe testing on this site as documentation to read carefully, not as a guarantee of quality."]),
], faq=[
 ("What is the difference between a COA and a lab report?","A COA is the summary certificate; a lab report is the fuller raw output behind it. Many vendors publish only the summary. Ask whether the fuller report is available."),
 ("Can a certificate be faked?","Yes, any document can be altered. Independent labs often have a verification page or a contact where you can confirm a report number, which is why naming the lab matters."),
]),

"what-research-use-only-means": dict(secs=[
 ("How the label shows up in practice",[
  "On a vendor site you will usually see the phrase in three places: a banner or footer line, a checkbox at checkout where you confirm you understand the terms, and the product page itself. Some stores also require you to state that you are buying for laboratory use.",
  "Those statements are the vendor's terms. They are worth reading because they set out what the vendor will and will not support, including returns and liability."]),
 ("Why we keep this site strictly informational",[
  "This site compares prices, codes and documentation. It does not give instructions for using any product on people or animals, and it does not suggest outcomes. That boundary is deliberate: it keeps the content useful for people comparing vendors and avoids advice we are not qualified to give.",
  "If a question is about a person's health, the right place to take it is a qualified healthcare professional, not a coupon site."]),
 ("Questions to ask before you buy from any research-chemical vendor",[
  ["Does the vendor name its testing lab and show certificates?",
   "Are the terms of sale clear, including who bears responsibility once the order ships?",
   "Does the vendor state where it ships from and what it does about customs?",
   "Is there a real way to contact the company?"],
  "These questions are about vendor transparency. They are the same whether the label says research use only or anything else."]),
], faq=[
 ("Does research use only mean a product has been tested?","No. The label describes the intended use. Testing is a separate matter, shown by certificates from a lab."),
]),

"how-peptide-coupon-codes-work": dict(secs=[
 ("What happens at checkout, step by step",[
  ["You add products to the cart. The store calculates a subtotal from the listed prices.",
   "You enter the code. The store checks whether the code is valid, whether it has expired or been used up, and whether your cart meets its conditions.",
   "If it passes, the store subtracts the discount from the eligible part of the subtotal and shows it as a line item.",
   "Shipping and any taxes are added after, and they are usually not discounted."],
  "If no discount line appears, the code did not apply, whatever the page might say."]),
 ("Common conditions attached to codes",[
  ["Minimum spend: the cart must reach a set amount before the code works.",
   "Product exclusions: some items, such as already-reduced products or bundles, may be left out.",
   "First-order only: the code may be valid only on a first purchase or for new accounts.",
   "One use per customer or per device.",
   "Expiry or a usage cap: after a set date or number of uses the code stops working."],
  "Vendors rarely show every condition on the product page. The cart is where they appear."]),
 ("Why the same code appears on many sites",[
  "Codes that are tied to a partner programme are often shared across several coupon sites. That is normal. What differs is how well a site explains what each code covers and how often it checks that it still works. When you see the same code listed as a different percentage on two sites, trust the vendor's cart over either site."]),
 ("A short checklist before you enter a code",[
  ["Decide what is in your basket first.",
   "Open the vendor through the link on our page if you have one, then add items.",
   "Apply the code and look for a discount line.",
   "Compare the new total with the listed prices to be sure the discount is what you expected."]]),
], faq=[
 ("Why does a code work in my cart but not for a friend?","Conditions such as first-order-only, a per-customer limit or a minimum spend can differ between carts. The discount line in your own cart is the only reliable answer."),
]),

"peptide-coupon-code-not-working": dict(secs=[
 ("How to tell which problem you have",[
  "The error message is the quickest clue. Different messages point to different causes, so read it before trying fixes at random.",
  ["'Invalid code' or 'not found': a typo, a wrong letter case, or a code that no longer exists.",
   "'Not applicable to items in your cart': an exclusion. Check which products qualify.",
   "'Minimum not met': add items or reach the stated spend.",
   "'Already used' or 'limit reached': a first-order or one-per-customer rule, or a usage cap.",
   "No message at all and no discount line: often a stacking conflict or a browser problem."]]),
 ("When the code is simply gone",[
  "Vendors retire codes without notice. If the exact code fails and the store's own banner shows a different offer, the vendor has probably changed the programme. In that case there is nothing to fix on your side. You can message the vendor, or check back on our coupons page where we update entries when we learn of a change.",
  "If you believe a code on our site is wrong, tell us through the contact page. Corrections are the most useful thing a reader can send us."]),
 ("What not to do",[
  ["Do not try codes from random sites that you cannot trace back to the vendor.",
   "Do not share a payment card or account details with anyone claiming they can unlock a discount.",
   "Do not rely on a discount you have not seen in the cart before you pay."]]),
], faq=[
 ("Should I contact the vendor if a listed code fails?","Yes. A short message with the code, the products in your cart and a screenshot of the message usually gets a quick answer, and it helps the vendor spot a problem."),
]),

"how-to-choose-a-reliable-peptide-vendor": dict(secs=[
 ("A simple scoring sheet you can copy",[
  "Give each vendor a score from 0 to 2 on the checks below, then add them up. The point is not the total but forcing yourself to look at each item.",
  ["Names its testing lab: 0 = no, 1 = vaguely, 2 = clearly named.",
   "Publishes certificates for current lots: 0 = none, 1 = some, 2 = by lot.",
   "States shipping origin and delivery time: 0 = no, 1 = partly, 2 = clearly.",
   "Clear terms and contact details: 0 = none, 1 = a form only, 2 = email or address and clear terms.",
   "Pricing is transparent, with sizes and mg shown: 0 = unclear, 2 = clear.",
   "Answers a pre-sale question within a reasonable time: 0 = no reply, 2 = helpful reply."],
  "Do this for two or three shortlisted vendors, then use price per mg as the tie-breaker rather than the starting point."]),
 ("What a good pre-sale question looks like",[
  "Send a short, polite message before you order. Ask which lab tests the product, whether the certificate matches the lot you will receive, and how long delivery usually takes to your country. Look at how the vendor replies: speed matters less than clarity and whether the answer matches what the website says."]),
 ("Signs a vendor is more risk than it is worth",[
  ["No contact details beyond a chat widget.",
   "Certificates that show no lab name, or that look identical for different products.",
   "Prices far below every other vendor with no explanation.",
   "Pressure tactics such as countdown timers and 'only 2 left' on everything.",
   "Claims about health outcomes. A genuine research supplier does not make them."]]),
], faq=[
 ("How many vendors should I compare?","Two or three shortlisted vendors is enough. More than that and the differences tend to blur."),
]),

"hplc-vs-mass-spectrometry-peptide-testing": dict(secs=[
 ("An analogy that makes the difference clearer",[
  "Think of a sample as a crowd in a room. HPLC lines everyone up by how fast they walk and tells you how big the crowd is and how much of it is one kind of person. Mass spectrometry weighs each person and tells you who they are by weight. HPLC answers 'how pure', mass spectrometry answers 'is it the right compound'. You want both answers.",
  "The analogy is not perfect, but it explains why one result without the other leaves a gap."]),
 ("What the numbers on a report usually look like",[
  ["HPLC purity: a percentage, often expressed as area under the main peak.",
   "Mass result: a measured mass, sometimes shown next to the expected mass for the compound.",
   "A small difference between measured and expected mass is normal; the report should say what tolerance applies."],
  "If a report gives a mass but not the expected value, you cannot tell whether it matches. Ask for both numbers."]),
 ("Why two labs can report slightly different purity",[
  "Purity depends on the method: the column, the solvent, the detection wavelength and where the analyst draws the baseline. Two competent labs can differ by a point or two on the same sample. A difference of many points, or a different identity result, is a reason to ask questions.",
  "This is another reason to prefer vendors that name the lab and share the method."]),
 ("What to look for when you read both results together",[
  ["Is the main HPLC peak clearly separated from the others?",
   "Does the measured mass match the expected mass for the stated compound?",
   "Do the lot numbers on both results match each other and the vial?",
   "Is the same lab responsible for both, or are they from different places?"]]),
], faq=[
 ("Is one test enough?","One test answers one question. Purity alone does not confirm identity, and identity alone does not confirm purity. Having both from a named lab is the stronger documentation."),
]),

"peptide-shipping-times-and-customs": dict(secs=[
 ("How to estimate a realistic delivery window",[
  "Take the vendor's dispatch estimate, add the carrier's transit time for your route, then add a buffer for customs if the parcel crosses a border. A domestic parcel might take a few days. A cross-border parcel can take a week or more, and a delay of several days at customs is not unusual.",
  "If a vendor quotes 'same-day dispatch', that is about when the parcel leaves, not when it arrives. Read both numbers."]),
 ("Cross-border orders: what usually changes",[
  ["Duties or taxes may be charged on delivery by the carrier, not by the vendor.",
   "The parcel may be held while customs reviews paperwork.",
   "The declared contents and value on the label are set by the sender.",
   "Rules differ by country and change over time, so check your own country's current rules rather than relying on a forum post."],
  "We do not give legal advice. If you are unsure whether an import is allowed where you live, check with your customs authority."]),
 ("What to do when a parcel is late",[
  ["Check the tracking page and note the last scan.",
   "Wait the full window the vendor quoted, plus a couple of days.",
   "Message the vendor with your order number and the tracking number.",
   "Keep copies of the emails so you can refer to them."]]),
], faq=[
 ("Does the shipping origin affect price?","Often. A closer origin can mean faster delivery and fewer duties, but not always. Compare the total landed cost, not just the item price."),
]),
}

NEW = [
dict(slug="peptide-buying-glossary", title="Peptide Buying Glossary: Terms on Vendor Sites and COAs",
 desc="Plain-English definitions of the terms on research-peptide vendor pages and certificates: COA, lot, HPLC, purity, RUO, sitewide code and more.",
 quick="This glossary explains the words you will meet on vendor sites and test reports, so you can read a listing, a certificate or a coupon page without guessing. It is informational only and gives no usage advice.",
 secs=[
 ("Testing and documentation terms",[
  ["COA (certificate of analysis): a document from a lab describing what it found when it tested a sample.",
   "Lot or batch number: an identifier for one production run. A certificate should carry the same one as the vial.",
   "HPLC: a lab technique that separates a sample into its components and reports how much is the main compound.",
   "Mass spectrometry (MS): a technique that measures the mass of molecules, used to check that a compound is what it claims to be.",
   "Purity: the share of a sample that is the target compound, usually shown as a percentage.",
   "Chromatogram: the graph produced by HPLC, with peaks for each component.",
   "Independent lab: a laboratory that is not owned by the vendor, so its results are not self-reported.",
   "ISO/IEC 17025: a standard for testing laboratories. A lab may state it holds this accreditation; check the accreditor's own register if it matters to you."]]),
 ("Product and label terms",[
  ["Research use only (RUO): a label meaning the product is sold for laboratory research, not for use in people or animals.",
   "Vial size or nominal amount: the stated quantity in the vial, usually in mg.",
   "Price per mg: the price you pay divided by the mg in the vial. It is the fairest way to compare vendors.",
   "Blend or stack: a product containing more than one compound, which cannot be compared directly with a single-compound listing.",
   "SKU: the vendor's internal product code.",
   "Catalogue: the full list of products a vendor sells."]]),
 ("Coupon and shopping terms",[
  ["Sitewide code: a code that discounts the whole cart.",
   "Eligible-products code: a code that discounts only some products.",
   "Referral link: a link that tells the vendor a visitor came from a particular site, sometimes applying a code automatically.",
   "Affiliate commission: the payment a site earns when a visitor buys through its link.",
   "First-order offer: a discount that works only on a first purchase.",
   "Stacking: using more than one offer on a single order, which many stores block.",
   "Minimum spend: the cart total needed before a code works.",
   "Free-shipping threshold: the cart total above which shipping has no charge."]]),
 ("Shipping terms",[
  ["Dispatch time: how long the vendor takes to send the parcel.",
   "Delivery time: how long the parcel takes to arrive after dispatch.",
   "Duties and taxes: charges applied when a parcel crosses a border, often collected by the carrier.",
   "Tracking number: the code used to follow a parcel with the carrier."]]),
 ("Where to go next",[
  "If you are new to certificates, start with our <a href=\"/how-to-read-a-peptide-coa.html\">COA checklist</a>. If you are comparing offers, read <a href=\"/how-to-compare-peptide-prices-per-mg.html\">how to compare prices per mg</a>."]),
 ],
 faq=[("What is the single most useful term to understand?","Price per mg for shopping and COA for documentation. Between them they cover most of what you need to compare vendors."),
      ("Does this glossary give dosing or usage advice?","No. It only explains terms used on vendor and test pages. Nothing on this site is medical advice.")],
 related=["how-to-read-a-peptide-coa","how-to-compare-peptide-prices-per-mg","what-research-use-only-means"]),

dict(slug="referral-links-vs-coupon-codes", title="Referral Links vs Coupon Codes: What Is the Difference?",
 desc="How a referral link differs from a coupon code, why some discounts need both, and how to be sure the discount you expect is applied at checkout.",
 quick="A coupon code is text you type to get a discount. A referral link is a web address that tells the vendor where you came from, and some stores apply a discount automatically when you arrive through one. Many offers use both, so the safest method is to arrive through the link and still check the discount line.",
 secs=[
 ("Two different things that are often mixed up",[
  "A coupon code lives in the checkout. You type it or paste it, and the store checks it against its rules. A referral link lives in the browser. When you click it, the store records the visit, often in a cookie, and may attach an offer to your session.",
  "Because the two often travel together on a coupon page, people assume they are the same. They are not, and a failure in one does not always mean the other is broken."]),
 ("Why a discount can fail even when you used the code",[
  ["The referral cookie expired or was blocked by a privacy setting, so the store did not recognise the visit.",
   "You opened the vendor's site directly in a new tab after clicking the link, which can drop the session.",
   "The code was meant for a different cart (for example first order only)."],
  "The fix is usually to start again from the link in a clean tab and apply the code once the items are in the cart."]),
 ("How referral links affect what you pay",[
  "A referral link does not raise the price you pay. The vendor pays the site a commission out of its own margin. On this site, links to vendors are marked as sponsored, and the commission does not decide which vendors are listed or how they are described. Our <a href=\"/disclosure.html\">affiliate disclosure</a> explains it in full."]),
 ("A short checklist for every order",[
  ["Click the link from the page, in a fresh tab.",
   "Add your items to the cart.",
   "Apply the code if one is listed.",
   "Look for a discount line before you enter payment details.",
   "If there is no discount line, stop and check the code, the minimum spend and the item exclusions."]]),
 ],
 faq=[("Do I need both the link and the code?","Not always. Some offers need only the code and some work through the link alone. Use both unless the page says otherwise, and always check the discount line."),
      ("Does using a referral link cost me more?","No. The price you pay is the same. The vendor pays a commission from its own revenue.")],
 related=["how-peptide-coupon-codes-work","peptide-coupon-code-not-working","how-to-choose-a-reliable-peptide-vendor"]),

dict(slug="how-to-verify-a-peptide-vendors-lab-claims", title="How to Verify a Peptide Vendor's Lab Claims Before You Order",
 desc="A practical routine for checking a vendor's testing claims: finding the lab, matching lot numbers, asking for the full report and spotting weak documentation.",
 quick="Check four things: the lab is named, the certificate carries the lot number you will receive, the report shows both purity and identity results, and the lab can be reached independently of the vendor. If any of the four is missing, ask the vendor before you order.",
 secs=[
 ("Start with what the vendor says",[
  "Open the vendor's testing or COA page and write down exactly what it claims. Common claims are 'independent third-party testing', 'tested in an ISO-accredited lab' and 'purity above 99%'. Each is checkable, and each is only as good as the evidence behind it."]),
 ("Four checks that take about ten minutes",[
  ["Is the lab named? A claim of 'independent labs' without a name gives you nothing to verify.",
   "Does the lab exist independently? Search for the lab's own website and see whether it describes the services the vendor says it provides.",
   "Does the lot match? Compare the lot number on the certificate with the one shown on the product page or confirmed by the vendor.",
   "Are both purity and identity shown? A purity figure on its own is incomplete."]]),
 ("What to ask if you are not sure",[
  "Write a short message: 'Which lab tested the lot I am about to order, and can you confirm the lot number? Is the full report available?' A clear answer is a good sign. A vague or defensive answer is a sign to wait or choose a vendor that documents its testing more openly."]),
 ("What you cannot verify from outside",[
  "You cannot confirm that a vial was filled from the tested batch, how it was stored, or whether a lab sample was representative. You can only check that the documentation is specific, consistent and traceable. That is why we describe testing information on this site as something to read critically.",
  "See our guides on <a href=\"/how-to-read-a-peptide-coa.html\">reading a COA</a> and <a href=\"/hplc-vs-mass-spectrometry-peptide-testing.html\">HPLC vs mass spectrometry</a> for the details."]),
 ],
 faq=[("Can I check a COA with the lab directly?","Many labs publish a way to confirm a report number, or you can email them. If a lab has no contact route at all, treat that as a weak point."),
      ("Is a named lab enough?","It is a good start, but check that the lot number and results match what you will receive.")],
 related=["how-to-read-a-peptide-coa","hplc-vs-mass-spectrometry-peptide-testing","how-to-choose-a-reliable-peptide-vendor"]),
]

# ---- second pass, informed by what competing guides cover and where they are thin ----
X["how-to-read-a-peptide-coa"]["secs"] += [
 ("Tests you may see besides purity and mass",[
  "Some certificates go beyond the two core tests. None of these is required, and a vendor that lists fewer is not automatically worse, but it helps to know what each one is for.",
  ["Net peptide content: how much of the powder's weight is the peptide itself, as opposed to water and counter-ions. It is a different number from purity, and the two should not be confused.",
   "Amino acid analysis: breaks the peptide down and checks that the building blocks are present in the expected ratio.",
   "Endotoxin or sterility testing: checks for bacterial contamination markers. If a certificate includes it, look for the method and the limit it was held to.",
   "Heavy metals or residual solvents: a screen for leftovers from manufacturing, reported only by some labs."],
  "If a vendor lists one of these tests on a product page, ask whether it is part of the certificate for your lot, or a general claim about the brand."]),
 ("Certificate of analysis or certificate of conformance?",[
  "The two names sound alike but mean different things. A certificate of analysis reports measured results for a specific lot. A certificate of conformance only states that a product meets a specification, with no data behind it. If a document gives no numbers, no method and no chromatogram, treat it as the second kind, whatever the title says."]),
 ("Observed mass versus expected mass",[
  "Mass spectrometry reports the mass the instrument actually measured. A good certificate prints the expected mass for the stated compound next to it so you can see the gap. A small difference is normal, and the lab should say what tolerance it works to. A large gap, or a measured mass printed with no expected value, means you cannot confirm identity from the document alone."]),
]
X["how-to-read-a-peptide-coa"]["faq"] += [
 ("Is a higher purity number always better?","Not by itself. Purity describes the share of the sample that is the main compound, measured by one method. A 99% figure from a certificate with no mass result, no lot number or no named lab tells you less than a 97% figure that is fully documented."),
]
NEW.append(dict(slug="peptide-purity-vs-net-peptide-content", title="Peptide Purity vs Net Peptide Content: Why They Differ",
 desc="Purity and net peptide content sound similar but measure different things. Learn what each number means and why a high purity figure does not tell the whole story.",
 quick="Purity is the share of the peptide material that is the target compound. Net peptide content is the share of the powder's total weight that is peptide at all, with the rest being water and salts. A vial can be highly pure and still contain less peptide by weight than the label suggests, which is why both numbers matter.",
 secs=[
 ("Two numbers, two different questions",[
  "Imagine a sachet that holds a mix of peptide, residual water and salt left from manufacturing. Purity looks only at the peptide part and asks how much of it is the right molecule. Net peptide content looks at the whole sachet and asks how much of the weight is peptide.",
  "A report can therefore show 98% purity and still reflect a powder in which the peptide is, say, three quarters of the weight. The remainder is not necessarily a defect. It is how freeze-dried peptide powders usually are."]),
 ("Why this matters for price per mg",[
  "When you divide a vial price by the milligrams on the label, you are assuming the label means milligrams of peptide. If a vendor labels by total powder weight and another labels by peptide weight, their per-mg prices are not like for like.",
  "Most vendor pages do not state which basis they use. That is a fair question to ask, and a vendor that reports net peptide content on its certificates is giving you more to work with."]),
 ("How to read the numbers together",[
  ["Purity from HPLC: shows how clean the main peak is.",
   "Identity from mass spectrometry: shows the main peak is the right molecule.",
   "Net peptide content, where reported: shows how much of the weight is peptide.",
   "Lot number: ties all three to the vial you receive."],
  "If only a purity percentage is given, you have one of the four pieces. That is common, and it is a reason to be modest about what a single figure proves."]),
 ("What you can reasonably ask a vendor",[
  ["Is the vial labelled by peptide weight or total powder weight?",
   "Do your certificates report net peptide content?",
   "Which lab produced the figure, and which method did it use?"],
  "See our guides on <a href=\"/how-to-read-a-peptide-coa.html\">reading a COA</a> and <a href=\"/how-to-compare-peptide-prices-per-mg.html\">comparing prices per mg</a> for the wider picture."]),
 ],
 faq=[("Is net peptide content the same as purity?","No. Purity is the share of the peptide material that is the target compound. Net peptide content is the share of the whole powder, by weight, that is peptide."),
      ("Do all certificates report net peptide content?","No. Many show only HPLC purity and a mass result. If it matters to you, ask the vendor whether it is measured.")],
 related=["how-to-read-a-peptide-coa","hplc-vs-mass-spectrometry-peptide-testing","how-to-compare-peptide-prices-per-mg"]))
