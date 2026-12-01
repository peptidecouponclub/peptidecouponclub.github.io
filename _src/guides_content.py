# Long-form guides. Each block is a paragraph (str) or a bullet list (list of str).
G2 = [
dict(slug="how-to-compare-peptide-prices-per-mg", title="How to Compare Peptide Prices Per mg (With Worked Examples)",
 desc="Compare research-peptide vendors fairly by price per mg after the coupon code, with worked examples, a checklist and the mistakes that skew the result.",
 quick="Divide the price you will actually pay (after the coupon code) by the total mg in the vial. The vendor with the lowest figure for the same product and vial size is the cheapest, before shipping.",
 secs=[
 ("Why vial price is the wrong number",[
  "The same compound is sold in 2 mg, 5 mg, 10 mg and 30 mg vials. A $40 vial and a $55 vial look easy to rank until you notice they hold different amounts. Price per mg removes that problem by putting every listing on one scale.",
  "It also stops a big headline discount from fooling you. A 25% code on an expensive vial can still cost more per mg than a 10% code on a cheap one."]),
 ("The 4-step method",[
  ["Pick one product and one purity claim, for example the same compound at the same stated purity. Blends and different compounds are not comparable.",
   "Note each vendor's listed price for the vial size you want and the total mg in that vial.",
   "Apply the coupon code. A sitewide code takes the full percentage off; an eligible-products code only applies if your item qualifies, so confirm it in the cart.",
   "Divide the discounted price by the total mg. That is your price per mg."],
  "Write the results in a small table. Sorting by price per mg takes seconds and shows the real order."]),
 ("Worked example 1: same size, different codes",[
  "Vendor A lists a 10 mg vial at $60 with a 20% code. The price after the code is $48, so the cost is $4.80 per mg.",
  "Vendor B lists the same 10 mg vial at $52 with a 10% code. After the code it is $46.80, or $4.68 per mg.",
  "Vendor B is cheaper even though its code is smaller, because its starting price is lower. This is the most common surprise when people compare only percentages."]),
 ("Worked example 2: different vial sizes",[
  "Vendor C sells 5 mg for $30 and 10 mg for $52. Per mg that is $6.00 and $5.20 before any code. The larger vial saves about 13% per mg.",
  "If a 15% code applies to both, the figures become $5.10 and $4.42 per mg. Bigger vials usually win on price per mg, so compare like-for-like sizes, not the cheapest sticker price."]),
 ("Costs that sit outside the price per mg",[
  ["Shipping fees and the free-shipping threshold. A vendor that ships free over $150 may be cheaper overall than a lower price per mg with $15 shipping on a small order.",
   "Minimum order values attached to a code.",
   "Currency. Vendors in Canada, the UK or Australia price in their own currency, so convert before comparing with a US vendor.",
   "Taxes, duties and import fees on cross-border orders."],
  "Add these to the order total, then compare the total per mg for the whole basket you actually plan to buy."]),
 ("Common mistakes",[
  ["Comparing a blend with a single compound.",
   "Ignoring that a code is limited to eligible products.",
   "Using a price you saw weeks ago. Prices and codes change, so recheck in the cart.",
   "Treating the cheapest result as the best. Price per mg says nothing about testing. Check which lab tests the product and whether the certificate matches your lot."]]),
 ("How we use this on the site",[
  "Our price-per-mg page lists the listed prices we have recorded for a few widely sold compounds, with a median across vendors so you can see which listings sit well below or above the middle. Treat it as a starting point and confirm the price in the cart before you buy."])],
 faq=[("What is price per mg?","It is the price you pay divided by the total milligrams in the vial. It lets you compare vials of different sizes on one scale."),
  ("Should I include the coupon code in the calculation?","Yes. Use the price after the code, because that is what you actually pay. Confirm the discount line in the cart."),
  ("Is the cheapest price per mg always the best choice?","No. It ignores testing, shipping and whether the code covers your items. Use it to shortlist, then check the lab and certificate."),
  ("Why do larger vials cost less per mg?","Vendors usually price larger vials lower per mg because packaging and handling costs are spread over more product."),
  ("How often should I recheck prices?","Before every order. Vendors change prices and codes without notice.")],
 related=["how-peptide-coupon-codes-work","how-to-read-a-peptide-coa","how-to-choose-a-reliable-peptide-vendor"]),

dict(slug="how-to-read-a-peptide-coa", title="How to Read a Peptide COA: A Practical Checklist",
 desc="A plain-English checklist for reading a peptide certificate of analysis: the lab, lot number, HPLC purity, mass spectrometry and the red flags to watch for.",
 quick="A certificate of analysis (COA) is a lab report for one batch. Check that it names an independent lab, matches your product and lot number, shows an HPLC purity percentage, and confirms identity by mass spectrometry.",
 secs=[
 ("What a COA is and is not",[
  "A COA is a document from a testing lab that reports what it measured in a sample from one batch. It is evidence about that batch on the day it was tested. It is not a guarantee about every vial the vendor ever sells, and it is not a safety endorsement.",
  "That is why the details on the page matter more than the PDF's existence. A vendor with 30 certificates is not automatically better than one with 5; what counts is whether each one is specific, readable and checkable."]),
 ("Step 1: Who tested it?",[
  "Look for the lab's name, address or contact details and any accreditation it claims. A report from an independent lab carries more weight than one the seller wrote itself.",
  "Some vendors name their lab on the product page, others only on the certificate. If no lab is named at all, treat the report as weak."]),
 ("Step 2: Does it match your product and lot?",[
  ["The compound name matches what you are buying.",
   "The stated amount per vial matches the label.",
   "A batch or lot number is present and matches the vial you receive.",
   "The sample details (date received, date reported) make sense."],
  "A report for a different batch tells you little about yours. If the lot number is missing, ask the vendor for the report that matches your lot."]),
 ("Step 3: The purity result",[
  "Purity is normally reported as a percentage from HPLC (high-performance liquid chromatography). The test separates the components of a sample and reports what share of the signal belongs to the main compound.",
  "A figure above 98% or 99% is common in vendor listings. Look for an actual chromatogram (the graph) rather than only a number, and be cautious of perfectly round results repeated on every report."]),
 ("Step 4: The identity result",[
  "Purity does not tell you that the main peak is the right molecule. Identity is usually confirmed by mass spectrometry, which measures molecular weight. The measured mass should be close to the expected mass for the compound.",
  "A report with HPLC but no mass spectrometry only answers half the question."]),
 ("Step 5: Check the supporting details",[
  ["Is the file a clear original or a cropped screenshot?",
   "Do the fonts, layout and numbers look consistent from top to bottom?",
   "Can you verify the report with the lab, for example through a report number or QR code?",
   "Is the test date reasonable for the batch?"]]),
 ("Red flags",[
  ["No lab named and no contact details.",
   "The same certificate reused for different compounds or lots.",
   "Purity figures that never vary, such as exactly 99.00% every time.",
   "A missing lot number or a report that cannot be matched to a product.",
   "Edited-looking images, uneven text or blurry logos."]]),
 ("What to do if something does not add up",[
  "Ask the vendor for the report that matches your lot and for the lab's contact details. A vendor that responds quickly with a clear, specific document is showing a good sign. If the answers are vague, that is useful information too."]),
 ("How we use COAs on this site",[
  "On each vendor page we show the testing lab and the number of certificates a vendor lists when we have found them. These counts come from published listings and can change, so use them as a prompt to check the vendor's own certificate page, not as a rating."])],
 faq=[("What does COA stand for?","Certificate of analysis. It is a lab report for a specific batch of product."),
  ("What is a good purity percentage on a peptide COA?","Vendors commonly report 98% to 99% or higher by HPLC. The figure matters less than whether it comes from an independent lab with a real chromatogram."),
  ("Is HPLC enough to confirm a peptide is what it says?","No. HPLC measures purity. Mass spectrometry confirms identity by molecular weight. A good report has both."),
  ("Can a COA be faked?","Yes, which is why checking the lab name, lot number and whether the lab can verify the report matters."),
  ("Does a COA mean the product is safe?","No. It describes the tested sample only. It is not a safety endorsement, and these products are for laboratory research use only.")],
 related=["hplc-vs-mass-spectrometry-peptide-testing","how-to-choose-a-reliable-peptide-vendor","what-research-use-only-means"]),

dict(slug="what-research-use-only-means", title="What 'Research Use Only' Means on Peptide Labels",
 desc="What the research use only (RUO) label means, what it does not mean, and how it relates to the vendors listed on this site.",
 quick="Research use only (RUO) means a product is sold for laboratory research and not for human or veterinary use, diagnosis or treatment. It is a statement about intended use, not a quality mark.",
 secs=[
 ("What the label means",[
  "RUO is a labeling category. A vendor using it is stating that the product is supplied for laboratory investigation and is not intended for consumption by people or animals. Buyers are expected to use it only in that setting.",
  "You will also see phrases such as 'for laboratory research use only' or 'not for human consumption' on product pages, vials and certificates."]),
 ("What it does not mean",[
  ["It does not mean a product is approved, tested for safety or suitable for any other use.",
   "It does not mean the vendor has met any pharmaceutical standard.",
   "It does not mean the purity or contents are verified. That is what testing documents are for.",
   "It is not a legal permission slip for any particular use."]]),
 ("Why vendors use it",[
  "Vendors that sell compounds for research describe them this way so buyers understand the intended use. A vendor that makes health claims about a research product is a red flag, because those claims contradict the label.",
  "Responsible vendors keep product pages factual: the compound name, size, purity claim and testing information."]),
 ("What you should expect to see on a vendor site",[
  ["A clear research-use-only statement near the product and at checkout.",
   "No claims about treating, curing or preventing any condition.",
   "Contact details, a returns or issues policy and shipping terms.",
   "Testing documents for the batch you are buying."]]),
 ("How we handle it",[
  "This site lists coupon codes and vendor facts only. We do not give dosing, injection, reconstitution or results advice, and nothing here is medical advice. Everything sold by the vendors we list is for laboratory research use only."]),
 ("If you are unsure",[
  "Rules about buying, importing and handling research compounds differ by country. If you have a question about what is allowed where you are, ask a qualified professional or the relevant authority. We cannot give legal advice."])],
 faq=[("What does RUO stand for?","Research use only. It means the product is supplied for laboratory research, not for human or veterinary use."),
  ("Is research use only the same as pharmaceutical grade?","No. RUO is about intended use. Pharmaceutical grade is a different standard with its own manufacturing and approval requirements."),
  ("Does RUO mean the product has been tested?","Not by itself. Look for batch-specific testing documents from a named lab."),
  ("Why do vendors say not for human consumption?","They are stating the intended use of the product and limiting how it should be used."),
  ("Do you give advice on using these products?","No. We do not give dosing, injection or results advice, and nothing on this site is medical advice.")],
 related=["how-to-read-a-peptide-coa","how-to-choose-a-reliable-peptide-vendor","how-peptide-coupon-codes-work"]),

dict(slug="how-peptide-coupon-codes-work", title="How Peptide Coupon Codes Work: Sitewide vs Eligible Products",
 desc="How research-peptide coupon codes work: sitewide vs eligible-product codes, referral links vs codes, stacking, and how to confirm a code applied.",
 quick="A peptide coupon code takes a percentage off your order at checkout. A sitewide code applies to the whole cart, while an eligible-products code only applies to items the vendor has marked as qualifying. Always confirm the discount line before you pay.",
 secs=[
 ("What a coupon code does",[
  "You type the code into a field at checkout, and the cart recalculates the total. The saving is usually a percentage, sometimes a fixed amount, and it is set by the vendor. Codes can change or expire without notice."]),
 ("Sitewide codes",[
  "A sitewide code is meant to apply to everything in the cart. If a vendor lists a 20% sitewide code, every eligible line should drop by 20% and the discount line should show the full amount.",
  "Even sitewide codes can have limits: a minimum order, exclusions for sale items or some product categories."]),
 ("Eligible-products codes",[
  "An eligible-products code applies only to items the vendor has marked as qualifying. Other items stay at full price, so a mixed cart saves less than the headline number.",
  "Check the product page or the cart: some stores show a badge or message on qualifying items, others only reveal it after you enter the code."]),
 ("Referral links and codes",[
  "Some vendors apply a discount automatically when you arrive through a referral link, and others need you to enter the code as well. Where both are given, using the link and typing the code is the safe option, then confirm the discount line shows.",
  "Referral links are how coupon sites like this one earn a commission at no extra cost to you. It never changes the price you pay."]),
 ("Stacking and first-order offers",[
  "Some stores let you combine a code with a sale, free-shipping offer or loyalty points. Others block it. Test in the cart rather than assuming.",
  "Some offers are for first orders only, with a smaller recurring discount afterwards. Read the terms attached to the offer."]),
 ("How to check that a code applied",[
  ["Add your items to the cart.",
   "Enter the code in the coupon field and apply it.",
   "Look for a discount line, and check that the total fell by the amount you expect.",
   "Compare the new total with the old one before you pay."]]),
 ("Why we list sitewide and eligible separately",[
  "Two codes that both say 20% can behave very differently. Our coupons table has an Offer column and filters so you can see which are sitewide and which cover eligible products only."])],
 faq=[("What is a sitewide coupon code?","A code that applies to the whole cart, subject to any minimum order or exclusions the vendor sets."),
  ("What does eligible products mean?","The code only reduces the price of items the vendor has marked as qualifying. Other items stay at full price."),
  ("Do I need to click the referral link and enter the code?","Where a vendor provides both, using the link and entering the code is safest. Then confirm the discount line."),
  ("Can I stack two coupon codes?","Only if the store allows it. Test in the cart, because offers change."),
  ("Do coupon sites change the price I pay?","No. Affiliate commissions are paid by the vendor and do not change your price.")],
 related=["peptide-coupon-code-not-working","how-to-compare-peptide-prices-per-mg","how-to-choose-a-reliable-peptide-vendor"]),

dict(slug="peptide-coupon-code-not-working", title="Peptide Coupon Code Not Working? 9 Fixes to Try",
 desc="If a peptide coupon code is not working at checkout, here are the 9 most common reasons and what to try before you contact the vendor.",
 quick="Most failed peptide coupon codes come down to a typo, an expired or changed offer, an eligible-products limit, a minimum order, or a cart that needs refreshing. Re-enter the code, check the cart items qualify, then contact the vendor.",
 secs=[
 ("1. Check for typos and case",["Copy the code instead of typing it. Some stores are case-sensitive, and similar-looking letters such as O and 0 or I and l are easy to mix up."]),
 ("2. Make sure the offer is still active",["Vendors change or end codes without notice. Look for a banner on the vendor's own site, and check whether a newer code is shown."]),
 ("3. Check that your items qualify",["If the code is for eligible products only, items outside that list stay at full price. A cart made up only of excluded items may reject the code altogether."]),
 ("4. Look for a minimum order",["Some codes need a minimum spend. Add an item or check the terms near the coupon field."]),
 ("5. Clear and re-add the code",["Remove the code, refresh the cart and apply it again. Stores sometimes cache the old total."]),
 ("6. Use the referral link first",["Some vendors only recognise a code when you arrive through the referral link. Open the link, add items again and re-enter the code."]),
 ("7. Check for conflicts with other offers",["A sale, automatic discount or free-shipping promotion can block a code. Remove other offers and test again."]),
 ("8. Try a different browser or clear cookies",["Ad blockers and stale cookies can break the coupon field. Test in a private window."]),
 ("9. Contact the vendor",["If everything above fails, send the vendor the code, your cart contents and a screenshot. A good vendor will confirm quickly whether the code is live."]),
 ("Tell us",["If a code on this site has stopped working, email us through the contact page so we can check and update it. We cannot guarantee any code, because vendors control them."])],
 faq=[("Why does my peptide coupon code say invalid?","Common causes are a typo, an expired or changed offer, items that do not qualify, or a minimum order that has not been met."),
  ("Why did the discount not change my total?","The code may apply only to eligible products, or your cart may need refreshing. Remove and re-enter it."),
  ("Do I need the referral link for the code to work?","Some vendors link the discount to the referral. Start from the link, then add items and enter the code."),
  ("Can two codes be used together?","Only if the vendor allows stacking. Try one code at a time."),
  ("Who should I contact if a code fails?","The vendor, since they control the code. You can also tell us so we can check it.")],
 related=["how-peptide-coupon-codes-work","how-to-compare-peptide-prices-per-mg","how-to-choose-a-reliable-peptide-vendor"]),

dict(slug="how-to-choose-a-reliable-peptide-vendor", title="How to Choose a Reliable Research Peptide Vendor: 10-Point Checklist",
 desc="A 10-point checklist for judging a research-peptide vendor: testing documents, named labs, transparent pricing, shipping, support and red flags.",
 quick="A reliable research-peptide vendor names its testing lab, publishes batch-specific certificates, states research-use-only clearly, shows transparent prices and shipping terms, and answers questions quickly. Use the 10 checks below to compare vendors.",
 secs=[
 ("The 10 checks",[
  ["Names its testing lab, rather than saying only 'independent testing'.",
   "Publishes certificates for specific batches, with lot numbers you can match.",
   "Shows both purity (HPLC) and identity (mass spectrometry) results.",
   "States research use only and makes no health claims.",
   "Lists clear prices, vial sizes and the total mg per vial.",
   "Explains shipping origin, dispatch time and delivery estimates.",
   "Has a visible returns or problem-resolution policy.",
   "Provides contact details and replies promptly.",
   "Shows a consistent, professional site with no copied or contradictory content.",
   "Has a track record: reviews on independent sites, not only testimonials on its own."]]),
 ("How to weigh them",[
  "Not every vendor will pass every check, so decide which ones matter most to you. For most buyers, named labs and batch-specific certificates come first, because they give you something you can verify. Shipping speed and price come next."]),
 ("Where price fits in",[
  "A very low price can be fine, and a high one does not prove quality. Compare price per mg after the code, then use the checks above to decide whether a cheaper vendor is worth it. Our price-per-mg guide shows the method."]),
 ("Red flags",[
  ["Health or treatment claims, or advice about using the product on people.",
   "No named lab and no certificates, or one certificate shown for every product.",
   "Prices far below the rest of the market with no explanation.",
   "No contact details, or only a form that never answers.",
   "Pressure tactics such as countdown timers on every page."]]),
 ("How we use this on the site",[
  "Each vendor page shows what we have found: the code and what it covers, shipping origin where known, the lab named and the number of certificates listed. Where we have not found something, we say so rather than guess."])],
 faq=[("What should I look for in a research peptide vendor?","A named independent lab, batch-specific certificates showing purity and identity, clear research-use-only wording, transparent prices and shipping terms, and responsive support."),
  ("Are reviews enough to trust a vendor?","Not alone. Look for reviews on independent sites and check the vendor's own testing documents."),
  ("Is the cheapest vendor the best choice?","Not necessarily. Compare price per mg, then check testing and shipping."),
  ("How can I tell if a certificate is real?","Check the lab name and contact details, match the lot number, and ask whether the lab can verify the report."),
  ("Do you endorse the vendors you list?","We list codes and facts we have found. Always check the vendor's current terms and documents yourself.")],
 related=["how-to-read-a-peptide-coa","hplc-vs-mass-spectrometry-peptide-testing","peptide-shipping-times-and-customs"]),

dict(slug="hplc-vs-mass-spectrometry-peptide-testing", title="HPLC vs Mass Spectrometry: What Each Peptide Test Tells You",
 desc="HPLC and mass spectrometry answer different questions on a peptide certificate of analysis. Learn what purity and identity results mean, and their limits.",
 quick="HPLC measures purity: how much of a sample is the main compound. Mass spectrometry confirms identity: whether the molecular weight matches what the label says. A good certificate of analysis shows both.",
 secs=[
 ("HPLC in plain English",[
  "High-performance liquid chromatography (HPLC) pushes a dissolved sample through a column. Different components travel at different speeds and show up as separate peaks on a chart called a chromatogram.",
  "Purity is the share of the total peak area that belongs to the main peak. A result of 99% means the main peak makes up about 99% of what the detector saw."]),
 ("What HPLC cannot tell you",[
  ["Whether the main peak is the right compound. Two different molecules can look alike on HPLC.",
   "How much peptide is actually in the vial by weight, which is a separate measurement.",
   "Anything that the detector does not see, such as some contaminants."]]),
 ("Mass spectrometry in plain English",[
  "Mass spectrometry (MS) measures the mass of the molecules in a sample. For a peptide, the lab compares the measured molecular weight with the expected one. A close match supports that the compound is what the label says.",
  "MS is an identity test. It is not designed to give a purity percentage on its own."]),
 ("Why you want both",[
  "HPLC says how clean the sample is. MS says what the main component is. Reading a report with only one is like checking a car's paint but not its engine number.",
  "Reports that show both, with the chromatogram and the mass spectrum, give you the most to check."]),
 ("Other tests you may see",[
  ["Net peptide content or quantity testing, which measures how much actual peptide is in the vial.",
   "Endotoxin testing, which looks for bacterial endotoxins.",
   "Residual solvents or heavy metals, usually only on pharmaceutical-grade material."],
  "Most vendor certificates cover HPLC and MS only. If a vendor lists extra tests, look for the lab's name and a lot number."]),
 ("Sample provenance",[
  "A lab can only report on the sample it received. If the vendor sends in a hand-picked vial, the result may not reflect what ships to you. Some buyers prefer vendors who say how samples are chosen, or who have independent buyers' tests."]),
 ("How to use this when you shop",[
  "When you open a certificate, look for the lab, lot number, HPLC purity with a chromatogram and an MS result with the measured mass. If any of those is missing, ask the vendor before you buy."])],
 faq=[("What is the difference between HPLC and mass spectrometry?","HPLC measures purity as a percentage. Mass spectrometry confirms the molecular weight, which supports identity."),
  ("Is 99% purity good?","It is a common vendor claim. It matters most when it comes from an independent lab with a real chromatogram and a matching lot."),
  ("Does HPLC prove a peptide is the right one?","No. You need an identity test such as mass spectrometry."),
  ("What is net peptide content?","The share of a vial's weight that is actual peptide, as opposed to salts or moisture. It is different from purity."),
  ("Do all COAs include both tests?","No. Check each certificate for both HPLC and MS results.")],
 related=["how-to-read-a-peptide-coa","how-to-choose-a-reliable-peptide-vendor","what-research-use-only-means"]),

dict(slug="peptide-shipping-times-and-customs", title="Peptide Shipping Times and Customs: What to Expect When You Order",
 desc="What affects research-peptide shipping times: dispatch vs delivery, origin country, free-shipping thresholds, tracking and cross-border duties.",
 quick="Shipping time has two parts: how fast the vendor dispatches your order and how long the carrier takes. Orders shipped inside your own country are usually quicker than cross-border orders, which can also face customs checks, fees and delays.",
 secs=[
 ("Dispatch time vs delivery time",[
  "Vendors often advertise same-day dispatch, which means the parcel leaves their facility the same day if you order before a cutoff. That is not the same as delivery. The carrier's transit time starts after dispatch.",
  "Check the cutoff time, which is often given in a specific time zone, and note that weekends and holidays are usually excluded."]),
 ("Where the vendor ships from matters",[
  "A vendor shipping from your own country normally delivers in a few days. A vendor shipping from another country adds international transit, and sometimes customs processing.",
  "On this site we note shipping origin where we have found it. Vendors in the US, Canada, the UK and Australia are all represented, and many ship abroad too."]),
 ("Free shipping and minimums",[
  "Many vendors offer free shipping above a threshold, such as $100 or $150. Check whether the threshold is measured before or after the coupon code, because a code can pull your total below the free-shipping line."]),
 ("Customs, duties and taxes",[
  "Cross-border parcels can be held, inspected or charged import duties and taxes. Who pays and how much depends on the countries involved and the carrier. Some vendors ship duty-paid, and others leave fees to the buyer.",
  "Rules about importing research compounds differ by country. We cannot give legal advice, so check the rules where you live."]),
 ("Tracking and what to do if a parcel is late",[
  ["Keep the tracking number and check it before contacting anyone.",
   "Allow extra time for cross-border parcels and busy periods.",
   "If the parcel is stuck, contact the vendor with your order number, then the carrier."]]),
 ("How shipping affects the real cost",[
  "Add shipping, duties and any currency conversion to the order total before comparing vendors. A low price per mg can be cancelled out by expensive shipping on a small order."]),
 ("Quick checklist before you order",[
  ["Where does it ship from, and what is the delivery estimate?",
   "What is the dispatch cutoff and what days does it exclude?",
   "Is there a free-shipping threshold, and does the code affect it?",
   "Who pays customs fees on cross-border orders?",
   "Is tracking included?"]])],
 faq=[("How long does peptide shipping take?","It depends on dispatch time and the carrier. Domestic orders often take a few days; international orders take longer and can face customs delays."),
  ("What does same-day dispatch mean?","The vendor sends the parcel the same day if you order before its cutoff. It is not same-day delivery."),
  ("Will I pay customs fees?","Cross-border orders can attract duties or taxes. Check the vendor's terms and your country's rules."),
  ("Does a coupon code affect free shipping?","It can. If the threshold is checked after the discount, a code may reduce your total below it."),
  ("Is it better to order from a vendor in my own country?","Often it is faster and avoids customs, but compare price, testing and stock as well.")],
 related=["how-to-choose-a-reliable-peptide-vendor","how-to-compare-peptide-prices-per-mg","peptide-coupon-code-not-working"]),
]
