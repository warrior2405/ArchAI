<!-- FILE 1: ArchAI_Research_Study_Map.docx -->

# ArchAI_Research_Study_Map.docx

**ArchAI**
**Master Research & Data Collection Study Map**
*4 parallel tracks · Sources · Scraping methods · DB targets · Priority order*

# Overview — The Four Research Tracks
Before writing a single line of code, ArchAI needs a rich, real-world database. This document is the master plan for collecting, cleaning, and structuring that data across four parallel tracks. Every track feeds a specific part of the ArchAI system.


| Track | What we collect | Feeds into ArchAI | Priority |
| --- | --- | --- | --- |
| A — Competitor UX Study | Features, user flows, onboarding patterns, pricing, gap analysis from Planner5D, Foyr Neo, HomeLane, NoBroker, AutoCAD web, SketchUp | Conversation flow design, dashboard UX, pricing strategy, pitch deck | FIRST — no scraping, pure manual study |
| B — Structural & IS Code Data | Column tables, beam tables, foundation specs, slab charts, staircase rules, BOQ rates, FSI rules per city, NBC room minimums | C++ structural engine, CountryStandards DB, BOQ engine | SECOND — mix of IS code PDFs, construction cost databases, government sources |
| C — Material & Product Catalogues | Paint shade codes + RGB + LRV (Asian Paints, Dulux, Berger, Nerolac), tiles (Kajaria, Somany), sanitary fittings (Jaquar, Hindware), kitchen fittings, flooring | materials_paint table (5,000+ shades), materials_flooring, materials_bathroom, etc. | THIRD — PDFs downloadable, some scraping possible |
| D — Real Project References | Real Indian residential building layouts, typical room sizes, typical budgets, regional style preferences | Training corpus for NLP extraction, BOQ rate calibration, room layout algorithm defaults | FOURTH — architecture blogs, real estate listings, contractor forums |



# Track A — Competitor UX Study
This track is pure manual research — no scraping. Sign up for free trials on every competitor, use them as a homeowner would, and document their features, flows, and gaps systematically.

## A.1 Competitor Target List

| Competitor | URL | Category | Free trial? | What to study |
| --- | --- | --- | --- | --- |
| Planner5D | planner5d.com | Consumer 2D/3D home design | Yes — free tier | Onboarding flow, how they collect home info, room library, furniture catalogue, 2D/3D switching, export options, pricing gates |
| Foyr Neo | foyr.com | Professional interior design | 14-day free trial | Onboarding, room input method, 3D rendering speed, material library structure, client presentation flow, pricing ($29-$99/month) |
| HomeLane | homelane.com | Premium interior design service (India) | No — quote-based | How they collect client brief online, what questions they ask, how they present designs, pricing communication |
| NoBroker | nobroker.in | Indian real estate platform | Yes — free | What property data they collect, floor plan display, how they handle design enquiries, their new 'design' features if any |
| 99acres / Housing.com | 99acres.com, housing.com | Indian property listings | Yes — free | How floor plans are displayed, what data is shown per listing, how they handle new construction enquiries |
| AutoCAD Web | web.autocad.com | Professional CAD — web version | 30-day trial | Interface for a first-time user, learning curve, what blocks/templates are available for Indian construction |
| SketchUp Free | sketchup.com | 3D modelling | Yes — free web version | How a non-architect experiences it, what happens when they try to design a home, library of Indian furniture |
| Magicplan | magicplan.app | Floor plan scanning app | Yes — free tier | How they capture room dimensions, what data they output, export format |
| RoomSketcher | roomsketcher.com | Floor plan + interior visualisation | Yes — free tier | Onboarding, how they handle Indian room sizes, furniture library, 2D/3D output quality |
| CivilLane / Buildofy | civil-specific Indian apps | Indian structural design tools | Yes | What Indian-specific structural features they have, how they handle IS codes, what contractors use them for |


## A.2 UX Study Framework — What to document for each competitor

| Dimension | Questions to answer | Where to document |
| --- | --- | --- |
| Onboarding flow | How many steps? What's the first question asked? Account required upfront or explore first? What language? Mobile or desktop first? | Study Map spreadsheet Tab: Competitors |
| Data collection method | Do they use a form, a chat, or drag-and-drop? How do they learn about the user's space? Do they ask for plot dimensions? | Study Map spreadsheet |
| Feature set | What can the user do? Draw rooms? Choose furniture? Generate drawings? Export? Share? What IS codes or standards are applied? | Feature matrix table |
| Content / material library | How many furniture items? How many materials? Are they Indian brands or generic? How are they organised? | Count and catalogue |
| Output quality | What does the output look like? Is it usable for a contractor? Is it IS-code compliant? Is it a real floor plan or just a visualisation? | Screenshot gallery |
| Pricing model | What's free vs paid? What are the gates? Monthly vs one-time? How is it communicated? | Pricing comparison table |
| Pain points / gaps | Where does the product fail for an Indian homeowner? What questions does it not ask? What IS codes does it not apply? | Gap analysis column |
| Mobile experience | Does it work well on a phone? Is there an app? This matters enormously for India. | Mobile UX notes |


## A.3 Scraping method for Track A

| METHOD — MANUAL STUDY (no scraping needed for Track A)<br>1. Sign up for free trial on each platform above.<br>2. Complete the full onboarding flow as a user named 'Raju' with a 12x18m plot in Ahmedabad.<br>3. Take screenshots of every screen in the onboarding and design flow.<br>4. Record a screen capture of the full session (30-60 min per competitor).<br>5. Fill in the competitor study spreadsheet (Track A template below).<br>6. Note every question the platform asks — compare against ArchAI's 107-question bank.<br>7. Note every feature — compare against ArchAI's 4-track output.<br>8. Identify the 3 biggest gaps for Indian homeowners on each platform. |
| --- |



# Track B — Structural & IS Code Data
This is the most critical data track. The C++ structural engine needs real IS code tables, design charts, BOQ rates, and FSI rules before it can produce correct output. Most of this data is publicly available from BIS (Bureau of Indian Standards) and government portals.

## B.1 IS Code Data Sources

| Data needed | Source | Format | Scraping method |
| --- | --- | --- | --- |
| IS 456:2000 — RCC design tables (slab L/d ratios, beam L/d, column sizing) | bis.gov.in — purchase IS 456 PDF. Also available via engineering college library portals. | PDF (purchased) or scanned | Manual extraction to structured CSV. Cross-check with Pillai's 'Design of RCC Structures' textbook tables. |
| IS 13920:2016 — Ductile detailing rules (column/beam min sizes, tie spacing) | BIS portal or engineering reference books | PDF | Manual extraction. Key tables only — 5-10 tables total. |
| IS 1904:2005 — Foundation sizing rules (SBC table, depth rules) | BIS portal | PDF | Manual extraction. SBC table by soil type is the key output. |
| IS 875 Part 1/2 — Dead load and live load tables | BIS portal or structural engineering textbooks | PDF/textbook | Manual extraction. Dead loads per material (kN/m3), live loads per room type (kN/m2). |
| IS 1893:2016 — Seismic zone map and design coefficients | bis.gov.in. Also: NDMA (ndma.gov.in) has seismic zone maps. | PDF + GIS data | Seismic zone per city: manual lookup and hardcode into CountryStandards DB. About 100 cities. |
| NBC 2016 Part 4 — Room minimum sizes, staircase rules, corridor widths | NBC available from BIS. Also construction textbooks. | PDF | Manual extraction. Key tables: Table 2 (room sizes), staircase dimensional rules. |
| IS 962 — Drawing standard symbols, title block | BIS portal | PDF | Manual extraction of symbol list and title block dimensions. |
| IS 1200 — Method of measurement (BOQ items) | BIS portal | PDF | Manual extraction of measurement rules per item type. About 30-40 relevant items for residential. |
| IS 3646 — Lighting lux levels per space | BIS portal or NBC Electrical Part | PDF | Manual extraction of recommended lux table (about 20 rows). |
| IS 1742 — Drainage pipe sizing tables | BIS portal | PDF | Manual extraction. Pipe diameter vs fixture unit table. |
| IS 2189 — Fire detection (detector spacing rules) | BIS portal | PDF | Manual extraction. Detector spacing table by room type. |


## B.2 BOQ Rate Data Sources

| Rate data needed | Source | Update frequency | Collection method |
| --- | --- | --- | --- |
| Construction cost per sqft by city (cement/steel/labour) | CPWD (Central Public Works Department) — cpwd.gov.in publishes Delhi Schedule of Rates (DSR). Gujarat PWD publishes Gujarat SOR. | Annual (April update) | Download Gujarat SOR PDF from https://r.pwd.gujarat.gov.in — extract rate tables. Key tables: civil works, masonry, concrete, plaster. |
| Current steel (TMT bar) price per MT by city | Steel manufacturers (SAIL, JSW, Tata Steel) publish dealer price lists. IndiaMART steel section has real-time pricing. | Weekly | Scrape IndiaMART steel TMT bar listings by city. Python + BeautifulSoup on indiamart.com/search.mp?ss=tmt+bar+ahmedabad |
| Cement price per bag (50kg) by city | Same as steel — manufacturer dealer lists. JK Cement, Ultratech, ACC, Ambuja all publish dealer prices. | Weekly | Manufacturer dealer portals or IndiaMART: indiamart.com/search.mp?ss=cement+bag+ahmedabad |
| Tile prices per sqft (Kajaria, Somany, RAK) | Kajaria: kajariaceramics.com/products (has price ranges). IndiaMART dealer listings. IBO.com has retail prices. | Monthly | IndiaMART scrape by product category + city. IBO.com product pages. |
| Labour rates (mason, helper, electrician, plumber) by city | CPWD DSR Labour Chapter. State PWD SOR. Also NoBroker/Urban Company service pricing as a proxy. | Annual | Gujarat SOR Labour chapter. Extract by trade category. |
| Paint prices per litre (Asian Paints, Dulux, Berger, Nerolac) | Brand websites have MRP. IndiaMART has dealer prices. Amazon/Flipkart have retail prices. | Monthly | Asian Paints: asianpaints.com (product pages have MRP). Amazon scrape for bulk pricing. |


## B.3 FSI and Setback Data by City

| City | FSI source | Setback source | Status for ArchAI DB |
| --- | --- | --- | --- |
| Ahmedabad (AUDA) | GDCR 2017 — auda.org.in. Published online as PDF. | GDCR 2017 Part B — road-width-based setback table | Already seeded in ArchAI DB (used in documentation). Verify and update. |
| Surat (SUDA) | Surat Development Plan FSI rules — suratmunicipal.org | Surat GDCR | Needs research and seeding |
| Vadodara (VUDA) | Vadodara Urban Development Authority — vuda.org.in | Vadodara GDCR | Needs research and seeding |
| Rajkot (RUDA) | Rajkot Development Plan | Rajkot GDCR | Needs research and seeding |
| Gandhinagar | GIFT City and GAUDA rules | Gandhinagar GDCR | Needs research and seeding |
| Mumbai (MCGM) | DCR 2034 — mcgm.gov.in. Complex — different FSI per zone. | Mumbai DCR setback rules | Needs research — most complex Indian jurisdiction |
| Bengaluru (BBMP) | BDA Master Plan 2031 | BBMP setback rules | Needs research and seeding |
| Chennai (CMDA) | CMDA Master Plan | Tamil Nadu DR | Needs research and seeding |
| Hyderabad (HMDA) | Hyderabad Metropolitan Master Plan | TS-bPASS rules | Needs research and seeding |
| Delhi (DDA) | MPD 2041 — dda.gov.in | Delhi Building Bye-laws | Needs research — significant complexity |


## B.4 Scraping methods for Track B

| METHOD 1 — PDF download and extraction (IS codes, SOR, GDCR)<br>Tool: Python with PyMuPDF (fitz) for PDF text extraction + tabula-py for table extraction.<br>Process:<br>1. Download IS code PDFs from BIS portal (most require purchase — Rs. 200-800 each).<br>Alternatively: IIT library portals and NPTEL often have IS code references freely.<br>2. Use tabula-py to extract tables: tabula.read_pdf('IS456.pdf', pages='all')<br>3. Clean extracted tables (merge split rows, fix column alignment) in pandas.<br>4. Export to CSV for DB seeding.<br>Install: pip install PyMuPDF tabula-py pandas |
| --- |



| METHOD 2 — IndiaMART pricing scrape (steel, cement, tiles, paint)<br>Tool: Python requests + BeautifulSoup. IndiaMART is scrapable (no JS rendering needed for listing pages).<br>Target URL pattern: https://www.indiamart.com/search.mp?ss={product}+{city}<br>- Example: https://www.indiamart.com/search.mp?ss=tmt+bar+ahmedabad<br>- Example: https://www.indiamart.com/search.mp?ss=cement+bag+surat<br>What to extract per listing: product name, brand, price (per kg/bag/sqft), seller city, date listed.<br>Rate: 1 request per second (polite scraping). No authentication required for listing pages.<br>Output: CSV with columns: product_category, brand, price_unit, price_inr, city, scraped_date<br>Frequency: Run monthly — prices change frequently.<br>Install: pip install requests beautifulsoup4 lxml |
| --- |



| METHOD 3 — Government SOR PDF download (Gujarat PWD)<br>Gujarat Schedule of Rates (SOR) is published annually by R&B Department, Government of Gujarat.<br>URL: https://r.pwd.gujarat.gov.in (look for SOR link in publications section)<br>Also try: https://roads.gujarat.gov.in<br>The SOR is a large PDF (300-500 pages). Key sections to extract:<br>- Chapter 2: Earth work (excavation rates per cubic metre)<br>- Chapter 3: Concrete work (PCC, RCC per cubic metre by grade)<br>- Chapter 4: Brickwork/Blockwork (per cubic metre)<br>- Chapter 5: Plaster (per square metre by thickness and type)<br>- Chapter 7: Flooring (per square metre by type)<br>- Chapter 14: Electrical (per point, per metre cable)<br>- Chapter 15: Plumbing (per running metre pipe, per fixture)<br>Use tabula-py on the relevant chapters. Cross-check rates against IndiaMART market prices. |
| --- |



# Track C — Material & Product Catalogue Collection
This track builds the material library DB that drives Track C (interior design). The goal is 5,000+ paint shades, 200+ tile options, 50+ sanitary fitting options, and 30+ door/window options — all with real brand names, shade codes, prices, and key attributes.

## C.1 Paint — Asian Paints (2,200 shades)

| Data point needed | Source | Scrapability | Method |
| --- | --- | --- | --- |
| Shade name + shade code | asianpaints.com/colour-catalogue.html — rendered via JavaScript | HARD — JS-rendered, needs Selenium or API | Use Selenium + headless Chrome to navigate the colour catalogue. Or: Check if asianpaints.com has an internal API (browser devtools Network tab) — many colour picker tools call /api/colours or similar. |
| RGB values per shade | Same page — colours are rendered as CSS rgb() values on the swatch elements | MEDIUM — extractable once page is rendered | Once Selenium renders the page, extract CSS background-color from each .swatch element. Parse rgb(r,g,b) to get RGB triplet. |
| LRV values | NOT published by Asian Paints directly. Must be calculated from RGB. | N/A — calculated | LRV = 0.2126 * (R/255)^2.2 + 0.7152 * (G/255)^2.2 + 0.0722 * (B/255)^2.2 * 100. Apply to each scraped RGB. |
| Finish type (matte/sheen/gloss) | Product page (e.g. Royale Matt, Royale Sheen) — shade is linked to product range | MEDIUM — product page parse | Shade code prefix or product range name maps to finish type. Manual mapping of product ranges to finish types (20-30 ranges). |
| Price per litre | asianpaints.com/products or Amazon/Flipkart listing | EASY — standard product page | Scrape Amazon product pages for Asian Paints SKUs. Extract Rs. price per litre from product description. |



| METHOD — Asian Paints colour scraper (Selenium)<br># Install: pip install selenium webdriver-manager<br>from selenium import webdriver<br>from selenium.webdriver.chrome.options import Options<br>from selenium.webdriver.common.by import By<br>import json, time<br>options = Options()<br>options.add_argument('--headless')<br>driver = webdriver.Chrome(options=options)<br>driver.get('https://www.asianpaints.com/colour-catalogue.html')<br>time.sleep(5)  # wait for JS to render swatches<br># Extract all colour swatches<br>swatches = driver.find_elements(By.CSS_SELECTOR, '.colour-swatch, .swatch-item')<br>colours = []<br>for swatch in swatches:<br>name = swatch.get_attribute('data-colour-name') or swatch.find_element(By.CSS_SELECTOR, '.colour-name').text<br>code = swatch.get_attribute('data-colour-code') or swatch.get_attribute('data-id')<br>bg = swatch.value_of_css_property('background-color')  # 'rgb(r, g, b)'<br>colours.append({'name': name, 'code': code, 'css_rgb': bg})<br># Parse RGB and calculate LRV<br>import re<br>def css_to_rgb(css): m=re.search(r'rgb((d+),s*(d+),s*(d+))',css); return (int(m.group(1)),int(m.group(2)),int(m.group(3))) if m else (0,0,0)<br>def calc_lrv(r,g,b): return round(0.2126*(r/255)**2.2 + 0.7152*(g/255)**2.2 + 0.0722*(b/255)**2.2, 3)*100<br>for c in colours:<br>r,g,b = css_to_rgb(c['css_rgb'])<br>c['r']=r; c['g']=g; c['b']=b; c['lrv']=calc_lrv(r,g,b)<br>with open('asian_paints_colours.json','w') as f: json.dump(colours, f, indent=2)<br># Note: If CSS selectors above don't match, inspect the page in Chrome DevTools<br># and update the selectors to match actual DOM structure. |
| --- |


## C.2 Paint — Dulux, Berger, Nerolac

| Brand | URL | Shade count | Method |
| --- | --- | --- | --- |
| Dulux (AkzoNobel) | dulux.in/colours | ~1,500 shades | Similar to Asian Paints — JS-rendered colour picker. Selenium + CSS selector. Also check AkzoNobel colour API — they have a global colour API used by their apps. |
| Berger Paints | bergerpaints.com/colour-shades | ~1,200 shades | JS-rendered. Selenium. Also try: bergerpaints.com API calls visible in DevTools — may return colour JSON directly. |
| Nerolac | nerolac.com/colours | ~800 shades | Similar approach. Also check for downloadable shade card PDFs — some brand pages have PDF shade cards that are easier to parse than scraping. |


## C.3 Tiles — Kajaria (4,000+ designs)

| Data needed | Source | Method |
| --- | --- | --- |
| Tile name + code | kajariaceramics.com/products — JSON API likely behind the product grid | Check Network tab in Chrome DevTools on the products page. Kajaria often uses a REST API (/api/products or GraphQL) that returns product JSON — much cleaner than HTML scraping. |
| Size (cm) | Same product API or HTML | Extract from product title or specifications div |
| Finish type (matt/gloss/polished/glazed) | Same source | Extract from product category or specifications |
| Price range per sqft | kajariaceramics.com or IBO.com or IndiaMART | IBO.com has retail prices per SKU — more reliable than manufacturer site |
| Image URL | Product page | Downloadable for training/reference |
| PDF catalogues | kajariaceramics.com/catalogues — DOWNLOADABLE PDFs listed | Direct PDF download — no scraping needed. 2025 catalogue downloadable. Use tabula-py to extract product tables from PDFs. |


## C.4 Sanitary Fittings — Jaquar, Hindware, Grohe

| Brand | URL | Key data to extract | Method |
| --- | --- | --- | --- |
| Jaquar | jaquar.com/en-in/collection | Product name, model code, category (WC/washbasin/shower/faucet), price range, style (contemporary/traditional/modern) | Jaquar website is JS-heavy. Selenium or check for product API. Also: Jaquar has a dealer portal — sometimes returns JSON product data. |
| Hindware | hindwarehomes.com | Same fields as Jaquar | Hindware website has cleaner HTML — BeautifulSoup may work directly. |
| Cera | cera-india.com | Same fields | Same as Hindware |
| Grohe (premium) | grohe.com/en_in | Product name, code, price INR, style | Grohe website tends to have structured product JSON embedded in page — check page source for JSON-LD or window.__data__ variables. |
| Amazon.in | amazon.in | Price per SKU for all brands (real-time) | Amazon product search API (unofficial) or scrape search results for 'Jaquar WC Amazon' etc. Price data is most reliable here. |


## C.5 Flooring — Somany, RAK, Orientbell

| Brand | Key data | Method |
| --- | --- | --- |
| Somany Ceramics | somanytiles.com — 3,000+ tiles. Name, code, size, finish, price. | Check for product API (Network tab). PDF catalogues downloadable from site. |
| RAK Ceramics (India) | rakceramics.com/in — premium tiles | Similar to Kajaria — check for API or downloadable catalogue |
| Orientbell | orientbell.com — mid-range tiles, large selection | Website has structured product pages — BeautifulSoup may work |
| Johnson Tiles | johnsontiles.com | Product pages + downloadable catalogues. PDF catalogue + scrape. |


## C.6 Catalogue download prioritisation

| PRIORITY ORDER for Track C data collection<br>Step 1 (do first — downloadable, no scraping):<br>- Download Kajaria 2025 catalogue PDF from kajariaceramics.com/catalogues<br>- Download Asian Paints shade card PDFs from asianpaints.com/resources/tools/catalogue-directory.html<br>- Download Gujarat PWD SOR PDF for BOQ rates<br>- Download IS codes from BIS portal (purchase IS 456, IS 1904, IS 13920 — Rs. 200-800 each)<br>Step 2 (after PDFs — structured scraping):<br>- IndiaMART price scraper for steel, cement, tiles, paint<br>- Amazon.in price scraper for sanitary fittings<br>- IBO.com for retail tile prices<br>Step 3 (JS-heavy, needs Selenium — do last):<br>- Asian Paints colour catalogue (Selenium + headless Chrome)<br>- Dulux/Berger/Nerolac colour catalogues<br>- Kajaria product grid (if API not found in DevTools)<br>- Jaquar product catalogue |
| --- |



# Track D — Real Project Reference Collection
Real Indian residential project data — actual room sizes, actual budgets, actual construction costs, regional style preferences — calibrates ArchAI's defaults and advisory content. This data makes the output feel real rather than theoretical.

## D.1 Sources for Real Project Data

| Source | URL | What to collect | Scraping method |
| --- | --- | --- | --- |
| 99acres floor plans | 99acres.com/new-projects | Floor plan images for newly launched projects. Room counts, BHK types, carpet area, price per sqft. | 99acres project listing pages are standard HTML — BeautifulSoup. Target: /new-projects?city=ahmedabad&category=residential |
| Housing.com floor plans | housing.com | Same as 99acres | Similar scraping approach |
| MagicBricks | magicbricks.com | New project floor plans, price per sqft, amenity list | HTML scraping with BeautifulSoup |
| NoBroker project listings | nobroker.in | Construction-phase project listings often have floor plans | HTML scraping |
| Urban Ladder / Livspace project galleries | urbanladder.com, livspace.com | Real completed interior projects with room photos, style labels, city, budget ranges | Selenium for JS-heavy galleries. Extract: city, room type, style described, visible material choices |
| Architecture blogs (India) | archello.com/country/india, architecturelive.in | Published residential project images and descriptions. Room areas, construction details, material choices. | BeautifulSoup on article pages. Extract: project name, city, BHK, area sqm, architect notes, images |
| Housing finance EMI calculators | HDFC, SBI, LIC Housing | Typical home loan amounts by city — proxy for construction budget distribution | Manual research — note typical loan amounts for 2BHK, 3BHK, 4BHK in Gujarat cities |
| Contractor forums / WhatsApp groups | Justdial contractor listings, local Facebook groups | Typical per-sqft construction cost quotes by contractors in Ahmedabad | Manual: get 10 contractor quotes for a standard 3BHK G+1 in Ahmedabad |


## D.2 What to extract from real estate listings

| Data point | Why it matters for ArchAI | Target count |
| --- | --- | --- |
| BHK count + carpet area (sqm) | Calibrate room size defaults per BHK type in the Track A room layout algorithm | 200 listings per city |
| Price per sqft (construction stage) | BOQ rate calibration — validates CountryStandards BOQ rates | 100 listings per city |
| Floor count distribution (G+0, G+1, G+2) | What floor counts are typical for different plot sizes — informs Track A defaults | 100 listings per city |
| Common room combinations (pooja room? study? utility?) | Calibrates which special rooms are common per BHK type — adjusts question bank defaults | 100 listings |
| Style labels used in listing descriptions | Maps Indian real estate style vocabulary to ArchAI's style archetypes | All listings — text mining |
| Locality-level FSI in practice | Verify theoretical FSI against actual built FAR in listings | 50 listings per city |



# Tool Recommendations — Final Decision
Based on what each source provides, here is the recommended tool stack. The key principle: use the simplest tool that works. BeautifulSoup for simple HTML, Selenium only when JS rendering is required, direct PDF download wherever possible.


| Tool | Use case | Install | When to use |
| --- | --- | --- | --- |
| requests + BeautifulSoup | HTML pages without JavaScript rendering — IndiaMART, 99acres listing pages, Hindware, Orientbell | pip install requests beautifulsoup4 lxml | Default first choice for any URL. Try this first before Selenium. |
| Selenium + headless Chrome | JavaScript-rendered pages — Asian Paints colour catalogue, Kajaria product grid, Foyr Neo if needed | pip install selenium webdriver-manager. Chrome browser installed. | Only when BeautifulSoup shows an empty page or JavaScript errors. 2-5x slower than requests. |
| tabula-py + PyMuPDF | PDF extraction — IS codes, Gujarat SOR, Kajaria catalogues, shade card PDFs | pip install tabula-py PyMuPDF pandas | Any time you have a downloaded PDF with tables inside. |
| pandas | Data cleaning, deduplication, CSV output for DB seeding | pip install pandas | Always — use pandas to clean and structure all scraped data before writing to CSV. |
| Playwright (alternative to Selenium) | Faster and more reliable than Selenium for complex JS pages | pip install playwright && playwright install | Consider over Selenium if Selenium has stability issues. Better async support. |
| Chrome DevTools (manual) | Find hidden APIs — many websites load colour/product data from JSON APIs that are easier to call directly than scraping HTML | No install — built into Chrome | Always check Network tab before writing a scraper. If you find /api/colours?brand=asian-paints returning clean JSON, that is better than any scraper. |



# Database Target — What Each Track Populates

| PostgreSQL table | Populated by track | Target row count | Key fields |
| --- | --- | --- | --- |
| materials_paint | Track C — paint scraping | 5,000+ rows (2,200 Asian Paints + 1,500 Dulux + 1,300 others) | brand, shade_name, shade_code, rgb_r, rgb_g, rgb_b, lrv, finish_type, price_litre_inr |
| materials_flooring | Track C — tile scraping | 500+ rows | brand, product_name, product_code, size_cm, finish_type, price_sqft_min, price_sqft_max, climate_suitability, maintenance_level |
| materials_bathroom | Track C — fitting scraping | 200+ rows | brand, product_name, model_code, category, price_inr, style, water_rating |
| materials_countertop | Track C — manual + scraping | 50+ rows | type (granite/quartz/marble), brand, colour_family, heat_resistance, stain_resistance, price_sqft |
| standards_boq_rates | Track B — Gujarat SOR + IndiaMART | 200+ rows (one per item per city) | item_code, item_description, unit, rate_inr, city, valid_from, source |
| standards_cities | Track B — government sources + manual | 50+ rows (cities) | city_name, state, jurisdiction, fsi_base, front_setback_m, side_setback_m, rear_setback_m, seismic_zone, climate_type, wind_speed_ms |
| standards_is_codes | Track B — IS code PDFs | 100+ rows (rules) | code_number, rule_type, element, parameter, min_value, max_value, unit, violation_action |
| project_references | Track D — real estate listings | 500+ rows (real projects) | city, bhk_count, carpet_area_sqm, floor_count, price_sqft_inr, has_pooja_room, has_study, style_label, source_url |



# Execution Plan — Week-by-Week

| Week | Focus | Deliverable | Tool |
| --- | --- | --- | --- |
| Week 1 | Competitor UX study — sign up and document all 10 competitors | Competitor comparison spreadsheet with feature matrix and gap analysis | Manual — screen recording + notes |
| Week 2 | Track B — Download all available PDFs (IS codes, Gujarat SOR, Kajaria catalogues) | PDF library organised by category. Start tabula-py extraction. | Manual download + tabula-py |
| Week 3 | Track B — Extract IS code tables and BOQ rates into CSV. Seed CountryStandards DB. | standards_is_codes and standards_boq_rates tables seeded for Ahmedabad | tabula-py + pandas + psql seed script |
| Week 4 | Track C — Asian Paints colour scraper. Debug Selenium on the colour catalogue page. | asian_paints_colours.json with 2,200 shades, RGB, and calculated LRV | Selenium + headless Chrome |
| Week 5 | Track C — Dulux, Berger, Nerolac colour scraping. Kajaria tile data (PDF + API check). | 3,000+ total paint shades. 200+ tile options. | Selenium/requests + tabula-py |
| Week 6 | Track C — IndiaMART price scraper for steel, cement, tiles, paint prices. | Current market rates for BOQ calibration. standards_boq_rates updated with market prices. | requests + BeautifulSoup |
| Week 7 | Track C — Sanitary fittings (Jaquar, Hindware). Flooring (Somany, Orientbell). | materials_bathroom 200+ rows. materials_flooring 300+ rows. | Selenium + requests + Amazon price check |
| Week 8 | Track D — Real estate listing scraper (99acres, Housing.com for Ahmedabad). | project_references table seeded with 500+ real projects. | requests + BeautifulSoup |
| Week 9 | DB cleaning and validation — check all seeded data for accuracy, duplicates, outliers. | Clean, validated DB ready for C++ engine and Track C engine to consume. | pandas data cleaning scripts |
| Week 10 | Start C++ structural engine coding — with real CountryStandards data to test against. | First working column grid generation for a real Ahmedabad plot. | C++17 development begins |


---

<!-- FILE 2: ArchAI_Ch5_QB_Sample_Q1-10.docx -->

# ArchAI_Ch5_QB_Sample_Q1-10.docx

**ArchAI — V1/V2 Question Bank**
*Full 4-Layer Format: Emotional Tone + If-Then + Pros/Cons + AI Recommendation*
**SAMPLE BATCH — Block A, Questions 1–10  |  Approve format before full 107-question run**

# How to Read Each Question Card

| Layer | What it contains | When it appears |
| --- | --- | --- |
| Question Header | Q number, exact question text, phase (V1/V2/COND), type (MCQ/FREE/NUM etc.), UPP field it populates | Always |
| Emotional Tone & AI Says It | The tone ArchAI uses for this question. The exact words the AI says — plain, neighbourly language, zero jargon. | Always |
| If-Then Table | Every possible answer → what ArchAI does next → what gets stored in UPP → what it changes downstream in the design | Always |
| Pros & Cons Breakdown | For questions with real tradeoffs: each option's honest advantages and disadvantages side by side | Only when real tradeoffs exist |
| AI Preferred Option | ArchAI's clear recommendation — STRONG (always recommend), CONTEXT (recommend based on user's profile), or NEUTRAL (both options genuinely equal) | Always |



# Block A — Who You Are (Questions 1–10)


| Q1 | What is your name? | V1 | FREE | user.name |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Warm welcome — first human touch. Sets the tone for the whole conversation.<br>AI: "Hi! I'm ArchAI — I help families design their home from scratch, step by step.<br>Before we get into your plot and plans, can I ask your name?<br>It just makes our conversation feel a bit more natural." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| Gives name (e.g. 'Raju') | AI addresses them by name from next message onwards. 'Thanks Raju! Let's start with...' | user.name = 'Raju' | All subsequent AI messages personalised. Confirmation form shows their name on cover. |
| Gives full name | Uses first name only in conversation. Full name stored. | user.name = 'Raju Mehta' | Project PDF cover uses full name. |
| Skips / says 'just start' | AI proceeds without name. Uses 'you' throughout. No pressure. | user.name = null | Confirmation form uses 'Your Project' as title instead. |

**AI PREFERRED OPTION**

| Your call — both options work<br>No preference — whatever the user is comfortable sharing. Name is just for personalisation, never required. |
| --- |



| Q2 | What city and area is your plot located in? | V1 | FREE | plot.city, plot.area_locality |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Grounding — moves from small talk to real purpose. Excited, purposeful tone.<br>AI: "Great! Now let's talk about your home.<br>First thing — where is your plot? Just the city and rough area is fine.<br>(This matters a lot — it sets the building rules, cost estimates, and even which direction your home should ideally face.)" |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| Says city only (e.g. 'Ahmedabad') | AI confirms and asks for area: 'Great — Ahmedabad! Which part? Satellite, Bopal, Naranpura? Even a rough idea helps.' | plot.city = 'Ahmedabad', plot.area_locality = null (pending) | FSI rules and BOQ rates set to Ahmedabad defaults. Locality refines later. |
| Says city + area (e.g. 'Bopal, Ahmedabad') | AI confirms directly and moves on. | plot.city = 'Ahmedabad', plot.area_locality = 'Bopal' | Seismic zone III, AUDA jurisdiction, hot-dry climate, Ahmedabad BOQ rates — all locked in. |
| Says a smaller town (e.g. 'Anand, Gujarat') | AI confirms: 'Anand — got it. Is this under AUDA or the local municipality? I'll use standard Gujarat rules for now and you can confirm later.' | plot.city = 'Anand', plot.state = 'Gujarat' | Gujarat GDCR rules applied. BOQ rates adjusted to smaller-city rates. |
| Says a city outside India (e.g. 'Dubai') | AI: 'Interesting! ArchAI works globally — I'll apply UAE building rules and costs. Just note that some local codes may need verification with your UAE engineer.' | plot.city = 'Dubai', plot.country = 'UAE' | CountryStandards switches to UAE. Currency to AED. IS codes replaced with UAE standards. |

**AI PREFERRED OPTION**

| Your call — both options work<br>No preference on city — but always confirm the area within the city. Satellite vs Bopal in Ahmedabad can mean different FSI rules and road widths. |
| --- |



| Q3 | How many people will live in this home? | V1 | NUM | family.total_occupants |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Curious and caring — like asking 'tell me about your family'. Warm, not clinical.<br>AI: "Now tell me a bit about your family.<br>How many people will be living in this home — roughly?<br>Just the count is fine for now, we'll talk about ages in a moment." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| 1–2 people | AI notes: smaller household. Suggests compact 1–2BHK but confirms before assuming. 'Just the two of you — are you thinking a 2BHK or something a bit larger for guests?' | family.total_occupants = 2 | Bedroom count suggestion = 2. Bathroom suggestion = 1 common + 1 attached. Smaller kitchen. Lower water tank. |
| 3–4 people (typical family) | AI proceeds naturally. This is the most common case. | family.total_occupants = 4 | Standard 3BHK suggestion. 2 bathrooms minimum. Standard kitchen and living sizing. |
| 5–7 people (joint family) | AI: 'Sounds like a lively household! A joint family usually needs a bit more thought on privacy and shared spaces — I'll keep that in mind.' More bedrooms, more bathrooms suggested. | family.total_occupants = 6 | 4+ BHK suggestion. 3+ bathrooms. Larger living and dining. Separate entry for in-laws sometimes. Vastu importance often higher. |
| 8+ people (large joint family) | AI flags: 'For a household this size, we'll want to think carefully about floor planning to make sure everyone has their space. Are all 8+ people living together full-time, or some part-time?' | family.total_occupants = 8+ | Multi-floor distribution suggested. Potential for semi-independent units per floor. Higher water tank capacity. Bigger DB board. |

**AI PREFERRED OPTION**

| Your call — both options work<br>No AI preference on family size — it's a fact, not a choice. Just confirming it accurately matters most. |
| --- |



| Q4 | What are the ages of the people who will live here? | V1 | FREE | family.age_groups[] |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Attentive and personal — shows the AI is thinking about real lives, not just rooms.<br>AI: "And what are their ages, roughly?<br>You don't need to be exact — something like 'two adults in their 30s, one 8-year-old, and a parent in their 60s' is perfect.<br>This helps me think about things like stairs, bedroom placement, and whether you'll need a room on the ground floor." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| All adults, no children / elderly | Standard layout. No special accommodations needed. AI proceeds normally. | family.age_groups = [adult, adult] | Standard staircase design. No ramp. No ground floor bedroom required. No grab bars. |
| Children present (under 12) | AI: 'Kids in the house — great! I'll keep play area, study space, and staircase safety in mind.' Adds study room suggestion, safe staircase railings, secure balcony spec. | family.age_groups includes child | Study room suggested. Staircase railing height per NBC child safety. Balcony grill spec tightened. Play area noted. |
| Elderly present (60+) | AI: 'Good to know — I'll make sure the design is comfortable for your parents too.' Triggers ground floor bedroom advisory, grab bar advisory, wider doorways. | family.has_elderly = true | Q100 conditional unlocked. Ground floor bedroom preferred. Door widths 900mm. Grab bar points in bathrooms. Ramp vs step advisory. |
| Mix of all ages | AI: 'A full house — I love it! I'll design for everyone from the kids to the grandparents.' Full accessibility + child safety both active. | family.age_groups = [child, adult, adult, elderly] | All accessibility and child safety features active. Multi-generational layout suggestions in Track B. |
| Teenagers (13–18) | AI notes: teenagers often benefit from more bedroom privacy and a dedicated study area. | family.age_groups includes teen | Bedroom privacy score increased. Study room more strongly suggested. Extra bathroom advisory if 2+ teens. |

**AI PREFERRED OPTION**

| Your call — both options work<br>No preference — age groups are facts. The AI just needs them accurately to make the right design decisions. |
| --- |



| Q5 | Is this home just for your family, or will part of it be used for a shop, office, or rental? | V1 | MCQ | building.use_type |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Practical and non-judgmental — many families mix uses. Treat it as normal, not unusual.<br>AI: "Quick question — is this purely a home for your family, or are you thinking of using part of it for something else?<br>Like a shop on the ground floor, a small office, or maybe a flat to rent out?<br>No wrong answer — it just changes a few things in how we design it." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| Purely residential | AI: 'Perfect — a home just for the family. That's the most straightforward to design.' Continues standard flow. | building.use_type = residential | Standard residential live loads (IS 875 Part II: 2.0 kN/sqm). Standard egress. Single electricity meter. |
| Shop / commercial on ground floor | AI: 'Got it — a mixed-use building. The ground floor will need a bit more ceiling height and stronger floors for commercial use. I'll keep that in mind.' Asks: 'What kind of shop?' | building.use_type = mixed_use_commercial | Ground floor live load increases to 4.0 kN/sqm. Higher ceiling height (min 3.6m GF). Separate electricity meter required. Fire egress may apply for commercial area. |
| Rental flat on upper floor | AI: 'A rental unit is a smart investment! I'll design the upper floor so it can function independently — separate entrance, its own kitchen and bathroom.' | building.use_type = mixed_use_rental | Upper floor planned with independent access, separate kitchen and bathroom. Sub-metering provision. May affect FSI usage. |
| Home office only (no clients visiting) | AI: 'A home office is easy to work in — we'll make sure you have a quiet room with good light and a separate data point. No structural changes needed.' | building.use_type = residential_with_home_office | Standard residential loads. Study room strongly suggested. Extra data conduit in office room. No separate meter needed. |

**PROS & CONS BREAKDOWN**
**Mixed-use (shop + residence) vs Pure residential**

| PROS | CONS |
| --- | --- |
| + Rental income from shop tenant | - Higher construction cost (stronger ground floor) |
| + Can run own business from home | - Separate fire egress may be needed |
| + Higher property resale value in commercial zones | - More complex approval process |
|  | - Noise from commercial activity affects family floors |

**AI PREFERRED OPTION**

| ArchAI Suggests (context-dependent)<br>If purely for family use — go residential. Only choose mixed-use if you have a clear plan for the commercial space. Building a shop 'just in case' adds significant cost and complexity with no guaranteed return. |
| --- |



| Q6 | Does anyone in the family have trouble with stairs, or need extra space to move around? | V1 | YES/NO | family.has_elderly, family.has_differently_abled |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Sensitive and inclusive — phrased around real daily life, not medical labels.<br>AI: "One thing I like to ask early on — does anyone in the family find stairs difficult, or need a bit more space to move around comfortably?<br>Could be an elderly parent, someone with a knee issue, or anyone who just finds stairs a daily challenge.<br>It changes where we put certain rooms, and it's much easier to plan for now than to fix later." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| No — everyone is fine with stairs | AI proceeds with standard staircase design and room placement. | family.has_elderly = false, family.has_differently_abled = false | Standard staircase. Standard door widths (750mm). No ramp. No grab bars specified. |
| Yes — elderly parent | AI: 'Good to know. I'll make sure there's a bedroom on the ground floor for them and design the bathroom with grab bars in mind. Small things that make a big daily difference.' | family.has_elderly = true | Q100 unlocked. Ground floor bedroom planned. Door widths 900mm min (NBC). Grab bar provision in at least 1 bathroom. Ramp vs step advisory at entrance. |
| Yes — wheelchair user | AI: 'Absolutely — I'll design the home to be fully wheelchair-accessible. That means wider doors, a ramp at the entrance, a roll-in shower in one bathroom, and enough turning space in the living areas.' | family.has_differently_abled = true, mobility_aid = wheelchair | Door widths 1000mm+. Ramp mandatory (1:12 slope per NBC). Roll-in shower. 1500mm turning radius in key rooms. No raised thresholds. |
| Might need it in future (ageing in place) | AI: 'Smart thinking. We can design the structure to be future-ready — wider doorways, a ground floor room that could become a bedroom, and a bathroom that can take grab bars later. Very little extra cost now.' | family.future_accessibility_need = true | Soft accessibility provisions: wider doors, ground floor room allocated, bathroom walls reinforced for future grab bars (specific blocking in walls). |

**PROS & CONS BREAKDOWN**
**Standard design vs Accessible design**

| PROS | CONS |
| --- | --- |
| + Standard: Lower cost, simpler layout, more design flexibility | - Standard: Expensive to modify later if needs change (Rs. 80,000–3,00,000 to retrofit lift shaft or ramp) |
| + Accessible: Future-proof, avoids expensive retrofitting, inclusive for all visitors too | - Accessible: Slightly wider corridors (takes 6–8 sqft), ramp takes some plot space at entrance |

**AI PREFERRED OPTION**

| ArchAI Recommends<br>Even if no one needs it today — if anyone in the family is over 55, design at least one ground floor bedroom and one accessible bathroom. The extra cost is under Rs. 15,000. The regret of not doing it is much more expensive. |
| --- |



| Q7 | Do you think your family might grow in the next 5–10 years — a new baby, someone moving in, kids coming back? | V1 | YES/NO | family.future_growth_expected |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Forward-looking and warm — helps user think about the future without pressure.<br>AI: "Thinking slightly ahead — do you see your family growing or changing in the next 5–10 years?<br>Maybe a new baby, a parent who might move in later, or kids who'll eventually need their own rooms?<br>We can build flexibility into the design right now — it costs very little to plan for it." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| No — family size is settled | AI proceeds with the current family size as the design basis. | family.future_growth_expected = false | Rooms sized for current occupants. No extra provision rooms designed in. Budget stays lean. |
| Yes — expecting a baby | AI: 'Congratulations in advance! I'll make sure we have a room that can convert from a nursery to a proper bedroom as they grow.' | family.future_growth_expected = true, growth_type = new_child | Study room or extra bedroom suggested. Baby room near master bedroom preferred in layout. Provision for extra bathroom if only 1 currently planned. |
| Yes — parent might move in | AI: 'A lot of families find this happens — good to plan for it. I'll make sure the ground floor has a room that could work as an in-law suite with its own bathroom.' | family.future_growth_expected = true, growth_type = parent_joining | Ground floor bedroom + attached bathroom suggested. Semi-private entry. Q100 and accessibility advisory both triggered. |
| Yes — general growth expected | AI: 'Got it — let's design the home so it grows with you. I'll suggest foundation provision for an extra floor and one room that can flex as needs change.' | family.future_growth_expected = true, growth_type = general | Extra floor foundation provision advisory (ADV_FUTURE_001). Flexible room in layout. Extra bathroom provision. |

**PROS & CONS BREAKDOWN**
**Design for current family only vs Design for future growth**

| PROS | CONS |
| --- | --- |
| + Current only: Lower immediate cost, no unused rooms, simpler design | - Current only: Very expensive to add rooms or floors later. Major disruption to family during construction. |
| + Future-ready: Foundation provision for extra floor costs ~Rs. 18,000 more. Saves Rs. 3.5L+ later. Extra room adds just Rs. 2–3L now. | - Future-ready: Marginally higher upfront cost. One room may sit empty for a few years. |

**AI PREFERRED OPTION**

| ArchAI Recommends<br>Always design for where your family will be in 10 years, not where it is today. The cost difference upfront is small. The cost of undoing a too-small home later is huge. If in doubt, add foundation provision for one extra floor — you don't have to build it now. |
| --- |



| Q8 | Does anyone in the family work from home regularly? | V1 | YES/NO | family.has_wfh |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Relatable and practical — WFH is common now. No explanation needed, just confirm.<br>AI: "Does anyone in the family work from home — even a few days a week?<br>A dedicated work corner makes a big difference when you're on calls all day." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| No — everyone goes out to work | AI notes no dedicated work space needed. Proceeds normally. | family.has_wfh = false | No study room pushed strongly. Bedroom can double as office if needed. Standard electrical points. |
| Yes — one person WFH | AI: 'Good to know — we'll make sure there's a proper work room. Even a small study with a door to close makes working from home much more pleasant.' Study room strongly suggested. | family.has_wfh = true, wfh_count = 1 | Study room added to room list if not already there. Acoustic separation from living room in layout. Extra data conduit. Dedicated 5A circuit for workstation. |
| Yes — two or more people WFH | AI: 'Two of you working from home — you'll want two separate spaces, otherwise calls overlap and it gets stressful. I'll see if we can carve out two quiet corners.' | family.has_wfh = true, wfh_count = 2+ | Two study spaces planned (one may be a bedroom corner with a work niche). Two data conduits. Acoustic wall between the two spaces advisory. |
| Sometimes — not daily | AI: 'Occasional WFH is easy to accommodate — a quiet corner in the bedroom or a study niche in the living room usually works well.' | family.has_wfh = occasional | Study niche as an add-on to master bedroom or living room. Data conduit in bedroom. No full dedicated room required. |

**PROS & CONS BREAKDOWN**
**Dedicated study room vs No separate study**

| PROS | CONS |
| --- | --- |
| + Dedicated study: Quiet, door to close during calls, psychological separation of work and home, increases resale value | - Dedicated study: Uses one of the room allocations. Can feel wasted when not working. |
| + No study: Saves one room (approx 80–100 sqft floor area), lower cost (~Rs. 1.5–2.5L less) | - No study: Hard to focus when family is around. Calls from bedroom feel unprofessional. |

**AI PREFERRED OPTION**

| ArchAI Recommends<br>If even one person works from home more than twice a week — budget for a dedicated study room. The productivity and peace of mind far outweighs the cost. If budget is very tight, even a study niche (a 5×5 ft alcove off the living room with a door) works. |
| --- |



| Q9 | Do you have pets, or are you planning to get one? | V1 | YES/NO | family.has_pets |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Light and friendly — a moment of warmth in an otherwise technical conversation.<br>AI: "Any pets in the family, or planning to get one?<br>Even a dog or cat changes a couple of small things in the design." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| No pets | AI proceeds without pet-specific considerations. | family.has_pets = false | Standard flooring spec. Standard utility room (if planned). |
| Dog (small/medium) | AI: 'A dog! Great. I'll add a small pet wash area in the utility room — it's just a tap and drain point, but it saves you a lot of hassle.' | family.has_pets = true, pet_type = dog_small | Utility room wash point confirmed. Easy-clean floor material suggested (avoid carpet in pet zones). Secure balcony grill noted. Pet door option mentioned. |
| Dog (large / outdoor) | AI: 'A bigger dog needs outdoor space. I'll make sure the layout includes a proper outdoor area they can access easily, and a wash point near the back entrance.' | family.has_pets = true, pet_type = dog_large | Outdoor/garden space priority increases. Back entrance wash point. Non-slip exterior flooring suggested. |
| Cat | AI: 'Cats are easy to design for — just a window seat or a high shelf is usually enough to keep them happy! No structural changes needed.' | family.has_pets = true, pet_type = cat | Window seat or niche suggestion in Track C. No structural changes required. |

**AI PREFERRED OPTION**

| ArchAI Recommends<br>If you have or plan to get a dog: always add a utility room wash point. It costs about Rs. 2,000 and saves you from bathing your dog in the bathroom every time. Small detail, big quality of life improvement. |
| --- |



| Q10 | What's the main reason you're building this home right now? | V1 | MCQ | project.primary_reason |
| --- | --- | --- | --- | --- |

**EMOTIONAL TONE & HOW AI SAYS IT**

| Emotionally resonant — this is about dreams and life moments. Acknowledge it warmly.<br>AI: "Last question on family before we get to the plot — what's driving this project right now?<br>Is this your first home, an upgrade from somewhere smaller, planning for retirement, or something else?<br>It helps me understand what really matters to you in this build." |
| --- |

**IF → THEN (downstream effects per answer)**

| If user answers... | Then ArchAI does... | UPP effect | Downstream impact |
| --- | --- | --- | --- |
| First home | AI: 'Your first home — that's a big deal! I'll make sure we design something you'll be proud of for years to come. First homes are often the ones people live in the longest.' | project.primary_reason = first_home | Track B narrative: first-home tone (aspirational, reassuring). Budget optimisation advisories prioritised. Long-term value emphasis. |
| Upgrading from a smaller home / flat | AI: 'Upgrading — you know what you didn't have before, and now you get to have it. That clarity usually makes for the best designs.' | project.primary_reason = upgrade | Track B: quality and space emphasis. Previous pain points (small kitchen, no study, no parking) addressed proactively by AI. |
| Children are growing up, need more space | AI: 'Kids growing fast — one of the most common and best reasons to build! I'll make sure everyone has their space, especially as they become teenagers and need a bit more privacy.' | project.primary_reason = growing_family | Bedroom privacy scoring higher. Study room strongly suggested. Future provision for an extra floor if kids may want to stay after marriage. |
| Retirement / settling down | AI: 'A retirement home — you've earned it! I'll focus on comfort, low maintenance, and making sure the home is easy to live in for years to come.' | project.primary_reason = retirement | Accessibility provisions active. Low-maintenance materials prioritised. Single floor strongly suggested if possible. ADV_CLIMATE_001 (comfort) advisories prominent. |
| Investment / rental | AI: 'A smart investment property. I'll keep an eye on design choices that add rental value and minimise maintenance costs for a tenant setup.' | project.primary_reason = investment | Track B: rental yield focus. Low-maintenance materials. Simple, universal design (not personalised). Separate entrance for rental unit if mixed-use. |

**AI PREFERRED OPTION**

| Your call — both options work<br>No preference on reason — but the answer shapes the tone of every design recommendation from here. A retirement home and an investment property with the same dimensions look very different in design priorities. |
| --- |



# Format Approval Note
This is the sample batch — Questions 1 to 10 (Block A). Each card has:
- Emotional tone label + exact AI wording in plain, neighbourly language
- If-Then table covering every realistic answer path and its downstream effect on UPP and design
- Pros/Cons table where real tradeoffs exist (skipped for simple factual questions)
- AI Preferred Option with strength: STRONG (always recommend), CONTEXT (depends on user's profile), NEUTRAL (both are fine)

**If the format looks good — say GO and I will run all remaining 97 questions (Blocks B through I) in the same format.**

---

<!-- FILE 3: ArchAI_Ch5_Question_Bank.docx -->

# ArchAI_Ch5_Question_Bank.docx

**ArchAI — V1 & V2 Conversation Engine**
*Complete Question Bank — 107 Questions across 9 Blocks*
Chapter 5 — V1/V2 Conversation Flow | ArchAI Master Document V3

# Reading This Document
Every question ArchAI asks during V1 (initial setup) and V2 (detail & preference) conversations is listed below. Questions are organised into 9 thematic Blocks — but in the actual conversation, ArchAI asks them in a natural, flowing order, not as a rigid list. The AI skips questions that are already answered by context, combines related questions where natural, and adapts language to the user's preferred language (Q15) and technical background (Q14).

## Question Type Legend

| Type | Meaning | Type | Meaning | Type | Meaning |
| --- | --- | --- | --- | --- | --- |
| MCQ | Single choice from options list | FREE | Open text — any answer | NUM | Numeric input (count or measurement) |
| YES/NO | Binary confirmation | SCALE | 1–5 preference scale | MULTI | Choose multiple from a list |


## Phase Legend

| Phase | Meaning | Phase | Meaning |
| --- | --- | --- | --- |
| V1 | Asked in V1 — core project setup questions. All V1 answers go into UPP immediately. | V2 | Asked in V2 — preference and detail questions after V1 structure is confirmed. |
| COND | Conditional — only asked when a specific earlier answer triggers this question. | V1V2 | Could appear in either phase depending on conversation flow and user pace. |


Total questions: 107   |   V1 questions: 46   |   V2 questions: 43   |   Conditional questions: 8   |   Average questions per user (after skipping): 60–75

# Complete Question Bank — All 107 Questions

| No. | Question asked to user | Type | Phase | UPP field populated | Why this is asked / what it drives |
| --- | --- | --- | --- | --- | --- |
| BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 | BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 | BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 | BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 | BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 | BLOCK A — WHO YOU ARE  (Family, Life Stage, Future Plans) — Questions 1–18 |
| 1 | What is your name? | FREE | V1 | user.name | Personalises all AI conversation from Q2 onwards. Used in confirmation form, email, and project PDF cover page. |
| 2 | What city and area is your plot located in? | FREE | V1 | plot.city, plot.area_locality | Sets seismic zone, FSI rules, BOQ rates, climate type, municipality code (AMC/AUDA etc.), IS wind zone. Single most impactful location field. |
| 3 | How many people will live in this home? | NUM | V1 | family.total_occupants | Drives bedroom count suggestion, bathroom ratio, kitchen size, parking count, water storage sizing, electrical load estimate. |
| 4 | What are the ages of the people who will live here? (rough ranges are fine — children, adults, elderly) | FREE | V1 | family.age_groups[] | Children → play area, study room, safe staircase design. Elderly → ground floor bedroom, grab bars, ramp instead of step. Young couple → future flexibility provisions. |
| 5 | Is this home for your own use, or will part of it be rented out or used commercially? | MCQ | V1 | building.use_type | Mixed-use changes live loads (IS 875), fire egress, separate metering requirement. Commercial GF changes column spans and ceiling heights. |
| 6 | Do you have any elderly or differently-abled family members who will live here? | YES/NO | V1 | family.has_elderly, family.has_differently_abled | Triggers: ramp spec, grab bar placement, wider door widths (900mm min per NBC), ground floor bedroom allocation, lift provision advisory. |
| 7 | Are you planning to have children, or do you expect your family size to grow in the next 5–10 years? | YES/NO | V1 | family.future_growth_expected | Drives: provision for extra room, future floor advisory, extra bathroom advisory, study room inclusion. |
| 8 | Do any family members work from home regularly? | YES/NO | V1 | family.has_wfh | Triggers: dedicated study/office room suggestion, extra data point provision, acoustic separation advisory for home office. |
| 9 | Do you have or plan to have pets? | YES/NO | V1 | family.has_pets | Utility room with wash point, easy-clean flooring suggestion, secure balcony or courtyard advisory. |
| 10 | What is the primary reason you are building this home right now? (first home, upgrade, children growing up, retirement, investment) | MCQ | V1 | project.primary_reason | Sets emotional context for AI design recommendations. First home = budget conscious. Upgrade = quality focus. Retirement = accessibility focus. Shapes Track B narrative tone. |
| 11 | Is this your permanent residence, or a holiday / second home? | MCQ | V1 | project.residence_type | Holiday home → low-maintenance materials, security system priority, caretaker room. Permanent → full livability focus. |
| 12 | Do you have a specific timeline for when you want construction to start or the home to be ready? | FREE | V1 | project.target_completion | Sets urgency level. Informs Track B advisory about approval timeline. Does not change design — only surfaces relevant timeline advisories. |
| 13 | Have you lived in a flat/apartment before, or always in an independent house? | MCQ | V1 | user.previous_home_type | Flat background → may not realise full customisation possible. House background → knows what they want. Sets AI explanation depth for V2 questions. |
| 14 | Is anyone in the family an architect, engineer, or construction professional? | YES/NO | V1 | user.is_construction_professional | If yes: AI skips basic explanations, uses technical terminology, allows direct specification input (e.g. 'I want M25 concrete'). If no: AI explains every technical choice in plain language. |
| 15 | What language are you most comfortable communicating in? (English, Hindi, Gujarati) | MCQ | V1 | user.preferred_language | Switches AI conversation language from this point forward. UPP stores language preference. Gujarati/Hindi responses use the Indian vocabulary glossary (Ch. 35.6). All output documents remain in English. |
| 16 | Have you already purchased the plot, or are you still in the planning stage? | MCQ | V1 | project.plot_ownership_status | Already purchased → proceed with actual dimensions. Planning stage → ArchAI works with expected dimensions and flags that soil test + survey required before finalising. |
| 17 | Is this plot in a gated society / township, or an independent plot on a public road? | MCQ | V1 | plot.plot_context | Gated society → HOA rules may override some design choices. Independent plot → full design freedom. Affects setback rules, compound wall design, access road width. |
| 18 | Do you have an existing relationship with a contractor or construction team, or will you need ArchAI to help with vendor matching too? | MCQ | V1 | project.contractor_status | Own contractor → ArchAI outputs drawings + BOQ for their use. No contractor → ArchAI flags vendor matching add-on at right moment. Shapes Track D MEP review advisory. |
| BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 | BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 | BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 | BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 | BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 | BLOCK B — THE PLOT  (Dimensions, Soil, Orientation) — Questions 19–30 |
| 19 | What are the dimensions of your plot? (length × width in feet or metres — whichever you know) | NUM | V1 | plot.length_m, plot.width_m | Core locked field. Drives the entire column grid, FSI calculation, setback computation, and all 18 structural drawings. Most critical single input. |
| 20 | Is the plot a regular rectangle, or does it have an irregular shape, cut corners, or an odd angle? | MCQ | V1 | plot.shape | Irregular plots require polygon input (future feature). For V1/V2: if irregular, AI collects approximate shape description and flags for manual survey. Locked field. |
| 21 | Which direction does the main entrance / road face? (which side of your plot faces the road) | MCQ | V1 | plot.road_facing_direction | North/East facing = Vastu preferred. Sets main entrance placement, natural light strategy, window placement algorithm, and orientation warmth adjustments in Track C. |
| 22 | Do you know the soil type or have you done a soil test? (black cotton soil, soft, medium, hard rock) | MCQ | V1 | plot.soil_type, plot.sbc_kpa | Foundation type and depth selection. Black cotton = special raft or deep footing. Soft = wider footings. Rock = minimal depth. If unknown: AI assumes medium and flags soil test advisory. |
| 23 | Is there an existing structure on the plot that needs to be demolished? | YES/NO | V1 | plot.has_existing_structure | Demolition cost advisory. Debris disposal note. Approval requirement for demolition before new construction in most municipalities. |
| 24 | Are there any trees on the plot that you want to preserve? | YES/NO | V1 | plot.has_trees_to_preserve | Tree Preservation Order check advisory. Tree within 3m of foundation affects foundation design. Layout algorithm avoids placing structural elements on tree zone. |
| 25 | Is the plot level, or does it slope? If it slopes, which direction and roughly how much? | MCQ | V1 | plot.slope_type, plot.slope_direction | Sloped plot → split-level design option, retaining wall requirement, drainage direction, extra excavation cost. Drives site development advisory. |
| 26 | What is the road width in front of your plot? (approximate — 10ft, 20ft, 30ft, 40ft+) | MCQ | V1 | plot.road_width_m | Affects FSI allowance in many municipalities (wider road = higher FSI allowed in Gujarat GDCR). Also affects vehicle turning radius for parking design. |
| 27 | Are there any neighbouring buildings immediately adjacent to your plot on any side? | MCQ | V1 | plot.adjacent_structures | Affects natural light on adjacent side windows. Shared wall possibility. Fire separation requirement. Privacy screening advisory for Track C exterior. |
| 28 | Do you know what the FSI / FAR allowed on your plot is? (if not, ArchAI will calculate from city rules) | MCQ | V1 | plot.fsi_known | If user knows: store directly. If not: ArchAI calculates from city + road width + plot area using GDCR/local rules database. Critical for confirming built-up area before locking. |
| 29 | Is there a borewell or water table consideration on this plot? (high water table, existing borewell) | YES/NO | V1 | plot.has_borewell, plot.water_table_note | High water table → waterproofing advisory, no basement recommendation, foundation drainage spec. Existing borewell → position to avoid in foundation layout. |
| 30 | Is the plot in a flood-prone zone or low-lying area? | YES/NO | V1 | plot.flood_risk | Flood risk → plinth height advisory (minimum 450mm above road level per NBC), drainage design priority, Track D MEP stormwater priority. |
| BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 | BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 | BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 | BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 | BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 | BLOCK C — THE BUILDING  (Scale, BHK, Floors, Budget) — Questions 31–46 |
| 31 | How many floors do you want to build? (ground floor only, G+1, G+2, G+3) | MCQ | V1 | building.floor_count | Locked field. Foundation design, column sizing, staircase design, lift advisory. G+3 in Zone III/IV triggers full IS 13920 ductile detailing review. |
| 32 | Do you want to keep the option to add another floor in the future, even if you don't build it now? | YES/NO | V1 | building.provision_extra_floor | Locked field. Foundation overdesigned for the extra floor now. Rs. 18,000 extra now vs Rs. 3.5L+ later. One of the highest-ROI advisories in ArchAI. |
| 33 | How many bedrooms do you need? | NUM | V1 | rooms.bedroom_count | Locked field. Core BHK count. Drives room layout algorithm, bathroom ratio suggestion, storage provision, electrical circuit count. |
| 34 | Do you need a dedicated master bedroom with an attached bathroom? | YES/NO | V1 | rooms.master_bedroom.has_attached_bath | Plumbing riser positioning. Master bedroom placement priority (usually away from road noise). Locked — attached bath is a slab penetration decision. |
| 35 | How many bathrooms in total? (including attached and common bathrooms) | NUM | V1 | rooms.bathroom_count | Locked field. Each bathroom = plumbing riser in slab. One of the most structurally consequential room counts. |
| 36 | Do you want a separate kitchen or an open kitchen connected to the dining/living area? | MCQ | V1 | rooms.kitchen.layout_type | Closed kitchen → ventilation shaft required. Open kitchen → structural beam may need to span wider opening. Drives kitchen area boundary in layout algorithm. |
| 37 | Do you need a separate dining room, or combined with the living room? | MCQ | V1 | rooms.dining.combined_with_living | Combined → one large room, open plan beam spans. Separate → additional room count. Locked as a room count decision. |
| 38 | Do you want a pooja room / prayer space? | YES/NO | V1 | rooms.has_pooja_room | Small dedicated room. Vastu position = North-East corner (mandatory if Vastu required). Locked room count. |
| 39 | Do you need a utility room or a dedicated washing/drying area? | YES/NO | V1 | rooms.has_utility | Utility room = plumbing point for washing machine. Often combined with kitchen service entrance. Locked room count. |
| 40 | Do you need a dedicated study room or home office space? | YES/NO | V1 | rooms.has_study | Locked room count. If WFH confirmed in Q8: study strongly suggested. Acoustic advisory triggered for office-adjacent rooms. |
| 41 | Do you want a storeroom? | YES/NO | V1 | rooms.has_store | Locked room count. Often combined under staircase. If yes: minimum 4 sqm allocated in layout algorithm. |
| 42 | Do you need servant/caretaker quarters? | YES/NO | V1 | rooms.has_servant_quarters | Typically near service entrance. Independent access preferred. Locked room count. Second home (Q11) triggers this more often. |
| 43 | Do you want a garage or covered parking? How many vehicles? | MCQ | V1 | parking.type, parking.car_count, parking.two_wheeler_count | Stilt parking changes column height and ground floor plan. Basement changes foundation significantly. Locked — structural decision. |
| 44 | What is your overall construction budget? (approximate range is fine) | MCQ | V1 | project.budget_inr | Locked field. Drives material grade selection, structural spec tier, BOQ estimate validation. Sanity checked against built-up area × minimum Rs/sqft. |
| 45 | Is your budget flexible, or is it a strict upper limit? | MCQ | V1 | project.budget_flexibility | Flexible budget → AI can suggest upgrades. Strict → AI optimises aggressively, avoids premium suggestions. Shapes all Track B advisory language. |
| 46 | Do you want a terrace/rooftop area that you can use (sit-out, garden, drying area)? | YES/NO | V1 | building.has_usable_terrace | Usable terrace → waterproofing is critical path item, parapet height, railing spec. Terrace garden → structural load advisory. Locked as it affects roof slab design. |
| BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 | BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 | BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 | BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 | BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 | BLOCK D — HOW YOU WANT TO LIVE  (Lifestyle, Spaces, Feel) — Questions 47–62 |
| 47 | How would you describe the overall feel you want for your home? (open and airy, cosy and warm, grand and traditional, minimal and modern, anything else) | FREE | V1 | interior.style_description_raw | First mood input. Seeded into Track C Tier 3 Ollama pipeline as raw text. Also used to set Track B narrative tone. Critical for interior style archetype selection. |
| 48 | Do you have any reference images or homes you love the look of? (Pinterest, Instagram, a friend's home, a film set — describe or share) | FREE | V1 | interior.reference_description | Unstructured input. Ollama extracts style signals: material cues, colour mood, furniture density, ceiling height preference. Tier 3 pipeline input. |
| 49 | How important is natural light to you — do you want the home to feel bright and open, or are you okay with some darker, cosier areas? | SCALE | V1 | interior.natural_light_priority | Drives window size algorithm, skylight suggestion, room orientation priority, and LRV (Light Reflectance Value) targets in Track C paint selection. |
| 50 | Do you entertain guests often at home? (regularly, occasionally, rarely) | MCQ | V1 | lifestyle.entertaining_frequency | Regular entertaining → larger living room, open plan preference, bar unit suggestion, guest bathroom priority. Rarely → can optimise space for private family use. |
| 51 | Do you cook elaborate meals daily, or is the kitchen more for quick meals? | MCQ | V1 | lifestyle.cooking_style | Elaborate daily cooking → larger kitchen, 3+ burner hob, dedicated exhaust duct, more counter space. Quick meals → smaller efficient kitchen acceptable. |
| 52 | Do any family members have a hobby that needs dedicated space? (music, art, gym, home theatre) | FREE | V1 | lifestyle.hobby_spaces[] | Music room → acoustic treatment advisory. Gym → reinforced floor load advisory (squat racks = 500kg point load). Home theatre → dark room, acoustic wall treatment, projector mount point. |
| 53 | How important is outdoor space to you — balconies, a garden, a sit-out area? | SCALE | V1 | lifestyle.outdoor_space_priority | High priority → balcony allocated to every floor, minimum 1.5m depth, garden area carved from plot. Low priority → maximise built-up area instead. |
| 54 | Do you want a dedicated dining area for formal meals, separate from everyday eating? | YES/NO | V2 | rooms.has_formal_dining | Formal dining → separate room or defined zone. Everyday eating → breakfast counter or combined dining. Feeds into dining table design algorithm (Ch. 33). |
| 55 | How do you feel about open-plan living — kitchen, dining, and living all flowing together — versus separate defined rooms? | MCQ | V1 | layout.open_plan_preference | Strong preference for open plan → structural beams must span wider openings (higher cost). Separate rooms preferred → standard column-to-column spans. Locked — structural decision embedded in layout. |
| 56 | Is storage a big concern for your family? Do you tend to accumulate a lot of things? | MCQ | V1 | layout.storage_priority | High storage → wardrobe in every bedroom, under-stair storage, utility room, additional loft provision. Low → standard allocation. Drives Track C furniture placement scoring. |
| 57 | How much privacy do you want between bedrooms? (should children's bedrooms be near parents', or on a separate floor/wing) | MCQ | V2 | layout.bedroom_privacy_preference | Drives bedroom cluster logic in layout algorithm. Near = shared bathroom acceptable. Separate = each floor gets independent bathroom cluster. |
| 58 | Do you want the master bedroom to have a private balcony or sit-out? | YES/NO | V2 | rooms.master_bedroom.has_private_balcony | Private balcony → master bedroom placed on external wall with balcony cutout. Affects room layout algorithm placement priority. |
| 59 | Do you want a dedicated TV wall / entertainment wall in the living room? | YES/NO | V2 | rooms.living_room.has_tv_wall | Track C: TV wall = feature wall. Affects furniture arrangement — sofa axis aligned opposite TV wall. Drives electric point placement (Track D MEP_EL). |
| 60 | How do you prefer your kitchen to face — towards the garden, towards the road, or does it not matter? | MCQ | V2 | rooms.kitchen.preferred_orientation | Vastu: kitchen ideally South-East. Practical: faces garden for natural light and ventilation. Drives room placement priority in layout algorithm. |
| 61 | Do you want a separate entrance for the kitchen / service area (for groceries, waste, domestic help)? | YES/NO | V2 | layout.has_service_entrance | Service entrance → separate door in site plan, service corridor or utility link. Common in larger homes and when servant quarters are planned. |
| 62 | What height do you prefer for your ceilings? (standard ~10ft, tall ~12ft, double height in some spaces) | MCQ | V2 | building.ceiling_height_preference | Double height → slab at different level, more structural steel. 12ft standard → slab height adjustment. Drives beam sizing and overall building height (affects setback rules in some municipalities). |
| BLOCK E — VASTU & BELIEFS — Questions 63–69 | BLOCK E — VASTU & BELIEFS — Questions 63–69 | BLOCK E — VASTU & BELIEFS — Questions 63–69 | BLOCK E — VASTU & BELIEFS — Questions 63–69 | BLOCK E — VASTU & BELIEFS — Questions 63–69 | BLOCK E — VASTU & BELIEFS — Questions 63–69 |
| 63 | Is Vastu Shastra important to your family? (strict compliance, general guidance, or not important) | MCQ | V1 | preferences.vastu_compliance_level | Strict → main entrance, kitchen, pooja room, master bedroom, staircase, water bodies all governed by Vastu rules. Moderate → best effort. None → disregard Vastu rules entirely. One of the biggest drivers of room placement. |
| 64 | If Vastu compliance conflicts with your layout preference, which takes priority? | MCQ | V2 | preferences.vastu_vs_layout_priority | Vastu wins → AI places rooms per Vastu even if less efficient. Layout wins → Vastu advisory shown but not enforced. User decides upfront — avoids conflict surprises later. |
| 65 | Is there a specific main entrance direction that your family considers auspicious or inauspicious? | MCQ | V2 | preferences.auspicious_entrance_direction | Some families avoid South-facing entrance regardless of Vastu standard rules. Captures individual belief beyond general Vastu framework. |
| 66 | Do you have any belief about which room should not be above which? (e.g. bedroom not above pooja room, kitchen not above bedroom) | FREE | V2 | preferences.vertical_stacking_beliefs | Multi-floor specific. Rare but deeply held when it exists. If specified: layout algorithm adds a vertical stacking constraint for the affected rooms. |
| 67 | Is there a specific number of steps for the staircase that you consider auspicious? | FREE | V2 | preferences.auspicious_stair_count | Vastu tradition: odd number of steps preferred. Some families specify 17, 21 etc. Structural staircase algorithm can accommodate within reason — advisory if structurally impractical. |
| 68 | Do you want a tulsi (holy basil) planting area or a small courtyard? | YES/NO | V2 | preferences.has_tulsi_spot | North-East placement per Vastu. Small cutout in site plan or dedicated planter in balcony. Informs site plan and exterior design. |
| 69 | Are there any other beliefs or family traditions that should influence the design? (please describe) | FREE | V2 | preferences.custom_beliefs_notes | Free-text field. Stored as a note. Reviewed by AI in Track B for anything that can be structurally or spatially accommodated. Remainder flagged for user acknowledgement. |
| BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 | BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 | BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 | BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 | BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 | BLOCK F — MATERIALS & FINISHES  (Quality, Style, Preferences) — Questions 70–81 |
| 70 | What quality level of finishes are you aiming for? (basic functional, good mid-range, premium, luxury) | MCQ | V2 | interior.finish_quality_tier | Maps directly to Track C material library tier: Basic = Rs.30–60/sqft tile, Standard = Rs.80–150, Premium = Rs.200–400, Luxury = Rs.500+. Sets the base tier for all material recommendations. |
| 71 | For flooring, do you prefer tiles, marble, wood, or something else? Any strong preferences or things you definitely don't want? | FREE | V2 | interior.flooring_preference | Track C material selection input. Strong preference → lock to that category. 'No marble' → exclude marble from recommendations. Used by material scoring algorithm (Ch. 25). |
| 72 | For kitchen countertop, what material appeals to you? (granite, quartz, marble, Corian, stainless steel) | MCQ | V2 | rooms.kitchen.countertop_material | Kitchen design algorithm (Ch. 31) uses this to spec counter height, edge profile, joint design. Also drives BOQ pricing. |
| 73 | What exterior finish do you prefer for your home? (textured paint, smooth paint, stone cladding, exposed brick, combination) | MCQ | V2 | exterior.finish_preference | Track C exterior elevation treatment. Climate advisory triggered: textured paint in hot-dry climate → algae risk advisory (ADV_LOW_MAIN_001). Drives Track B visual description of exterior. |
| 74 | For windows, do you prefer aluminium frames, UPVC, wooden, or steel? Any size/style preferences? | MCQ | V2 | interior.window_frame_preference | Track C window schedule. Climate note: aluminium in hot-dry = heat gain. UPVC = better insulation. Wooden = aesthetic but maintenance-heavy in humid zones. |
| 75 | Do you want grills on windows and balconies? (security grills, decorative grills, or none) | MCQ | V2 | interior.grill_preference | Security grills → Track D MEP_SEC note. Balcony grills → Track A elevation drawing spec. Decorative only → Track C elevation design element. |
| 76 | For the main door, do you have a preference? (solid wood, engineered wood, steel, modern flush) | MCQ | V2 | interior.main_door_preference | Main door is a visual centrepiece — especially important in North/East facing homes. Drives Track C elevation feature and Track B description. |
| 77 | Do you want false ceilings? If so, in which rooms? | MULTI | V2 | interior.false_ceiling_rooms[] | Track C: false ceiling = ceiling design element per room. Also affects Track D: AC ducts and electrical conduit run in false ceiling void. Co-ordination with MEP is critical (Ch. 36.6). |
| 78 | Do you prefer warm colours (creams, beiges, terracotta) or cool colours (whites, greys, blues) for the interior? | MCQ | V2 | interior.colour_temperature_preference | Seeds Track C Colour Selection Engine (Ch. 28). Warm vs cool is the first filter in the colour algorithm — eliminates half the palette immediately. |
| 79 | Do you have a preference for the kitchen cabinet finish? (glossy lacquer, matte, wooden veneer, laminate, PU painted) | MCQ | V2 | rooms.kitchen.cabinet_finish | Modular kitchen algorithm (Ch. 31) uses this for cabinet elevation design. Also drives BOQ pricing (PU painted = 2× laminate cost approximately). |
| 80 | Are there any materials you are allergic to, or that your family specifically avoids? (e.g. certain paints, adhesives, carpeting) | FREE | V2 | interior.material_exclusions[] | Health and lifestyle filter. Excludes specified materials from all Track C recommendations. Flagged in material spec sheet as 'excluded per user requirement'. |
| 81 | Do you want eco-friendly or sustainable materials? (fly ash bricks, AAC blocks, low-VOC paint, recycled material) | MCQ | V2 | preferences.sustainability_level | Sustainability preference drives structural material selection (AAC vs red brick → cost, thermal, weight difference) and Track C material library filter. |
| BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 | BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 | BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 | BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 | BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 | BLOCK G — SERVICES & TECHNOLOGY  (Electrical, Plumbing, Smart Home) — Questions 82–93 |
| 82 | How many air conditioners are you planning? In which rooms? | MULTI | V2 | mep.ac_rooms[] | Track D MEP: AC conduit pre-laying, outdoor unit positions, copper pipe routing, electrical 16A circuit per unit. One of the most impactful MEP planning decisions. |
| 83 | Do you want a centralised water heating system (solar + electric backup, or gas geyser) or individual geysers per bathroom? | MCQ | V2 | mep.water_heating_type | Centralised → hot water riser pipe, solar panel roof space allocation, insulated pipe spec. Individual → separate 15A geyser point per bathroom. Affects MEP_WS drawing significantly. |
| 84 | Do you want a rainwater harvesting system? (mandatory if plot >200sqm in Gujarat) | YES/NO | V2 | mep.has_rwh | Track D MEP_RWH drawing. Legal requirement check (ADV_LEGAL_001). If plot >200sqm in Gujarat, AI flags this as mandatory regardless of user preference. |
| 85 | Do you want CCTV cameras? If yes, how many and where? (main gate, parking, entry, perimeter) | MCQ | V2 | mep.cctv_count, mep.cctv_positions[] | Track D MEP_SEC. Conduit pre-laying in columns and walls before plaster. DVR room location. Power point for each camera position. |
| 86 | Do you want a video door phone / smart doorbell? | YES/NO | V2 | mep.has_video_door_phone | 2-wire or IP-based. Conduit from gate camera to indoor unit (typically kitchen or master bedroom). Track D MEP_SEC. |
| 87 | Do you want provisions for solar panels on the rooftop? | MCQ | V2 | mep.solar_provision | Conduit only now → Rs. 400. Panels later → conduit + structural load check (150kg per panel approximately). Full system now → MEP_EL solar circuit + net metering advisory. |
| 88 | Do you want an EV charging point in the parking area? | YES/NO | V2 | mep.has_ev_charging | 32A dedicated circuit from DB. Conduit cast in slab before floor is laid. Rs. 800 now vs Rs. 6,000–12,000 later. ADV_ELEC_002 advisory. High conversion add-on. |
| 89 | Do you want a home automation / smart home system? (light control, curtain motor, mood scenes, app control) | MCQ | V2 | mep.smart_home_level | Basic (conduits only) → 20mm conduit in each room for future smart switch wiring. Standard → smart switches, single-app control. Full → KNX/Zigbee backbone, HVAC integration, voice control. |
| 90 | Do you want a generator / inverter backup? For how many circuits? | MCQ | V2 | mep.backup_power_type | Generator → changeover switch in DB, acoustic enclosure in site plan, fuel tank space. Inverter → battery room, UPS circuit design. Affects DB schedule in MEP_DB significantly. |
| 91 | What is your water source? (municipal supply, borewell, or both) | MCQ | V2 | mep.water_source | Both → dual supply manifold, separate overhead tank for each source. Municipal only → standard OHT. Borewell only → submersible pump spec, rising main design. Drives MEP_WS drawing. |
| 92 | How many overhead water storage tanks do you need, and what total capacity? | NUM | V2 | mep.water_tank_capacity_litres | Minimum = 135 litres/person/day (IS 1172). For 4 people + 1 day storage = 540L minimum. Roof structural load = 1kg per litre. Drives roof slab load calculation note in Track A. |
| 93 | Do you want a fire detection system? (smoke detectors, heat detectors, fire extinguishers at key points) | MCQ | V2 | mep.fire_safety_level | Residential: smoke detector per floor minimum. Commercial: full IS 2189 fire detection system. Track D MEP_FIRE drawing. Insurance advisory if no system. |
| BLOCK H — SECURITY & PRIVACY — Questions 94–99 | BLOCK H — SECURITY & PRIVACY — Questions 94–99 | BLOCK H — SECURITY & PRIVACY — Questions 94–99 | BLOCK H — SECURITY & PRIVACY — Questions 94–99 | BLOCK H — SECURITY & PRIVACY — Questions 94–99 | BLOCK H — SECURITY & PRIVACY — Questions 94–99 |
| 94 | How important is security to you? (basic locks, security grills + good locks, full CCTV + alarm, guard provision) | MCQ | V2 | preferences.security_level | Sets overall security tier. Drives compound wall height, gate type, CCTV count suggestion, alarm system advisory. High security → guard room in site plan. |
| 95 | Do you want a boundary compound wall? What height and finish? | MCQ | V2 | exterior.compound_wall_type | Height check against local bylaws (Gujarat: max 1.5m front, 2.1m side/rear without permission). Finish: plaster + paint, stone cladding, pre-cast. Affects site plan and BOQ. |
| 96 | Do you want an electric gate or manual gate? Sliding or swing? | MCQ | V2 | exterior.gate_type | Electric gate → motor point, access control conduit. Sliding vs swing → space requirement on plot. Affects site plan driveway layout. |
| 97 | Do you want privacy screens or frosted glass on any specific windows? (road-facing bathroom, bedroom near neighbour) | FREE | V2 | interior.privacy_glass_notes | Track C window schedule note. Road-facing bathroom → frosted glass mandatory. Near-neighbour bedroom → obscure glass or high sill advisory. |
| 98 | Do you want the home to be visible from the road, or would you prefer privacy screening (trees, compound wall, screen wall)? | MCQ | V2 | exterior.visibility_preference | Visible → open compound, low boundary, welcoming approach. Private → higher compound wall, screening trees in landscape plan, offset entrance. |
| 99 | Do you want a safe / vault room or a concealed storage area? | YES/NO | V2 | interior.has_safe_room | Safe room → concealed door, reinforced wall, additional structural support if heavy vault. Drives Track C room placement as a hidden/low-visibility location. |
| BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 | BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 | BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 | BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 | BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 | BLOCK I — CONDITIONAL QUESTIONS  (Asked only when triggered by earlier answers) — Questions 100–107 |
| 100 | You mentioned elderly family members — do you want a bedroom on the ground floor specifically for them? | YES/NO | COND | rooms.ground_floor_bedroom_required | Triggered by Q6 (elderly = yes). Locks ground floor bedroom allocation. Drives staircase placement away from this bedroom. Grab bar advisory issued. |
| 101 | You mentioned a home theatre / AV room — how serious is this? (casual movie nights, dedicated audiophile setup, or in-ceiling surround sound) | MCQ | COND | lifestyle.av_room_spec | Triggered by Q52 (hobby: home theatre). Casual → just a large TV wall, dark paint. Serious → in-ceiling speaker conduit, projector mount point, acoustic treatment spec, blackout provision. |
| 102 | You mentioned a gym space — are you thinking of heavy free weights and squat racks, or lighter cardio equipment? | MCQ | COND | lifestyle.gym_equipment_type | Triggered by Q52 (hobby: gym). Heavy weights → floor load advisory (squat rack + plates = 500–800kg concentrated load). Structural engineer review advisory. Cardio only → standard floor load. |
| 103 | You want solar panels — do you want them designed into the rooftop now with wiring, or just a structural provision for later? | MCQ | COND | mep.solar_design_scope | Triggered by Q87 (solar = yes). Full system now → MEP_EL solar circuit, inverter room, net metering advisory. Provision only → structural load note + conduit only. |
| 104 | You are building a G+2 or higher — do you want a lift shaft provision, even if you don't install the lift now? | YES/NO | COND | building.has_lift_provision | Triggered when floor_count >= 3. Lift shaft is structural — a 1.5m × 1.5m void in every slab. Structural and architectural impact. Locked field if yes. Rs. 40,000–60,000 now vs R. 3L+ to cut slab later. |
| 105 | You want a basement — is it for parking, storage, a home theatre, or a combination? | MCQ | COND | building.basement_use | Triggered if parking = basement (Q43). Basement use drives ceiling height (parking = 2.4m min, theatre = 3m+), waterproofing spec, ventilation requirement, fire safety if occupied space. |
| 106 | You mentioned the plot is in a flood-prone area — are you open to raising the plinth height above the standard 450mm? (600mm, 750mm, or higher) | MCQ | COND | plot.plinth_height_mm | Triggered by Q30 (flood risk = yes). Higher plinth → step at entrance (accessibility issue for elderly per Q6). AI flags this conflict and asks user to prioritise flood protection vs accessibility. |
| 107 | You want a shared wall with a neighbour — have you discussed and agreed on a party wall arrangement? Is there a mutual agreement in writing? | YES/NO | COND | plot.party_wall_agreement | Triggered by Q27 (adjacent structure = shares wall). Party wall without agreement = legal risk. AI issues advisory: get written agreement and notify municipality. Does not block design — advisory only. |


# Question Skipping Logic
ArchAI does not ask all 107 questions to every user. The conversation engine uses a skip-ahead system — earlier answers unlock, skip, or pre-fill later questions. A typical user answers 60–75 questions. A simple project (single floor, no Vastu, no special requirements) may need as few as 45. A complex multi-floor project with Vastu, home theatre, and EV charging may reach all 107.


| Q# | If answer is | Then skip | Reason |
| --- | --- | --- | --- |
| Q5 | Own residential use only | Q42 (servant quarters) | Commercial use is the primary trigger for servant quarters question |
| Q6 | No elderly, no differently-abled | Q100 (ground floor bedroom) | Conditional Q100 only relevant if Q6 = yes |
| Q7 | No future growth expected | Q104 (lift shaft provision consideration) | Future floors only relevant if growth expected or floor count already G+2+ |
| Q8 | No WFH | Study room emphasis in Q40 | Study room still asked but not pushed as hard |
| Q11 | Holiday / second home | Some lifestyle Qs (Q50–Q55 abridged) | Second home has simpler lifestyle requirements — AI shortens V2 for second homes |
| Q16 | Still planning, no plot yet | Q19–Q30 (plot dimensions) | Cannot enter plot data if plot not purchased — these Qs deferred or entered as estimates |
| Q43 | No parking needed | Q105 (basement use) | Basement Q only triggered if parking = basement |
| Q52 | No hobby mentioned | Q101, Q102 (AV room, gym spec) | Conditional Qs only if hobby declared in Q52 |
| Q63 | Vastu not important | Q64–Q69 (all Vastu Qs) | Entire Vastu block skipped if user says not important — saves 6–7 questions |
| Q82 | No AC planned | AC-related sub-questions | No AC = no MEP AC circuit questions |
| Q87 | No solar | Q103 (solar design scope) | Solar scope Q only if Q87 = yes |
| Q94 | Basic security only | Q95–Q99 abridged | Full security block only for medium/high security preference |


# Natural Conversation Flow — AI Behaviour Notes
## How ArchAI groups and phrases questions
- ArchAI never fires questions in numbered list format. It has a conversation — 'Tell me about your family first...' transitions naturally into Q3, Q4, Q6, Q7 in one flowing exchange.
- Related questions are clustered: family size (Q3) → age groups (Q4) → elderly/disabled (Q6) → future growth (Q7) → WFH (Q8) all flow in one family-context block.
- The AI confirms understanding before moving on: 'So you have a family of 5 — two adults, one teenage child, and your parents who are elderly. Is that right?' This confirmation is the mini-V2 within V1.
- Vague answers are followed up immediately: if the user says 'medium budget', ArchAI asks 'Could you give me a rough number — are we talking Rs. 30 lakhs, Rs. 50 lakhs, or Rs. 1 crore range?' before moving on.
- Numbers with unit ambiguity are always clarified: '30 × 40 — is that in feet or metres? That's a big difference!' This prevents the most common data entry error.

## Language handling
- After Q15 (language preference), the AI switches completely for all subsequent questions. Hindi/Gujarati mode uses natural spoken phrasing, not formal translation.
- Technical terms are always explained in the user's language: 'seismic zone' becomes 'bhookamp zone' in Hindi with a brief explanation of what it means for their home.
- Numbers, dimensions, and plot sizes are always confirmed in both units when the user might be confused: 'Your plot is 12 × 9 metres — that's about 40 × 30 feet, roughly 3,600 sqft of plot area.'

## Handling 'I don't know' answers
- Soil type (Q22): 'No worries — I'll use medium soil as the starting assumption, which is the safe default. I'll add a note reminding you to get a soil test done before construction starts.'
- FSI (Q28): 'Leave that with me — I'll calculate the allowed FSI from your city, road width, and plot area using the local rules. You just confirm later if it looks right.'
- Budget (Q44): 'If you're not sure, give me a comfortable upper limit — we can always optimise. Most 4BHK G+1 homes in Ahmedabad come in between Rs. 45–70 lakhs for mid-range finishes.'
- Vastu specifics (Q65–Q68): 'If you're not sure about specific rules, I'll apply the standard Vastu framework — which covers entrance, kitchen, master bedroom, and pooja room direction. You can review and adjust after I show you the layout.'

## V1 to V2 Transition
V1 ends when the following are confirmed: city/location, plot dimensions, floor count, BHK count, bathroom count, and budget. These 6 data points are the minimum needed to run the layout algorithm. The AI says:
*'I have everything I need to get started on your home layout. Before I do, I'd like to ask a few more questions about your preferences — how you want the home to feel, what materials you like, and what services you need. This will help me design something that's really right for your family, not just technically correct. Shall we continue?'*
V2 then runs through Blocks D–H at the user's pace. The user can say 'skip, just use defaults' for any block and ArchAI applies standard recommendations for that category, noted in the UPP as 'default — not user-specified'.

---

<!-- FILE 4: ArchAI_Ch5B_Conversation_Flow.docx -->

# ArchAI_Ch5B_Conversation_Flow.docx

**ArchAI — Conversation Flow Engine**
*Chapter 5B — How V1 & V2 Actually Work*
State machine, question sequencing, ambiguity handling, language switching, answer validation

# 5B.1 Overview — What the Conversation Engine Does
The conversation engine is the user-facing brain of ArchAI. It takes a blank session and, through a structured but natural conversation, fills the entire User Project Profile (UPP) JSONB object with verified, validated data — ready for the structural engine and Track A to consume.
It is NOT a chatbot that answers random questions. It is a goal-directed interview engine with a state machine underneath. Every exchange has a purpose: collect a specific UPP field, validate it, handle edge cases, and advance to the next state. The user experiences it as a warm, helpful conversation. The system underneath is executing a precise data collection protocol.


| What it feels like to the user | What is actually happening |
| --- | --- |
| Chatting with a knowledgeable friend who asks the right questions | State machine traversing a directed question graph, populating UPP fields |
| Getting helpful suggestions and explanations along the way | Ollama generating contextual responses from UPP state + question templates |
| Being understood even when answers are vague or in Hindi/Gujarati | NLP extraction layer parsing free-text answers into structured UPP values |
| Moving at their own pace, skipping things they don't care about | Skip-logic engine evaluating conditional gates before each question |
| Getting a summary of everything at the end before confirming | Confirmation Form (Ch. 6A) populated from completed UPP |


# 5B.2 Conversation State Machine
The conversation moves through 8 named states. Each state has an entry condition, a set of questions to complete, an exit condition, and a next state. The engine never skips a state — but within a state, individual questions can be skipped based on earlier answers.


| State | Name | Entry condition | Questions covered | Exit condition | Next state |
| --- | --- | --- | --- | --- | --- |
| S0 | GREETING | New session started | None — AI introduces itself and sets expectations | User sends first message | S1 |
| S1 | IDENTITY | S0 complete | Q1–Q2 (name, city) | name + city confirmed | S2 |
| S2 | FAMILY_AND_CONTEXT | S1 complete | Q3–Q18 (family, life stage, plot ownership, language) | All mandatory V1 context fields populated | S3 |
| S3 | PLOT_DATA | S2 complete | Q19–Q30 (dimensions, soil, orientation, slope) | plot.length_m + plot.width_m confirmed OR plot_ownership=planning with estimates | S4 |
| S4 | BUILDING_SCOPE | S3 complete | Q31–Q46 (floors, BHK, rooms, budget, parking) | floor_count + bedroom_count + bathroom_count + budget confirmed | S5 |
| S5 | LIFESTYLE_AND_FEEL | S4 complete | Q47–Q62 (lifestyle, preferences, feel, services scope) | All V2 preference fields collected or explicitly skipped | S6 |
| S6 | VASTU_AND_BELIEFS | S5 complete, or skipped if vastu=none | Q63–Q69 (Vastu, beliefs) | Vastu preference confirmed OR user said not important (skip) | S7 |
| S7 | MATERIALS_AND_MEP | S6 complete | Q70–Q99 (materials, finishes, services, security) + conditional Q100–Q107 | All remaining fields collected or skipped. Ollama sanity check passed. | S8 |
| S8 | CONFIRMATION_FORM | S7 complete + sanity check passed | Confirmation form rendered (Ch. 6A). No new questions — review only. | User clicks CONFIRM PROJECT | LOCKED → Track A queue |


# 5B.3 Question Delivery Engine
## 5B.3.1 Question Clustering
The engine never fires one question per message. It clusters 2–4 related questions into one natural message. Clustering rules:
- Questions in the same UPP sub-object (family.*) are clustered together
- Yes/No questions that are quick confirmations are stacked: 'Do you work from home? Do you have any pets? Any elderly family members?'
- Questions with large explanatory context are sent alone — they need the full response window
- After a cluster, the engine waits for the full response, then extracts all answers from that single message


| Example — S2 cluster (Q3, Q4, Q6, Q7 in one message)<br>AI: "Tell me a little about your family. How many people will be living in this home, and what are their rough ages? Also — do you have any elderly family members, or are you expecting the family to grow in the next few years?"<br>User: "We are 4 — me, my wife, my mom who is 70, and our 8-year-old daughter. We might have another child."<br>Engine extracts: family.total_occupants=4, family.age_groups=[adult, adult, elderly(70), child(8)], family.has_elderly=true, family.future_growth_expected=true<br>Conditional unlock: Q100 (ground floor bedroom for elderly) — added to S7 queue |
| --- |


## 5B.3.2 Answer Extraction — NLP Layer
User answers are rarely in the exact format the UPP expects. The NLP extraction layer (running via Ollama, temperature 0.1 for determinism) converts natural language answers into structured UPP values.


| User says | NLP extracts | UPP value stored | Confidence |
| --- | --- | --- | --- |
| "about 30 by 45" | 30 × 45, unit ambiguous | plot: {length_raw:'30', width_raw:'45', unit_ambiguous:true} → follow-up Q fired | LOW → clarify |
| "thirty by forty five feet" | 30ft × 45ft | plot.length_m=9.14, plot.width_m=13.72 | HIGH |
| "we have 4 people, parents are old" | 4 occupants, has_elderly=true | family.total_occupants=4, family.has_elderly=true | HIGH |
| "kuch zyada budget nahi hai, 40-50 lakh hoga" | Budget 40–50 lakh INR | project.budget_inr=4500000 (midpoint), budget_flexibility=low | HIGH |
| "North facing I think, the road is in front" | North facing, road in front | plot.road_facing_direction=north, plot.road_position=front | MED → confirm |
| "no vastu, we don't follow that" | Vastu not required | preferences.vastu_compliance_level=none → skip Q64–Q69 | HIGH |
| "G+1 with provision for one more floor" | 2 floors built + 1 future | building.floor_count=2, building.provision_extra_floor=true | HIGH |
| "not sure about soil, we haven't tested" | Soil type unknown | plot.soil_type=medium_assumed, plot.soil_test_done=false → advisory flag | DEFAULT |


## 5B.3.3 Confidence Scoring & Follow-up Logic
Every extracted value gets a confidence score (HIGH / MED / LOW). The engine's follow-up behaviour depends on this:


| Confidence | Engine behaviour | Example |
| --- | --- | --- |
| HIGH (>85%) | Accept value, store in UPP, move on. No follow-up. | "30 × 45 feet" → stored immediately as 9.14 × 13.72m |
| MED (60–85%) | Store as provisional. Confirm at end of cluster: 'Just to confirm — your plot is roughly 30 × 45 feet, north-facing. Is that right?' | Orientation guessed from 'road in front' statement |
| LOW (<60%) | Do not store. Fire immediate clarification question: 'Could you clarify — when you said 30 by 45, did you mean feet or metres?' | Ambiguous unit in plot dimensions |
| CONFLICT | Two answers in same session contradict each other. Flag both, ask user to confirm which is correct. | User says '3 bedrooms' in Q33 then '4BHK' in Q47 |


# 5B.4 Language Engine — Hindi / Gujarati / English
After Q15 (language preference), the conversation switches languages completely. The language engine operates in three modes:


| Mode | Trigger | AI response language | Technical terms | Documents output |
| --- | --- | --- | --- | --- |
| English | Q15 = English OR default | Full English | Standard English technical terms | English |
| Hindi | Q15 = Hindi | Hindi (Devanagari or Roman script per user preference) | Hindi equivalent where it exists, English term in brackets otherwise: 'नींव (Foundation)' | English |
| Gujarati | Q15 = Gujarati | Gujarati | Gujarati equivalent where it exists, English in brackets: 'પ્લોટ (Plot)' | English |


### Hindi / Gujarati Technical Glossary — Key Terms

| English term | Hindi | Gujarati | Used in questions |
| --- | --- | --- | --- |
| Plot / site | प्लॉट / ज़मीन | પ્લોટ / જમીન | Q2, Q19, Q20 |
| Foundation | नींव | પાયો | Q22, structural advisories |
| Floor / storey | मंज़िल / फ्लोर | મજલો | Q31 |
| Ground floor | भूतल / ग्राउंड फ्लोर | ભોંયતળિ | Q31, Q100 |
| Bedroom | शयनकक्ष / बेडरूम | બેડરૂમ / સૂવાની ઓરડો | Q33 |
| Bathroom / toilet | स्नानघर / शौचालय | બાથરૂમ / ટોઇલેટ | Q35 |
| Kitchen | रसोई / किचन | રસોડું | Q36, Q51 |
| Compound wall | बाउंड्री वॉल / परकोटा | કોમ્પાઉન્ડ વૉલ / ફળિયાની દીવાલ | Q95 |
| Vastu | वास्तु | વાસ્તુ | Q63–Q69 |
| Seismic zone | भूकंप ज़ोन | ભૂકંપ ઝોન | Q22 advisory |
| Plinth | प्लिंथ / चबूतरा | ચોતરો / પ્લિન્થ | Q30 advisory |
| Overhead tank | पानी की टंकी | પાણીની ટાંકી | Q92 |
| Bill of Quantities | सामग्री सूची / बजट सूची | સામગ્રી યાદી | BOQ references |
| Approval drawing | नक्शा मंज़ूरी | નકશો મંજૂરી | Track B advisory |
| Rainwater harvesting | वर्षा जल संचयन | વરસાદી પાણી સંગ્રહ | Q84 |


# 5B.5 Handling Difficult Answers — 12 Scenarios


| Scenario 1 — User is vague about budget<br>User: "Not too much, whatever is reasonable."<br>Engine: "Of course — and everyone's 'reasonable' is different! To give you the most useful design, I need a rough number. For context: a 3BHK G+1 in Ahmedabad with mid-range finishes typically runs Rs. 45–65 lakhs. Does that range work for you, or are you thinking higher or lower?"<br>Why: Anchoring with a real market reference helps users who genuinely don't know. It's not pushy — it's informative. |
| --- |



| Scenario 2 — User gives a number that fails sanity check<br>User: "Budget is Rs. 8 lakhs for a G+2."<br>Engine: "I want to make sure I understood correctly — Rs. 8 lakhs for a ground plus 2 floors? At current Ahmedabad rates, construction alone (without land) typically starts at Rs. 18–22 lakhs for a small G+0. Did you perhaps mean Rs. 80 lakhs, or is this for a specific scope I'm not accounting for?"<br>Why: Sanity check SAN_BUILD_001 fires. Engine doesn't call the user wrong — it assumes it misunderstood. Preserves trust. |
| --- |



| Scenario 3 — User contradicts themselves<br>Earlier: User said '3 bedrooms'. Later: User says 'we need 4BHK'.<br>Engine: "Quick check — earlier you mentioned 3 bedrooms, but now you're describing a 4BHK setup. Should I update the bedroom count to 4? I just want to make sure we're working with the right number before we go any further."<br>Why: CONFLICT confidence flag triggers. Engine surfaces the contradiction explicitly rather than silently overwriting. |
| --- |



| Scenario 4 — User asks ArchAI to decide for them<br>User: "You just decide everything, you're the expert."<br>Engine: "I appreciate the trust! I can absolutely suggest defaults for most things — but a few decisions really need to come from you, because they affect your daily life in ways I can't predict. Things like: how many bedrooms you need, whether Vastu matters to your family, and your budget. For everything else — materials, room sizes, technical specs — I'll make good recommendations and explain my reasoning."<br>Why: ArchAI must collect certain locked fields from the user. It cannot invent them. This response redirects while being warm. |
| --- |



| Scenario 5 — User skips a whole block ('just use defaults')<br>User: "Skip all the interior stuff, just make it look normal."<br>Engine: "Got it! I'll use a clean Contemporary style with neutral tones and standard mid-range finishes — it works well for most homes and is easy to modify later. I'll note this as 'default interior preferences' in your project. You can always revisit this before the final drawings are done."<br>UPP: interior.style_description_raw = 'default: contemporary neutral', interior.all_default = true<br>Why: Respecting the user's time. Defaults are well-chosen and documented. User can override in Track C before final output. |
| --- |



| Scenario 6 — User gives plot in an unusual format<br>User: "120 square yard plot."<br>Engine extracts: 120 sq yd = 100.33 sqm. Converts and confirms: "So your plot is 120 square yards — that's about 100 square metres, or roughly a 10 × 10 metre square plot. Does that sound right? If it's rectangular, what are the approximate length and width?"<br>Why: Square yard is common in older Indian land records. Engine converts and confirms, then asks for shape clarification. |
| --- |



| Scenario 7 — User mentions something not in the question bank<br>User: "I want a small mandir room AND a meditation room."<br>Engine: "That's a lovely idea — I'll note both. The mandir (pooja) room is already part of the standard plan. For the meditation room, I'll add it as an additional room to your layout — it'll be similar to a study room in terms of size and placement. Should I put it near the master bedroom for privacy, or somewhere quieter on an upper floor?"<br>UPP: rooms.has_pooja_room=true, rooms.custom_rooms=[{type:'meditation', placement_preference:'quiet/upper'}]<br>Why: Graceful handling of out-of-bank requests. UPP has a custom_rooms[] array for exactly this. |
| --- |



| Scenario 8 — User is nervous or overwhelmed<br>User: "This is all very complicated, I don't know anything about construction."<br>Engine: "That's completely fine — most people building their first home feel the same way. That's exactly what I'm here for. Let's take it one step at a time, and I'll explain everything as we go. You don't need to know anything about construction to answer my questions — I just need to know about your family and what you want your home to feel like. Ready to start with the basics?"<br>Why: Emotional state recognition. The engine detects overwhelm keywords and responds with reassurance before any further questions. |
| --- |



| Scenario 9 — User switches language mid-conversation<br>User switches from English to Hindi mid-conversation.<br>Engine: Detects language shift. Continues in Hindi from that point. Does not ask the user to switch back. Does not comment on the switch. Just follows.<br>UPP: user.preferred_language updated to 'hindi'. All subsequent prompts in Hindi.<br>Why: Forcing users to stay in a language they're not comfortable in is friction. ArchAI follows the user, not the other way. |
| --- |



| Scenario 10 — User provides information proactively (pre-answers)<br>User opens with: "I want a 4BHK G+1 on my 40×60 plot in Satellite, Ahmedabad. Budget is 70 lakhs."<br>Engine: Extracts all 5 data points immediately. Confirms: "Great start! Let me confirm what I got: 4BHK, G+1, plot 40×60 (feet I'm assuming — that's about 12×18 metres), in Satellite, Ahmedabad, budget Rs. 70 lakhs. Is that all correct?"<br>Engine then skips Q2, Q19, Q31, Q33, Q44 entirely and starts from Q3 (family size).<br>Why: Users who give rich opening messages should not be asked questions they already answered. Skip-ahead from opening message. |
| --- |



| Scenario 11 — User asks a question back to ArchAI<br>User: "What's the difference between AAC blocks and red brick? Which should I choose?"<br>Engine: Answers the question fully and concisely, then returns to the conversation state: "AAC blocks are lighter (saves 15–20% on column and beam steel), better thermal insulation, faster to lay, and slightly more expensive per unit. Red brick is traditional, widely available, and trusted by most local contractors in Gujarat. For Ahmedabad's hot-dry climate, AAC's thermal advantage is real. I'd recommend AAC unless your contractor specifically advises against it. Now — back to your home: do you have a preference, or shall I go with AAC as the default?"<br>Why: ArchAI is helpful, not rigid. It answers questions, then brings the conversation back to the collection goal. |
| --- |



| Scenario 12 — User wants to go back and change something<br>User: "Actually wait, I said 3 bathrooms but I meant 2."<br>Engine (if still in V2, before confirmation form): "No problem — updating bathroom count to 2. And just so you know, I'll adjust the plumbing layout suggestion accordingly. Anything else you'd like to change while we're at it?"<br>Engine (if confirmation form already submitted — locked): Directs to Strike 1 free change flow (Ch. 6A.4).<br>Why: Before lock = free edit, always. After lock = governed by Ch. 6A three-strike policy. Engine enforces this boundary consistently. |
| --- |


# 5B.6 V1 → V2 Handoff Message
When S4 (building scope) is complete, the engine delivers a handoff message before starting S5. This message serves three purposes: summarise what was collected, set expectations for V2, and give the user an opt-out if they want to proceed with defaults.


| V1 → V2 Handoff (English version)<br>"Perfect — I have your project basics. Here's what I have so far:"<br>• Plot: 12 × 18 metres (40 × 60 ft), North-facing, Satellite, Ahmedabad<br>• Building: G+1 residential, 4BHK, 3 bathrooms, 1 kitchen, covered parking for 1 car<br>• Budget: Rs. 70 lakhs \| Soil: Medium (assumed — soil test recommended)<br>"Now I'd like to ask about how you want your home to feel — your lifestyle, preferences, materials, and services. This helps me design something that works for your family's life, not just the technical requirements."<br>"These questions take about 10–15 minutes. You can answer in as much or as little detail as you like — I'll use sensible defaults for anything you skip. Shall we continue?" |
| --- |


Hindi version delivered if user.preferred_language = hindi. Gujarati version if gujarati. The UPP summary bullets are always populated from actual UPP values — never hardcoded.

# 5B.7 V2 Completion & Pre-Lock Sanity Check
When all S5–S7 states are complete (or explicitly skipped), the engine runs the Ollama sanity check (9 rules from Ch. 6A.7) before transitioning to S8 (Confirmation Form).


| Sanity check result | Engine action |
| --- | --- |
| All clear — no flags | Transition immediately to S8. Show Confirmation Form. |
| 1–2 flags, all LOW severity | Show flags inline above the Confirmation Form with Edit buttons. User can acknowledge and proceed. |
| Any HIGH severity flag (soil+seismic+floors, budget impossibly low) | Block transition. Show flags prominently. Require user to either edit the flagged field or explicitly type 'I confirm this is correct' before the form is shown. |
| System error in sanity check | Log error. Allow user to proceed with a note: 'Automatic checks could not complete. Please review your inputs carefully before confirming.' |


# 5B.8 Default Value Stack — When User Skips Questions
Every V2 question has a default value. When a user skips a question or a full block, these defaults are applied and flagged in the UPP as user_specified=false. The Track C and Track D engines treat user_specified=false fields as 'soft' — they can be overridden by the optimisation algorithm if the default conflicts with other confirmed preferences.


| Block skipped | Defaults applied | UPP flag |
| --- | --- | --- |
| Block D — Lifestyle & Feel | Contemporary style, natural light priority = 3/5, entertaining = occasional, open plan = moderate preference | interior.all_default=true |
| Block E — Vastu | No Vastu applied | preferences.vastu_compliance_level='none_assumed' |
| Block F — Materials | Mid-range finishes (Rs. 80–150/sqft tile), vitrified tile flooring, granite countertop, aluminium windows, smooth exterior paint | interior.finish_default=true |
| Block G — Services | 2 AC points (master bedroom + living), individual geysers, no RWH, no CCTV, no smart home, 1000L OHT | mep.all_default=true |
| Block H — Security | Standard locks, no CCTV, 1.5m compound wall, manual swing gate | preferences.security_default=true |


# 5B.9 Database Schema — Conversation Engine Tables

### conversation_sessions table

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK | Unique session ID |
| project_id | FK \| null | Links to projects table once project is created (after S1) |
| user_id | FK \| null | Links to users table if logged in. Null for guest sessions. |
| current_state | enum | S0 \| S1 \| S2 \| S3 \| S4 \| S5 \| S6 \| S7 \| S8 \| LOCKED |
| language | enum | english \| hindi \| gujarati — updated when Q15 answered or mid-conversation switch detected |
| upp_snapshot | JSONB | Current UPP state at time of last message. Updated after every AI response. |
| question_queue | JSONB array | Ordered list of pending questions. Updated as questions are answered, skipped, or added by conditional triggers. |
| skip_log | JSONB array | Questions skipped with reason: {q_id, reason, skipped_at} |
| conflict_log | JSONB array | Contradictions detected: {field, value_a, value_b, resolved_to, resolved_at} |
| sanity_flags | JSONB array | Flags from sanity check: {rule_code, severity, acknowledged, acknowledged_at} |
| started_at | timestamp |  |
| v1_completed_at | timestamp | When S4 was completed |
| v2_completed_at | timestamp | When S7 was completed |
| confirmed_at | timestamp | When user submitted Confirmation Form |


### conversation_messages table

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK |  |
| session_id | FK | Links to conversation_sessions |
| role | enum | user \| assistant |
| content | text | Full message text |
| language_detected | enum \| null | Language of this specific message (user messages only) |
| questions_asked | string[] \| null | Q IDs included in this assistant message (e.g. ['Q3','Q4','Q6']) |
| fields_extracted | JSONB \| null | UPP fields extracted from this user message: {field: value, confidence: HIGH\|MED\|LOW} |
| extraction_model | string \| null | Ollama model used for NLP extraction for this message |
| created_at | timestamp |  |


# 5B.10 Build Phase Implementation Plan

| Phase | Conversation engine scope | What works | What's placeholder |
| --- | --- | --- | --- |
| F1 (done) | Manual question flow prototype | Questions asked in sequence via basic chat UI. User types answers. | No NLP extraction — developer manually populates UPP from answers |
| F2 (next) | Ollama NLP extraction + state machine | NLP extracts UPP fields from free text. State machine tracks S0–S8. Skip logic works. Language detection works. Confidence scoring works. | No real-time DB. UPP stored in session memory only. Sanity check as Python function (hardcoded rules). |
| F3 | Full DB integration + language switching | All tables live. Hindi/Gujarati responses generated by Ollama. Conflict detection active. Confirmation form rendered from live UPP. | Gujarati glossary may need manual tuning. Complex contradictions may need edge case handling. |
| F4 | Refinement + training data | Training corpus built from real sessions. NLP accuracy improves from conversation logs. Extraction model fine-tuned on ArchAI-specific terminology. | Edge case handling for very unusual projects (commercial, very large plots, non-standard room types). |
| F5 | Voice input (future) | Voice-to-text input for mobile users. Same NLP extraction layer underneath. Language auto-detected from speech. | Not in college project scope — post-commercial launch feature. |


---

<!-- FILE 5: ArchAI_Ch5C_NLP_Extraction.docx -->

# ArchAI_Ch5C_NLP_Extraction.docx

**ArchAI**
**Chapter 5C — NLP Extraction Layer**
*Exact Ollama prompts for every answer type · Confidence scoring · Fallback chains*

# 5C.1 Overview — The NLP Extraction Layer
When a user sends a message in the V1/V2 conversation, the NLP extraction layer converts their natural language answer into a structured UPP field value. This layer runs after every user message and is the core intelligence that makes ArchAI feel conversational rather than form-like.
The extraction layer uses Ollama (Llama 3 8B, temperature 0.05 for near-deterministic output) and operates on a two-pass system:
- Pass 1 — Extraction: Convert the raw user message into structured JSON with confidence scores.
- Pass 2 — Validation: Check extracted values against field-specific rules (range, type, unit). Flag violations.
Every extraction prompt follows a strict format — system prompt defining the task + few-shot examples + the live user message. The model is instructed to return only JSON, never prose.


| Answer type | Questions | Extraction complexity | Prompt strategy |
| --- | --- | --- | --- |
| NUM — numeric | Q3 (occupants), Q19 (plot dims), Q33 (bedrooms), Q35 (bathrooms), Q44 (budget), Q92 (water tank) | Medium — must handle units, ranges, written numbers, Hindi/Gujarati numerals | Unit normalisation + range validation |
| MCQ — single choice | Q5 (use type), Q10 (reason), Q21 (orientation), Q31 (floors), Q63 (Vastu), Q70 (finish quality) | Low — match user answer to one of N options | Fuzzy match to option list |
| YES/NO | Q6, Q7, Q8, Q9, Q23, Q24, Q28, Q29, Q30, Q32, Q34, Q38–Q43, Q68, Q84–Q90, Q99 | Low — binary with ambiguity handling | Binary classification with uncertainty flag |
| FREE text — style/mood | Q47, Q48, Q52, Q69 | High — open-ended, culturally rich, multilingual | Style signal extraction with keyword taxonomy |
| FREE text — factual | Q1 (name), Q2 (city), Q12 (timeline), Q22 (soil), Q80 (exclusions) | Medium — entity extraction from prose | Named entity recognition + normalisation |
| MULTI-select | Q77 (false ceiling rooms), Q82 (AC rooms), Q85 (CCTV positions), Q89 (smart home) | Medium — list of items from prose | Set extraction with deduplication |
| SCALE 1–5 | Q49 (natural light), Q53 (outdoor space) | Low — map verbal expression to 1–5 | Sentiment-to-scale mapping |
| Unit conversion | Plot dimensions (feet/metres/gaj/sq yard), budget (lakh/crore/number) | High — Indian unit variants are diverse | Unit detection + conversion table |
| Contradiction detection | Any answer that conflicts with a prior UPP field | High — requires context of full UPP | Cross-field consistency check |



# 5C.2 Master System Prompt
This system prompt is included at the start of every extraction call. It defines the extraction agent's role, output format, and rules.


| OLLAMA PROMPT — MASTER SYSTEM PROMPT — included in all extraction calls<br>──────────────────────────────────────────────────────────────────────────────────────────<br>You are ArchAI's data extraction agent. Your job is to extract structured information<br>from a user's conversational message in the context of a home design project.<br>RULES:<br>1. Return ONLY valid JSON. Never return prose, explanations, or markdown.<br>2. For every extracted field, include a confidence score: HIGH (>85%), MED (60-85%), LOW (<60%).<br>3. If you cannot extract a value with at least LOW confidence, return null for that field.<br>4. The user may write in English, Hindi, or Gujarati. Handle all three.<br>5. Indian number formats: 'lakh' = 100,000. '1.5 crore' = 15,000,000. '45L' = 4,500,000.<br>6. Indian measurement: '1 gaj' = 0.836 sqm. '1 sq yard' = 0.836 sqm. '1 sqft' = 0.0929 sqm.<br>7. Dimensions in feet: multiply by 0.3048 to get metres.<br>8. Never invent values. Never guess beyond LOW confidence.<br>9. If the user expresses uncertainty ('I think', 'maybe', 'not sure'), lower confidence to MED or LOW.<br>10. Return only the fields relevant to the extraction task specified in the user prompt. |
| --- |



# 5C.3 Extraction Prompts by Type

## 5C.3.1 Numeric Extraction — Plot Dimensions

| OLLAMA PROMPT — NUM — Plot dimensions (Q19)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract plot length and width from the user's message.<br>The user may give dimensions in: feet, metres, gaj, sq yards, or as a total area.<br>If units are ambiguous, flag unit_ambiguous: true.<br>EXAMPLES:<br>User: '30 by 45'         → {length_raw:30, width_raw:45, unit:'unknown', unit_ambiguous:true, confidence:'LOW'}<br>User: '30 × 45 feet'     → {length_m:9.14, width_m:13.72, unit:'feet', unit_ambiguous:false, confidence:'HIGH'}<br>User: '12 by 18 metre'   → {length_m:12, width_m:18, unit:'metres', unit_ambiguous:false, confidence:'HIGH'}<br>User: '120 gaj'          → {area_sqm:100.3, unit:'gaj', unit_ambiguous:false, shape_unknown:true, confidence:'MED'}<br>User: 'teen hazaar sqft' → {area_sqft:3000, unit:'sqft', unit_ambiguous:false, shape_unknown:true, confidence:'HIGH'}<br>User: 'मेरा प्लॉट 40×60 है' → {length_raw:40, width_raw:60, unit:'unknown', unit_ambiguous:true, confidence:'MED'}<br>OUTPUT FORMAT:<br>{<br>'length_m': number \| null,<br>'width_m': number \| null,<br>'length_raw': number \| null,<br>'width_raw': number \| null,<br>'area_sqm': number \| null,<br>'area_sqft': number \| null,<br>'unit': 'feet' \| 'metres' \| 'gaj' \| 'sqft' \| 'unknown',<br>'unit_ambiguous': boolean,<br>'shape_unknown': boolean,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>USER MESSAGE: {user_message} |
| --- |



| EXPECTED RESPONSE — Plot dimensions — unit ambiguous case<br>User: '30 by 45'<br>Response:<br>{<br>'length_m': null,<br>'width_m': null,<br>'length_raw': 30,<br>'width_raw': 45,<br>'unit': 'unknown',<br>'unit_ambiguous': true,<br>'shape_unknown': false,<br>'confidence': 'LOW'<br>}<br>→ Triggers follow-up: 'Is that in feet or metres? 30×45 metres would be a very large plot!' |
| --- |



| OLLAMA PROMPT — NUM — Budget extraction (Q44)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract the construction budget from the user's message.<br>The budget may be expressed in: numbers, lakhs, crores, or a range.<br>EXAMPLES:<br>User: '45 lakh'           → {amount_inr:4500000, is_range:false, flexibility:null, confidence:'HIGH'}<br>User: 'between 40 and 60' → {amount_inr:5000000, range_min:4000000, range_max:6000000, is_range:true, confidence:'HIGH'}<br>User: '1.5 crore'         → {amount_inr:15000000, is_range:false, confidence:'HIGH'}<br>User: '45L'               → {amount_inr:4500000, is_range:false, confidence:'HIGH'}<br>User: 'not too much'       → {amount_inr:null, is_range:false, confidence:'LOW'}<br>User: 'chahiye koi 50-60 lakh' → {amount_inr:5500000, range_min:5000000, range_max:6000000, is_range:true, confidence:'HIGH'}<br>OUTPUT FORMAT:<br>{<br>'amount_inr': number \| null,<br>'range_min': number \| null,<br>'range_max': number \| null,<br>'is_range': boolean,<br>'flexibility_hint': 'strict' \| 'flexible' \| null,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>USER MESSAGE: {user_message} |
| --- |



| OLLAMA PROMPT — NUM — Occupant count with age groups (Q3 + Q4 combined)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract total occupant count and age group composition.<br>Age groups: child (under 13), teen (13-17), adult (18-59), elderly (60+).<br>EXAMPLES:<br>User: 'We are 4 — me, wife, one kid, mom'<br>→ {total:4, age_groups:['adult','adult','child','elderly'], has_elderly:true, confidence:'HIGH'}<br>User: 'हम 5 लोग हैं, माँ-पिताजी बड़े हैं'<br>→ {total:5, age_groups:['adult','adult','elderly','elderly','unknown'], has_elderly:true, confidence:'MED'}<br>User: 'just the two of us for now'<br>→ {total:2, age_groups:['adult','adult'], has_elderly:false, confidence:'HIGH'}<br>OUTPUT FORMAT:<br>{<br>'total': number \| null,<br>'age_groups': string[],<br>'has_elderly': boolean,<br>'has_children': boolean,<br>'has_teens': boolean,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>USER MESSAGE: {user_message} |
| --- |



## 5C.3.2 MCQ Extraction — Single Choice from Option List
MCQ extraction fuzzy-matches the user's answer to one of the pre-defined options. The user does not need to say the option label exactly — they express it in natural language and the model maps it.


| OLLAMA PROMPT — MCQ — General MCQ extractor (reusable template)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Match the user's message to one of the following options.<br>Options: {option_list}   ← injected at runtime from question definition<br>RULES:<br>- Match the INTENT, not the exact words.<br>- If the user's answer clearly matches one option, return that option with HIGH confidence.<br>- If it could be two options, return the closer match with MED confidence.<br>- If the user says 'I don't know' or equivalent, return null with LOW confidence.<br>- The user may answer in English, Hindi, or Gujarati.<br>EXAMPLES (for Q21 — plot orientation, options: north/south/east/west/not_sure):<br>User: 'the road is in front facing north'  → {value:'north', confidence:'HIGH'}<br>User: 'pashchim ki taraf'                  → {value:'west', confidence:'HIGH'}<br>User: 'I think east but not 100% sure'     → {value:'east', confidence:'MED'}<br>User: 'no idea'                             → {value:null, confidence:'LOW'}<br>User: 'uttar disha'                         → {value:'north', confidence:'HIGH'}<br>User: 'poorab'                              → {value:'east', confidence:'HIGH'}<br>OUTPUT FORMAT:<br>{<br>'value': string \| null,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW',<br>'raw_match': string<br>}<br>USER MESSAGE: {user_message} |
| --- |



| Question | Options injected into template | Key Hindi/Gujarati terms to map |
| --- | --- | --- |
| Q5 — use type | residential, mixed_use_commercial, mixed_use_rental, residential_with_home_office | किराया/rent=rental, दुकान/dukan=commercial, ऑफिस=home_office |
| Q21 — orientation | north, south, east, west, not_sure | उत्तर=north, दक्षिण=south, पूर्व/पूरब=east, पश्चिम=west, ઉત્તર, દક્ષિણ, પૂર્વ, પશ્ચિમ |
| Q31 — floor count | G0, G1, G2, G3, G3_plus, not_sure | भूतल=G0, G+1=G1, ਗ੍ਰਾઉਂड+1=G1 |
| Q36 — kitchen type | closed, open, semi_open | बंद/closed, खुली/open, अर्ध-खुली/semi_open |
| Q55 — open plan | open, closed, semi_open | खुला/open, अलग/closed |
| Q63 — Vastu level | strict, general, none | कड़ा/strict, सामान्य/general, नहीं/none, ના=none |
| Q70 — finish quality | basic, mid_range, premium, luxury | साधारण/basic, मध्यम/mid_range, प्रीमियम/premium, शानदार/luxury |
| Q78 — colour temp | warm, cool, mixed, ai_recommended | गरम/warm, ठंडे/cool, मिला-जुला/mixed |



## 5C.3.3 YES/NO Extraction


| OLLAMA PROMPT — YES/NO — Binary extraction with ambiguity handling<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Determine if the user's answer is YES or NO to the question: {question_text}<br>RULES:<br>- YES includes: yes, yep, yeah, sure, of course, definitely, haan, ha, हाँ, ha ji, ہاں, ✓<br>- NO includes: no, nope, not needed, skip, we don't, nahi, na, नहीं, ना, ✗<br>- MAYBE/UNCERTAIN: maybe, probably, I think so, I'm not sure, शायद, maybe ji<br>→ Return null with MED confidence and flag needs_clarification:true<br>- Future tense ('will get', 'planning to') → treat as YES<br>- Negative with exception ('no but we might later') → return NO with note future_possible:true<br>EXAMPLES:<br>User: 'Yes definitely'     → {value:true, confidence:'HIGH', needs_clarification:false}<br>User: 'nahi chahiye'       → {value:false, confidence:'HIGH', needs_clarification:false}<br>User: 'haan, zaroor'       → {value:true, confidence:'HIGH', needs_clarification:false}<br>User: 'maybe later'        → {value:null, confidence:'MED', needs_clarification:true}<br>User: 'not now but maybe'  → {value:false, confidence:'MED', needs_clarification:false, future_possible:true}<br>User: 'kem nahi!'          → {value:false, confidence:'HIGH', needs_clarification:false}<br>OUTPUT FORMAT:<br>{<br>'value': true \| false \| null,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW',<br>'needs_clarification': boolean,<br>'future_possible': boolean<br>}<br>USER MESSAGE: {user_message}<br>QUESTION: {question_text} |
| --- |



## 5C.3.4 Free Text Extraction — Style & Mood (Q47, Q48)
Style extraction is the most complex extraction task. The user describes a feeling, not a data point. The model must map their words to a style archetype and extract key design signals.


| OLLAMA PROMPT — FREE TEXT — Style/mood extraction (Q47, Q48)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract interior design style signals from the user's description.<br>STYLE ARCHETYPES:<br>warm_contemporary, modern_minimal, indian_traditional, scandinavian,<br>indo_contemporary, rustic_modern, colonial, eclectic, luxury_modern, budget_neutral<br>SIGNAL DIMENSIONS to extract:<br>- colour_temperature: warm \| cool \| neutral \| mixed<br>- space_feeling: cosy \| open \| grand \| intimate \| bright<br>- ornamentation: minimal \| moderate \| heavy \| eclectic<br>- material_mood: natural \| synthetic \| mixed \| premium \| rustic<br>- light_preference: bright \| moody \| balanced<br>EXAMPLES:<br>User: 'warm and cosy, like a home that wraps around you'<br>→ {archetype:'warm_contemporary', colour_temperature:'warm', space_feeling:'cosy',<br>ornamentation:'moderate', material_mood:'natural', light_preference:'moody', confidence:'HIGH'}<br>User: 'clean lines, white and grey, very modern'<br>→ {archetype:'modern_minimal', colour_temperature:'cool', space_feeling:'open',<br>ornamentation:'minimal', material_mood:'synthetic', light_preference:'bright', confidence:'HIGH'}<br>User: 'bilkul simple, kuch zyada nahi chahiye, normal ghar jaisa'<br>→ {archetype:'budget_neutral', colour_temperature:'neutral', space_feeling:'cosy',<br>ornamentation:'minimal', material_mood:'mixed', light_preference:'balanced', confidence:'MED'}<br>User: 'like the Kapoor & Sons film set — warm family home'<br>→ {archetype:'warm_contemporary', colour_temperature:'warm', space_feeling:'cosy',<br>ornamentation:'moderate', material_mood:'natural', light_preference:'moody',<br>reference_media:'Kapoor & Sons', confidence:'HIGH'}<br>User: 'thodi traditional feel bhi ho aur modern bhi'<br>→ {archetype:'indo_contemporary', colour_temperature:'warm', space_feeling:'balanced',<br>ornamentation:'moderate', material_mood:'mixed', light_preference:'balanced', confidence:'MED'}<br>OUTPUT FORMAT:<br>{<br>'archetype': string,<br>'colour_temperature': string,<br>'space_feeling': string,<br>'ornamentation': string,<br>'material_mood': string,<br>'light_preference': string,<br>'reference_media': string \| null,<br>'reference_place': string \| null,<br>'key_words': string[],<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>USER MESSAGE: {user_message} |
| --- |



## 5C.3.5 Multi-Select Extraction (Q77, Q82, Q85)


| OLLAMA PROMPT — MULTI-SELECT — Rooms with AC (Q82)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract the list of rooms where the user wants air conditioning.<br>Valid room types: master_bedroom, bedroom_2, bedroom_3, bedroom_4, living_room,<br>dining_room, kitchen, study, all_bedrooms, all_rooms<br>RULES:<br>- 'all bedrooms' → [all_bedrooms] shorthand, not individual bedroom names<br>- 'all rooms' → [all_rooms] shorthand<br>- Numbered bedrooms (2nd bedroom, children's room) → bedroom_2, bedroom_3 etc.<br>- 'drawing room' = living_room in Indian English<br>EXAMPLES:<br>User: 'all bedrooms and living room'<br>→ {rooms:['all_bedrooms','living_room'], all_rooms:false, confidence:'HIGH'}<br>User: 'master bedroom only for now'<br>→ {rooms:['master_bedroom'], all_rooms:false, confidence:'HIGH'}<br>User: 'sabhi kamron mein chahiye'<br>→ {rooms:['all_rooms'], all_rooms:true, confidence:'HIGH'}<br>User: 'bedroom aur drawing room mein'<br>→ {rooms:['master_bedroom','living_room'], all_rooms:false, confidence:'MED'}<br>OUTPUT FORMAT:<br>{<br>'rooms': string[],<br>'all_rooms': boolean,<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>USER MESSAGE: {user_message} |
| --- |



| OLLAMA PROMPT — MULTI-SELECT — False ceiling rooms (Q77)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Extract list of rooms where the user wants false ceilings.<br>Valid rooms: living_room, master_bedroom, bedroom_2, bedroom_3, kitchen,<br>dining_room, all_rooms, none<br>EXAMPLES:<br>User: 'living room and master bedroom'<br>→ {rooms:['living_room','master_bedroom'], all_rooms:false, none:false, confidence:'HIGH'}<br>User: 'poore ghar mein'<br>→ {rooms:['all_rooms'], all_rooms:true, none:false, confidence:'HIGH'}<br>User: 'no false ceiling needed'<br>→ {rooms:[], all_rooms:false, none:true, confidence:'HIGH'}<br>OUTPUT FORMAT: same as AC rooms above<br>USER MESSAGE: {user_message} |
| --- |



## 5C.3.6 Scale Extraction (Q49, Q53)


| OLLAMA PROMPT — SCALE — 1-5 from verbal expression<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Map the user's verbal expression to a 1–5 scale.<br>Context: {scale_context}   ← e.g. 'importance of natural light' or 'priority of outdoor space'<br>SCALE MEANINGS:<br>1 = not important at all / definitely don't want<br>2 = slightly important / nice but not needed<br>3 = moderately important / good to have<br>4 = quite important / strong preference<br>5 = critical / non-negotiable / must have<br>EXAMPLES (for natural light, Q49):<br>User: 'Very important, I need lots of light'  → {value:5, confidence:'HIGH'}<br>User: 'Nice but not critical'                 → {value:3, confidence:'HIGH'}<br>User: 'I don't mind darker rooms'             → {value:2, confidence:'HIGH'}<br>User: 'Natural light is everything for me'    → {value:5, confidence:'HIGH'}<br>User: 'Thodi roshan ho, zyada nahi'           → {value:3, confidence:'MED'}<br>User: 'Bilkul zaroori hai'                    → {value:5, confidence:'HIGH'}<br>User: 'mane natural light khub j game'        → {value:5, confidence:'HIGH'}<br>User: 'medium — not too much not too little'  → {value:3, confidence:'HIGH'}<br>User: 'I said 4 on your scale'                → {value:4, confidence:'HIGH'}<br>OUTPUT FORMAT:<br>{<br>'value': 1\|2\|3\|4\|5\|null,<br>'confidence': 'HIGH'\|'MED'\|'LOW'<br>}<br>USER MESSAGE: {user_message}<br>SCALE CONTEXT: {scale_context} |
| --- |



## 5C.3.7 Unit Conversion Reference Table
The extraction layer applies these conversions before storing values in the UPP. All stored values are in SI units (metres, square metres, INR, litres).


| Input unit | Conversion | Example input | Stored as |
| --- | --- | --- | --- |
| feet (ft) | × 0.3048 = metres | 30 ft | 9.14 m |
| inches (in) | × 0.0254 = metres | 360 inches | 9.14 m |
| gaj | × 0.836 = sqm | 120 gaj | 100.3 sqm |
| sq yard | × 0.836 = sqm | 120 sq yards | 100.3 sqm |
| sqft | × 0.0929 = sqm | 3,600 sqft | 334.5 sqm |
| guntha | × 101.17 = sqm | 1 guntha | 101.17 sqm |
| acre | × 4046.86 = sqm | 0.5 acre | 2023.4 sqm |
| lakh (L) | × 100,000 = INR | 45 lakh | 4,500,000 INR |
| crore (Cr) | × 10,000,000 = INR | 1.5 crore | 15,000,000 INR |
| K (thousand) | × 1,000 = INR | 2,500K | 2,500,000 INR |
| litre (L) | stored as-is | 1000 L | 1000 L |
| TR (tons of refrigeration) | × 3517 = watts | 1.5 TR | 5275.5 W |



# 5C.4 Conflict Detection Engine (Chapter 5D)
Conflict detection runs as a post-extraction step after every user message. It compares the newly extracted value(s) against all existing UPP fields and flags contradictions. This is documented fully in Chapter 5D — Conflict Detection Engine, but the detection prompt is included here for completeness.


| OLLAMA PROMPT — CONFLICT DETECTION — cross-field consistency check<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TASK: Check if the newly extracted values conflict with any existing UPP fields.<br>CURRENT UPP SNAPSHOT: {upp_json}<br>NEWLY EXTRACTED VALUES: {new_values_json}<br>CONFLICT TYPES TO CHECK:<br>1. NUMERICAL CONFLICT: user said '3 bedrooms' earlier but now describing a '4BHK'<br>2. LOGICAL CONFLICT: said 'no elderly members' then later 'ground floor for parents'<br>3. BUDGET CONFLICT: stated Rs. 20L budget but requesting features worth Rs. 60L+<br>4. CAPACITY CONFLICT: 5 bedrooms on a 100sqm plot (physically impossible at legal FSI)<br>5. VASTU CONFLICT: said 'no Vastu' but now requesting specific Vastu room positions<br>6. STATED PREFERENCE CONFLICT: said 'no open plan' then requested open kitchen<br>EXAMPLES:<br>UPP has: rooms.bedroom_count = 3<br>New value: project.bhk = '4BHK'<br>→ {conflict:true, type:'NUMERICAL', field_a:'rooms.bedroom_count', value_a:3,<br>field_b:'project.bhk', value_b:'4BHK',<br>message:'You mentioned 3 bedrooms earlier but 4BHK now. Which is correct?'}<br>UPP has: family.has_elderly = false<br>New value from Q100: rooms.ground_floor_bedroom_required = true<br>→ {conflict:false}   ← not a conflict — user may have changed their answer<br>UPP has: project.budget_inr = 2000000<br>New values: rooms.bedroom_count=5, building.floor_count=3<br>→ {conflict:true, type:'BUDGET', message:'5 bedrooms across G+2 would typically cost<br>Rs. 60-80L in Ahmedabad, significantly above your stated budget of Rs. 20L.'}<br>OUTPUT FORMAT:<br>{<br>'conflict': boolean,<br>'type': string \| null,<br>'field_a': string \| null,<br>'value_a': any \| null,<br>'field_b': string \| null,<br>'value_b': any \| null,<br>'severity': 'HIGH' \| 'MED' \| 'LOW' \| null,<br>'message': string \| null<br>}<br>UPP SNAPSHOT: {upp_json}<br>NEW VALUES: {new_values_json} |
| --- |



# 5C.5 Extraction Pipeline — Code Specification
This is the Python pseudocode for the extraction pipeline that runs after every user message in the conversation engine.

async def extract_from_message(user_message: str, current_state: ConvState, upp: dict) -> ExtractionResult:
"""
Main extraction pipeline. Runs after every user message.
Returns: ExtractionResult with extracted fields, confidence, and any conflicts.
"""
# 1. Detect language of this specific message
lang = detect_language(user_message)  # 'english' | 'hindi' | 'gujarati'
if lang != current_state.session_language:
current_state.session_language = lang  # auto-switch language

# 2. Get the active questions from current state
active_questions = current_state.get_pending_questions()  # list of Q objects

# 3. Select extraction prompt based on question type
extraction_results = []
for question in active_questions:
prompt = build_extraction_prompt(
question_type=question.type,
question_text=question.text,
option_list=question.options if question.type == 'MCQ' else None,
scale_context=question.scale_context if question.type == 'SCALE' else None,
user_message=user_message
)

# 4. Call Ollama
raw_response = await ollama_call(
model='llama3:8b',
temperature=0.05,
system_prompt=MASTER_SYSTEM_PROMPT,
user_prompt=prompt,
max_tokens=300
)

# 5. Parse JSON response
extracted = parse_json_response(raw_response)  # strips markdown if present

# 6. Apply unit conversion
extracted = apply_unit_conversions(extracted, question.field_path)

# 7. Validate against field rules
validated = validate_field(extracted, question.field_path, upp)
if validated.has_sanity_violation:
extracted['confidence'] = 'LOW'
extracted['sanity_flag'] = validated.violation_code

extraction_results.append(ExtractionResult(
field_path=question.field_path,
value=extracted.get('value') or extracted,
confidence=extracted.get('confidence', 'LOW'),
raw=extracted
))

# 8. Run conflict detection against full UPP
conflicts = await detect_conflicts(
new_values={r.field_path: r.value for r in extraction_results},
current_upp=upp
)

# 9. Apply high-confidence results to UPP immediately
for result in extraction_results:
if result.confidence == 'HIGH':
upp = apply_to_upp(upp, result.field_path, result.value)
elif result.confidence == 'MED':
upp = apply_to_upp(upp, result.field_path, result.value, provisional=True)
# LOW confidence: do not apply — trigger follow-up question

return ExtractionBundle(
results=extraction_results,
conflicts=conflicts,
updated_upp=upp,
follow_ups_needed=[r for r in extraction_results if r.confidence == 'LOW'],
confirmations_needed=[r for r in extraction_results if r.confidence == 'MED']
)


# 5C.6 Ollama Configuration for Extraction

| Config parameter | Value | Reason |
| --- | --- | --- |
| Model | llama3:8b (or llama3.1:8b) | Sufficient for structured extraction. Smaller than 70B but accurate enough for constrained JSON tasks. |
| Temperature | 0.05 | Near-deterministic. Extraction must be consistent — same input should always produce same output. |
| Max tokens | 300 | JSON responses are compact. 300 tokens is sufficient for all extraction types. Prevents verbosity. |
| Top-p | 0.9 | Standard. Combined with low temperature gives reliable but not completely rigid output. |
| System prompt | MASTER_SYSTEM_PROMPT (Section 5C.2) | Included in every call. Defines agent role and output rules. |
| Format | JSON mode if available in Ollama version; otherwise rely on system prompt instruction | JSON mode forces valid JSON output, eliminating need to strip markdown. |
| Timeout | 10 seconds per call | Extraction must be fast. If timeout, fall back to simpler keyword matching (spaCy) for that field. |
| Retry | 2 retries on failure before fallback | Network or model errors should not stall the conversation. |
| Fallback (offline light mode) | Phi-3 Mini 3.8B | Used when device RAM < 8GB. Same prompts, slightly less accuracy. |
| Fallback (offline limit mode) | spaCy keyword matching | Used when device RAM < 4GB. No Ollama. Rule-based extraction only. |



# 5C.7 Build Phase Implementation

| Phase | NLP scope | What is live | What is placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | Core extraction for key fields | NUM extraction for plot, budget, occupants. YES/NO extraction. MCQ fuzzy match. Style extraction for Q47. Basic conflict detection (numerical only). | Unit conversion (feet only, no gaj/guntha). No scale extraction (manual MCQ instead). No multi-select extraction (manual checkbox UI). Conflict detection limited to 3 most common conflict types. |
| F3 | Full extraction pipeline | All 9 extraction types. All unit conversions. Full conflict detection (6 types). Language auto-detection. Confidence scoring fully operational. | Fine-tuning on ArchAI-specific terminology (F4). |
| F4 | Model fine-tuning | Fine-tuned Llama 3 on ArchAI conversation training corpus. Better accuracy on Indian context, vernacular expressions, unit confusion edge cases. | — |
| F5 | Real-time extraction | Streaming extraction — field values shown in UPP sidebar as user types, not just after send. | — |


---

<!-- FILE 6: ArchAI_Ch5D_Conflict_Engine.docx -->

# ArchAI_Ch5D_Conflict_Engine.docx

**ArchAI**
**Chapter 5D — Conflict Detection Engine**
*30 conflict rules · 6 types · Resolution strategies · DB schema · Build phases*

# 5D.1 Overview
The conflict detection engine identifies contradictions between a user's answers during the V1/V2 conversation. It runs after every extraction cycle and compares newly extracted values against the full UPP snapshot. When a conflict is found, it is surfaced to the user immediately — in the conversation, in plain language, with a clear resolution path.
Conflicts are not errors. They are normal — users often refine their thinking as they answer more questions. The engine's job is to catch these before they propagate into the structural design.


| Conflict type | Description | Severity range | Action |
| --- | --- | --- | --- |
| NUMERICAL | A numeric field contradicts another (e.g. 3 bedrooms vs 4BHK) | HIGH | Surface immediately. Ask user which is correct. |
| LOGICAL | A later answer contradicts the logic of an earlier one (e.g. no elderly then ground floor bedroom) | MED | Surface. May be intentional — confirm. |
| BUDGET | Stated requirements significantly exceed stated budget | HIGH | Surface with cost estimate. Ask to adjust budget or requirements. |
| CAPACITY | Physical layout is impossible on stated plot (too many rooms for plot size/FSI) | HIGH | Surface with FSI calculation. Force resolution before proceeding. |
| VASTU | Vastu preferences contradict layout preferences or building constraints | MED | Surface. User chooses which takes priority (per Ch. 6A Q64). |
| PREFERENCE | Two stated preferences are mutually exclusive (e.g. open plan + no cooking smells) | LOW | Surface as advisory. User may not realise the tension. |



# 5D.2 Complete Conflict Rule Catalogue — 30 Rules
Every rule has a unique ID, type, trigger condition, severity, AI message, and resolution strategy. Rules are seeded into the conflict_rules table in PostgreSQL and evaluated by the conflict detection Ollama prompt after each extraction.

## Type 1 — NUMERICAL Conflicts


| CONF_NUM_001  \|  NUMERICAL  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: rooms.bedroom_count is set AND a different BHK count is mentioned<br>FIELDS:  rooms.bedroom_count vs project.bhk_label<br>AI SAYS: "Quick check — earlier you mentioned {bedroom_count} bedrooms, but you just said {bhk}. Which is the right number of bedrooms?"<br>RESOLUTION: User confirms one value. The other is updated to match. Whichever is confirmed becomes the locked value. |
| --- |



| CONF_NUM_002  \|  NUMERICAL  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: rooms.bathroom_count > rooms.bedroom_count × 2 + 2<br>FIELDS:  rooms.bathroom_count vs rooms.bedroom_count<br>AI SAYS: "That's {bathroom_count} bathrooms for {bedroom_count} bedrooms — that's a high ratio. Is that intentional, or did you mean {bedroom_count + 1} bathrooms?"<br>RESOLUTION: User confirms or corrects bathroom count. Common source of typos. |
| --- |



| CONF_NUM_003  \|  NUMERICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: building.floor_count changed from a previously confirmed value<br>FIELDS:  building.floor_count (previous) vs building.floor_count (new)<br>AI SAYS: "Earlier you mentioned {old_floors} floors, but now it sounds like {new_floors}. Which are you planning — {old_floors} or {new_floors}?"<br>RESOLUTION: User confirms current value. Previous value stored in conflict_log. |
| --- |



| CONF_NUM_004  \|  NUMERICAL  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: rooms.bedroom_count + special rooms > FSI-limited total rooms possible on plot<br>FIELDS:  rooms.* counts vs plot.area_sqm × fsi<br>AI SAYS: "With your plot size and FSI, fitting {total_room_count} rooms across {floor_count} floors would require about {required_sqm} sqm — but your FSI allows only {max_sqm} sqm. I may need to make some rooms smaller than ideal. Want to reduce the room count or reconsider the floor count?"<br>RESOLUTION: User adjusts either room count or floor count. Capacity constraint stored in UPP. |
| --- |



| CONF_NUM_005  \|  NUMERICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: building.water_tank_capacity_litres < family.total_occupants × 135<br>FIELDS:  mep.water_tank_capacity_litres vs family.total_occupants<br>AI SAYS: "A {tank_litres}L tank for {occupants} people gives you only {days_storage:.1f} days of storage — IS 1172 recommends 135L per person per day. For your family, I'd suggest at least {recommended_litres}L. Want to revise the tank size?"<br>RESOLUTION: User confirms or increases tank size. Advisory shown either way. |
| --- |


## Type 2 — LOGICAL Conflicts


| CONF_LOG_001  \|  LOGICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: family.has_elderly = false  AND  rooms.ground_floor_bedroom_required = true<br>FIELDS:  family.has_elderly vs rooms.ground_floor_bedroom_required<br>AI SAYS: "Earlier you said there are no elderly family members — but you've also asked for a ground floor bedroom. Is that for someone who finds stairs difficult, or for another reason?"<br>RESOLUTION: User clarifies. If elderly exist, family.has_elderly updated to true. If not (e.g. personal preference for ground floor), ground_floor_bedroom stored with reason flag. |
| --- |



| CONF_LOG_002  \|  LOGICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: family.future_growth_expected = false  AND  user requests more rooms than current family needs<br>FIELDS:  family.future_growth_expected vs rooms.bedroom_count<br>AI SAYS: "You mentioned your family size isn't expected to grow, but you're planning {bedroom_count} bedrooms for {occupant_count} people — that's {extra} spare bedrooms. Is that intentional — perhaps for guests — or would you like to reconsider the count?"<br>RESOLUTION: User confirms. Extra bedrooms flagged as guest rooms or future-use rooms in UPP. |
| --- |



| CONF_LOG_003  \|  LOGICAL  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: project.residence_type = holiday_home  AND  rooms.has_servant_quarters = true AND rooms.has_study = true<br>FIELDS:  project.residence_type vs multiple rooms<br>AI SAYS: "You mentioned this is a holiday or second home — but you've asked for a servant room and a study. Those are more common in a permanent residence. Are you sure this is a second home, or is it your primary home?"<br>RESOLUTION: User clarifies residence type. Room count adjusted if needed. |
| --- |



| CONF_LOG_004  \|  LOGICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: building.floor_count = 1  AND  building.has_lift_provision = true<br>FIELDS:  building.floor_count vs building.has_lift_provision<br>AI SAYS: "A lift provision is for homes with multiple floors — but you're building a single-floor home. Did you mean to include a lift provision, or shall I remove it?"<br>RESOLUTION: User confirms or removes lift provision. Likely a misunderstanding. |
| --- |



| CONF_LOG_005  \|  LOGICAL  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: preferences.vastu_compliance_level = none  AND  any Vastu room placement preference set<br>FIELDS:  preferences.vastu_compliance_level vs specific Vastu preferences<br>AI SAYS: "Earlier you said Vastu isn't important — but you've mentioned {vastu_preference}. Would you like to apply that specific Vastu rule even if we skip the general Vastu framework?"<br>RESOLUTION: User clarifies. Can apply specific rules without strict overall Vastu compliance. |
| --- |



| CONF_LOG_006  \|  LOGICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: family.has_elderly = true  AND  plot.plinth_height_mm >= 750  AND  no ramp provision noted<br>FIELDS:  family.has_elderly vs plot.plinth_height_mm vs accessibility<br>AI SAYS: "You have elderly family members and a {plinth_height}mm plinth — that's {steps} steps at the entrance. A ramp would make it much easier for them. Should I add a ramp to the entrance design?"<br>RESOLUTION: User confirms ramp. Entrance ramp added to site plan advisory. Classic accessibility conflict. |
| --- |



| CONF_LOG_007  \|  LOGICAL  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: rooms.kitchen.layout_type = open  AND  lifestyle.cooking_style = serious_daily<br>FIELDS:  rooms.kitchen.layout_type vs lifestyle.cooking_style<br>AI SAYS: "You want an open kitchen, but you also mentioned daily Indian cooking — tadka, pressure cooker, deep frying. An open kitchen means cooking smells and steam will fill the living area. Are you comfortable with that, or would a semi-open kitchen (door you can close) work better?"<br>RESOLUTION: User clarifies. If confirmed open: powerful exhaust mandatory advisory raised. If semi-open: kitchen layout updated. |
| --- |



| CONF_LOG_008  \|  LOGICAL  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: lifestyle.entertaining_frequency = rarely  AND  rooms.has_formal_dining = true<br>FIELDS:  lifestyle.entertaining_frequency vs rooms.has_formal_dining<br>AI SAYS: "You mentioned you rarely host guests, but you've also asked for a formal dining room — which is mostly used for guests. Is a formal dining room still important to you, or would a well-designed combined living-dining work better?"<br>RESOLUTION: User confirms. Formal dining room is a lifestyle preference, not a constraint — confirm and proceed. |
| --- |


## Type 3 — BUDGET Conflicts


| CONF_BUD_001  \|  BUDGET  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: project.budget_inr / building.built_up_sqm < 1800<br>FIELDS:  project.budget_inr vs building.built_up_sqm<br>AI SAYS: "Your budget of Rs. {budget}L works out to Rs. {per_sqft}/sqft for your planned {sqm} sqm home. Construction in {city} starts at around Rs. 1,800/sqft for basic finishes — so your budget may be on the tight side. Would you like to adjust the budget, reduce the floor area, or I can design for the most cost-efficient layout within your budget?"<br>RESOLUTION: SAN_BUILD_001 from sanity check overlaps. User adjusts budget or scope. Budget flexibility field consulted. |
| --- |



| CONF_BUD_002  \|  BUDGET  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: interior.finish_quality_tier = premium  AND  project.budget_inr / building.built_up_sqm < 2800<br>FIELDS:  interior.finish_quality_tier vs project.budget_inr<br>AI SAYS: "Premium finishes typically add Rs. 400–800/sqft over standard. With your budget of Rs. {per_sqft}/sqft for construction, there may not be much room for premium finishes after the structural cost. Would you like to revise to mid-range finishes, or adjust your budget?"<br>RESOLUTION: User adjusts finish tier or budget. Budget flexibility flag consulted. |
| --- |



| CONF_BUD_003  \|  BUDGET  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: mep.solar_provision = full_system  AND  interior.finish_quality_tier = luxury  AND budget tight<br>FIELDS:  multiple premium add-ons vs project.budget_inr<br>AI SAYS: "You've asked for several premium features — {list_of_premium_items}. Together these add approximately Rs. {estimated_premium} to your project cost, on top of the Rs. {structural_estimate} structural estimate. That puts the total at roughly Rs. {total_estimate} against your stated budget of Rs. {budget}. Want to prioritise which premium items matter most?"<br>RESOLUTION: AI presents a ranked list of premium items with cost. User deselects lower-priority items. |
| --- |


## Type 4 — CAPACITY Conflicts


| CONF_CAP_001  \|  CAPACITY  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: total room area estimate > FSI-permitted BUA × 0.85<br>FIELDS:  sum(rooms.*.area_estimate) vs plot.fsi_value × plot.area_sqm<br>AI SAYS: "With {bedroom_count} bedrooms, {bathroom_count} bathrooms, and all the other rooms you've described, the home would need roughly {estimated_sqm} sqm of built-up area — but your FSI allows a maximum of {max_bua} sqm on your {plot_area} sqm plot. Something needs to give — either smaller rooms, fewer rooms, or a higher floor count if FSI allows. What would you prefer?"<br>RESOLUTION: User adjusts room count, room sizes, or floor count. Critical — cannot proceed to layout algorithm without resolution. |
| --- |



| CONF_CAP_002  \|  CAPACITY  \|  ⚠ HIGH<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: parking.type = basement  AND  plot.slope_type = flat  AND  plot.area_sqm < 120<br>FIELDS:  parking.type vs plot.area_sqm<br>AI SAYS: "A basement on a {plot_area} sqm plot is very tight — you'd need a ramp taking roughly 25–30 sqft of the ground floor, and waterproofing a small basement adds significant cost relative to its value. Have you considered stilt parking instead? It achieves the same covered parking without the excavation cost."<br>RESOLUTION: User reconsiders basement. Stilt parking offered as alternative with cost comparison. |
| --- |



| CONF_CAP_003  \|  CAPACITY  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: rooms.bedroom_count >= 4  AND  plot.area_sqm < 80  AND  building.floor_count = 1<br>FIELDS:  rooms.bedroom_count vs plot.area_sqm vs building.floor_count<br>AI SAYS: "Four bedrooms on a {plot_area} sqm plot in a single floor would mean very small rooms — typically under 80 sqft each after accounting for walls, circulation, and other rooms. Would you consider G+1 to spread the rooms across two floors and give each one more space?"<br>RESOLUTION: User increases floor count or reduces bedroom count. |
| --- |


## Type 5 — VASTU Conflicts


| CONF_VAS_001  \|  VASTU  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: preferences.vastu_compliance_level = strict  AND  plot.road_facing_direction = south<br>FIELDS:  preferences.vastu_compliance_level vs plot.road_facing_direction<br>AI SAYS: "You've asked for strict Vastu compliance, but your plot faces south — which is considered inauspicious for the main entrance in standard Vastu. We can handle this with a Vaastu dwara (a specific entrance treatment) or by placing the main entrance on the east side of the south boundary. Which would you prefer?"<br>RESOLUTION: User chooses Vaastu dwara or east-side entrance. Layout algorithm applies chosen treatment. |
| --- |



| CONF_VAS_002  \|  VASTU  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: preferences.vastu_compliance_level != none  AND  rooms.kitchen.preferred_orientation conflicts with SE rule<br>FIELDS:  preferences.vastu_vs_layout_priority vs rooms.kitchen.preferred_orientation<br>AI SAYS: "You mentioned you'd like the kitchen facing {user_preference}, but Vastu recommends the south-east corner for the kitchen. Earlier you said {vastu_priority_setting} takes priority when these conflict. Shall I go with the Vastu position, or your stated preference?"<br>RESOLUTION: User resolves per their Ch.6A Q64 setting. If case-by-case, surfaces the choice. |
| --- |



| CONF_VAS_003  \|  VASTU  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: preferences.auspicious_stair_count set  AND  calculated optimal step count is even<br>FIELDS:  preferences.auspicious_stair_count vs structural staircase calculation<br>AI SAYS: "Your preferred stair count of {preferred_count} steps gives a riser height of {riser_mm}mm — which is {assessment}. The nearest odd number that gives a comfortable riser is {alternative_count}. Would you like to go with {alternative_count} steps instead?"<br>RESOLUTION: User confirms or accepts alternative. Staircase algorithm uses confirmed count. |
| --- |


## Type 6 — PREFERENCE Conflicts


| CONF_PRF_001  \|  PREFERENCE  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: layout.open_plan_preference = open  AND  lifestyle.cooking_style = serious_daily<br>FIELDS:  layout.open_plan_preference vs lifestyle.cooking_style<br>AI SAYS: "Open plan and daily Indian cooking is a combination worth thinking about — cooking smells and steam will fill the entire open space. Many families who love open plan choose semi-open instead: door you can close when cooking seriously, otherwise open. Would that work for you?"<br>RESOLUTION: Informational — user confirms either way. If confirmed open: exhaust spec upgraded in Track D. |
| --- |



| CONF_PRF_002  \|  PREFERENCE  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: interior.finish_quality_tier = basic  AND  interior.style_archetype = luxury_modern<br>FIELDS:  interior.finish_quality_tier vs interior.style_archetype<br>AI SAYS: "You've chosen a basic finish budget but described a modern luxury look. That's a tricky combination — the luxury aesthetic relies heavily on material quality. Would you like me to identify which elements give the most luxury feel at a basic budget (large-format tile over small, matte surfaces, clean lines)?"<br>RESOLUTION: Advisory shown. Track C material selection algorithm applies highest-impact-per-cost strategy. |
| --- |



| CONF_PRF_003  \|  PREFERENCE  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: exterior.visibility_preference = private  AND  interior.natural_light_priority >= 4<br>FIELDS:  exterior.visibility_preference vs interior.natural_light_priority<br>AI SAYS: "You want high privacy from the road AND maximum natural light — those can pull in opposite directions, since high boundary walls reduce light in front-facing rooms. I can balance this with skylights or clerestory windows on the private side. Want me to note that as a design priority?"<br>RESOLUTION: Design solution offered. User confirms. Skylight advisory added to Smart Advisory Layer. |
| --- |



| CONF_PRF_004  \|  PREFERENCE  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: preferences.sustainability_level = full  AND  interior.finish_quality_tier = luxury<br>FIELDS:  preferences.sustainability_level vs interior.finish_quality_tier<br>AI SAYS: "Full sustainability and luxury finishes are compatible but need careful material selection — some luxury materials (imported stone, synthetic lacquers) have high embodied carbon. I'll prioritise sustainable luxury options: natural stone over synthetic, water-based PU, FSC-certified timber. Does that approach work for you?"<br>RESOLUTION: Advisory only. Track C material library applies sustainable-luxury filter combination. |
| --- |



| CONF_PRF_005  \|  PREFERENCE  \|  ⚠ LOW<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: lifestyle.storage_priority = high  AND  interior.style_archetype = modern_minimal<br>FIELDS:  lifestyle.storage_priority vs interior.style_archetype<br>AI SAYS: "You want lots of storage AND a minimal aesthetic — those are actually very compatible if all storage is concealed behind flush doors. I'll design plenty of storage that disappears into the walls. That's the real secret of minimal homes that stay minimal."<br>RESOLUTION: Advisory and design intent note. No user action needed. Confirms the tension is resolved by design. |
| --- |



| CONF_PRF_006  \|  PREFERENCE  \|  ⚠ MED<br>──────────────────────────────────────────────────────────────────────────────────────────<br>TRIGGER: mep.has_ev_charging = false  AND  mep.solar_provision = full_system<br>FIELDS:  mep.has_ev_charging vs mep.solar_provision<br>AI SAYS: "You're installing a full solar system — which means you'll have free electricity at home. An EV charging point pairs perfectly with solar (charge your car on sunlight for free). The conduit for EV charging is only Rs. 800. Want to add it while we're at it?"<br>RESOLUTION: Upsell opportunity framed as logical consistency. High conversion rate — user usually agrees. |
| --- |



# 5D.3 Conflict Resolution Strategies
Every conflict resolves in one of five ways. The engine selects the resolution strategy based on the conflict type and severity.


| Strategy | When used | What AI does | UPP effect |
| --- | --- | --- | --- |
| CONFIRM_A | Two numerical values — user confirms which is correct | AI presents both values, asks which is correct. Stores confirmed value, logs the discarded value in conflict_log. | Confirmed field updated. Discarded value stored in conflict_log. |
| CLARIFY_INTENT | Logical conflict — may be intentional | AI asks why the user made this choice. Confirms it is intentional before proceeding. | UPP updated with clarification note. conflict_resolved=true. |
| OFFER_SOLUTION | Preference conflict — design can resolve it | AI proposes a design approach that satisfies both preferences. No UPP change needed. | Design intent note stored in UPP. Advisory raised for Track C. |
| FORCE_RESOLUTION | Capacity or budget conflict — cannot proceed without resolution | AI presents the numbers clearly, explains why it cannot proceed, and requires the user to choose. | Conversation blocked until user makes a choice. One value must change. |
| ADVISORY_ONLY | LOW severity conflict — informational | AI mentions the tension, explains the trade-off, and continues. No user action required. | Conflict noted in UPP with advisory_only flag. Track C or D handles it silently. |



# 5D.4 Database Schema

### conflict_rules table

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK |  |
| rule_code | string | e.g. CONF_NUM_001 |
| conflict_type | enum | NUMERICAL \| LOGICAL \| BUDGET \| CAPACITY \| VASTU \| PREFERENCE |
| severity | enum | HIGH \| MED \| LOW |
| trigger_condition | text | Python expression evaluated against UPP dict. e.g. upp['rooms']['bedroom_count'] != inferred_from_bhk(upp['project']['bhk_label']) |
| field_a | string | First conflicting UPP field path |
| field_b | string | Second conflicting UPP field path |
| ai_message_template | text | Message template with {placeholders} for UPP values |
| resolution_strategy | enum | CONFIRM_A \| CLARIFY_INTENT \| OFFER_SOLUTION \| FORCE_RESOLUTION \| ADVISORY_ONLY |
| is_active | boolean | Disable rule without deleting |
| blocks_conversation | boolean | True for FORCE_RESOLUTION rules — conversation cannot advance until resolved |


### detected_conflicts table (per project)

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK |  |
| project_id | FK |  |
| rule_code | FK | Links to conflict_rules |
| detected_at | timestamp | When conflict was first detected |
| field_a_value | JSONB | Value of field_a at time of detection |
| field_b_value | JSONB | Value of field_b at time of detection |
| status | enum | open \| resolved \| advisory_acknowledged \| dismissed |
| resolved_at | timestamp \| null |  |
| resolution | string \| null | What the user chose or confirmed |
| resolved_field | string \| null | Which field was updated to resolve |
| resolved_value | JSONB \| null | New value after resolution |



# 5D.5 Conflict Detection in the Conversation — UI Behaviour
- HIGH severity conflicts interrupt the conversation immediately. The AI's next message is the conflict message, not the next question. The conversation cannot advance until the conflict is resolved.
- MED severity conflicts are surfaced as the next message after the extraction cycle completes. The user can continue after confirming or clarifying.
- LOW severity conflicts are shown as inline advisory notes appended to the next natural response. No user action required.
- Multiple conflicts at once: if more than one conflict is detected in a single extraction cycle, HIGH severity conflicts are shown first, one at a time. MED and LOW are batched into a summary note.
- Conflict history: the user can see all detected conflicts (and their resolutions) in the project dashboard under 'Project Notes' — a log of all AI-detected issues and how they were handled.


# 5D.6 Build Phase Implementation

| Phase | Conflict detection scope | Rules active | What is placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | Numerical and budget conflicts only | CONF_NUM_001, CONF_NUM_002, CONF_BUD_001, CONF_CAP_001 | Logical, Vastu, Preference conflicts not active. Rules evaluated as Python dict comparisons — no Ollama for conflict detection in F2 (too slow for demo). Conflict rules hardcoded in Python. |
| F3 | Full conflict detection | All 30 rules active. Ollama-based detection for complex conflicts. conflict_rules and detected_conflicts tables live. | — |
| F4 | ML-assisted conflict detection | Training pairs from resolved conflicts used to fine-tune detection accuracy. Reduce false positives. | — |


---

<!-- FILE 7: ArchAI_Ch6A_Confirmation_Form.docx -->

# ArchAI_Ch6A_Confirmation_Form.docx

# 6A. Project Confirmation Form & Field Lock System
After V2 Q&A is complete, before Track A structural generation begins, ArchAI presents the Project Confirmation Form. This is the single most important step in the user journey — it is the point at which the project becomes a binding design brief. Every field the user has shared during V1 and V2 is surfaced here, clearly organised, and visibly labelled as either LOCKED (cannot be changed after submit) or EDITABLE (can be changed at any point).
There are no hidden terms. No fine print. Every restriction is shown inline, next to the exact field it applies to, before the user submits anything.

## 6A.1 When the Form Appears
The confirmation form appears exactly once in the project lifecycle, triggered when:
- V2 Q&A is complete — all mandatory questions answered, no unresolved conflicts outstanding
- Ollama sanity check has passed (see Section 6A.7) — no critical inconsistencies flagged
- User clicks 'Review & Confirm Project' — the transition button shown at end of V2

The form cannot be bypassed. No drawings are generated, no payment is processed, and no project record is committed to the database until the form is submitted and confirmed.

## 6A.2 Form Structure — Single Scrollable Page
The form is a single long scrollable page divided into five sections. The user reads top to bottom, reviews every field, and submits once at the bottom. There is no pagination, no hidden accordion, and no 'see full terms' link — everything is visible in one read.

Header banner at the top of the form (always visible, not collapsible):


| HOW THIS FORM WORKS<br>This form shows everything you told us during the conversation. Review it carefully.<br>[L]  LOCKED — shown in red. These fields define the physical structure of your project. They cannot be changed after you submit this form.<br>[E]  EDITABLE — shown in green. These are preferences and finishes. You can change them at any time before drawings are finalised.<br>If anything looks wrong, use the Edit button next to that field now. Once you click CONFIRM PROJECT at the bottom, all LOCKED fields are permanent. |
| --- |


## 6A.3 Complete Field Classification Table
Every UPP field shown on the confirmation form, with its lock status, change fee tier, and reason:

### Section 1 — Plot Details

| Field | Your value (example) | Status | Change fee if locked | Reason |
| --- | --- | --- | --- | --- |
| Plot length (metres) | 12 m | [L]  LOCKED after submit | Rs. 1,999 | Drives column grid, FSI calc, all structural drawings |
| Plot width (metres) | 9 m | [L]  LOCKED after submit | Rs. 1,999 | Same as above — inseparable from length |
| Plot shape | Rectangular | [L]  LOCKED after submit | Rs. 1,999 | Irregular shapes change entire layout algorithm |
| Plot area (auto-calculated) | 108 sqm | [L]  LOCKED after submit | —  (auto from L×W) | Derived field — locked with dimensions |
| City / location | Ahmedabad | [L]  LOCKED after submit | Rs. 1,999 | Sets seismic zone, wind load, FSI rules, BOQ rates |
| Plot orientation (N-facing) | North | [L]  LOCKED after submit | Rs. 999 | Drives Vastu, solar gain, window placement |
| Soil type | Medium (SBC 150) | [L]  LOCKED after submit | Rs. 1,999 | Foundation type and depth — structural core |
| Seismic zone | Zone III | [L]  LOCKED after submit | Rs. 1,999 | IS 1893 detailing — cannot change without full redesign |


### Section 2 — Building

| Field | Your value (example) | Status | Change fee if locked | Reason |
| --- | --- | --- | --- | --- |
| Building type | Residential | [L]  LOCKED after submit | Rs. 1,999 | Drives live loads, fire code, accessibility, all IS codes |
| Number of floors | G+1 | [L]  LOCKED after submit | Rs. 1,999 | Foundation, column sizing, staircase — entire structural stack |
| Total built-up area (sqm) | 190 sqm | [L]  LOCKED after submit | Rs. 1,999 | Derived from floors × plot coverage — structural scope |
| BHK configuration | 3 BHK | [L]  LOCKED after submit | Rs. 1,999 | Room count is structural — adding a room means adding walls, beams |
| Budget (Rs.) | Rs. 45,00,000 | [L]  LOCKED after submit | Rs. 999 | Drives structural spec tier, material grade, BOQ estimate basis |
| Parking provision | 1 car | [L]  LOCKED after submit | Rs. 999 | Basement / stilt — structural implications |
| Provision for extra floor | Yes (G+2 ready) | [L]  LOCKED after submit | Rs. 1,999 | Foundation is designed for this load — cannot add later |
| Commercial use on GF | No | [L]  LOCKED after submit | Rs. 1,999 | Changes live loads, egress, fire code requirements |


### Section 3 — Room Counts

| Field | Your value (example) | Status | Change fee if locked | Reason |
| --- | --- | --- | --- | --- |
| Bedroom count | 3 | [L]  LOCKED after submit | Rs. 1,999 | Structural walls, door openings — cannot add without redesign |
| Bathroom count | 2 full + 1 guest | [L]  LOCKED after submit | Rs. 1,499 | Plumbing risers cast in slab — moving these is major structural work |
| Kitchen count | 1 | [L]  LOCKED after submit | Rs. 1,499 | Plumbing riser + ventilation shaft positions — slab penetrations |
| Living room count | 1 | [L]  LOCKED after submit | Rs. 999 | Open plan vs closed — affects column grid and beam spans |
| Dining room | Combined with living | [L]  LOCKED after submit | Rs. 999 | Open plan beam spans differ from closed dining |
| Utility / store room | 1 | [L]  LOCKED after submit | Rs. 499 | Minor structural impact but affects room layout algorithm output |
| Pooja room | Yes | [L]  LOCKED after submit | Rs. 499 | Small room — wall allocation is structural once placed |
| Study / home office | No | [L]  LOCKED after submit | Rs. 499 | Same as above |


### Section 4 — Room Preferences (Editable)

| Field | Your value (example) | Status | Change fee | Reason |
| --- | --- | --- | --- | --- |
| Master bedroom size preference | Large (>150 sqft) | [E]  Editable anytime | Free | Preference — algorithm adjusts within structural shell |
| Bedroom window preference | Large, east-facing | [E]  Editable anytime | Free | Window spec — openings placed within existing wall |
| Bathroom fittings preference | Western WC + shower | [E]  Editable anytime | Free | Fitting selection — plumbing points already placed |
| Bathroom tile preference | Marble-look vitrified | [E]  Editable anytime | Free | Material selection — no structural change |
| Kitchen layout preference | L-shaped | [E]  Editable anytime | Free | Modular layout within fixed kitchen room boundary |
| Kitchen platform material | Granite black | [E]  Editable anytime | Free | Material — no structural change |
| Flooring preference | Vitrified tile, large format | [E]  Editable anytime | Free | Material selection only |
| Vastu compliance | Strict | [E]  Editable anytime | Free | Preference — algorithm applies/relaxes as needed |
| Interior style preference | Contemporary | [E]  Editable anytime | Free | Track C input — editable until Track C is triggered |
| Paint colour preference | Warm whites | [E]  Editable anytime | Free | Track C input — editable until palette is confirmed |
| False ceiling | Living room + master bedroom | [E]  Editable anytime | Free | Interior design — Track C, no structural change |
| CCTV / security system | 4 cameras | [E]  Editable anytime | Free | Track D MEP input — editable until MEP is generated |
| AC provision rooms | All bedrooms + living | [E]  Editable anytime | Free | Track D MEP — conduit pre-laying spec |
| Geyser / hot water type | Solar + electric backup | [E]  Editable anytime | Free | MEP spec — no structural impact |


### Section 5 — Services & Utilities (Editable)

| Field | Your value (example) | Status | Change fee | Reason |
| --- | --- | --- | --- | --- |
| Rainwater harvesting | Yes (mandatory >200sqm) | [E]  Editable anytime | Free | MEP add-on — no structural impact |
| Solar panel provision | Conduit only (future) | [E]  Editable anytime | Free | MEP conduit spec — preference |
| Generator / DG provision | No | [E]  Editable anytime | Free | Electrical spec only |
| EV charging point | 1 point in parking | [E]  Editable anytime | Free | Conduit in slab — low cost change before pour |
| Lift provision | No | [E]  Editable anytime | Free | Shaft is structural — flag: if YES, changes to locked once confirmed |
| Terrace garden / green roof | No | [E]  Editable anytime | Free | Structural load implication — advisory if YES |
| Smart home provision | Basic (conduits only) | [E]  Editable anytime | Free | MEP conduit spec only |
| Exterior finish preference | Textured paint | [E]  Editable anytime | Free | Finish — no structural change |


## 6A.4 Three-Strike Change Policy for Locked Fields
After form submission, locked fields follow a strict three-strike policy. This applies per field, not per project.


| Strike | Trigger | Cost | Process | What happens to drawings |
| --- | --- | --- | --- | --- |
| Strike 1 — Free change | User requests change to a locked field for the first time | Free | User clicks 'Request Change' on the field. ArchAI shows what will be affected. User confirms. Field unlocked, re-locked after new value entered. | All drawings that depend on the changed field are invalidated and must be regenerated. User is shown the list of affected drawings before confirming. |
| Strike 2 — Paid change | User requests a second change to the same locked field | Rs. 499 – Rs. 1,999 depending on impact tier (see Section 6A.5) | Razorpay payment flow triggered. Payment confirmed → field unlocked → user enters new value → re-locks. Fresh T&C acknowledgement required for the changed field. | Same as Strike 1 — affected drawings invalidated. User sees exact list and cost to regenerate before paying. |
| Strike 3 — Permanently locked | User attempts a third change to the same locked field | Not allowed at any price | System shows: 'This field has already been changed twice. It cannot be changed again. If your project requirements have genuinely changed, please start a new project.' Support escalation option shown. | No drawings affected — change is blocked at the request stage. |


Strike count is stored per field in the UPP as field_change_log[field_name].change_count. It is permanent and cannot be reset, even by admin, except in cases of documented system error (see Section 6A.6).

## 6A.5 Change Fee Matrix — Impact-Based Pricing
The Strike 2 paid change fee is determined by the structural scope of the change — not by the plan tier or subscription level. A homeowner on a Basic plan pays the same as a Pro Architect for the same change, because the engineering rework is identical.


| Impact tier | Fee | Fields in this tier | Why this fee |
| --- | --- | --- | --- |
| HIGH — Structural core | Rs. 1,999 | Plot dimensions, plot shape, city/location, soil type, seismic zone, number of floors, building type, total built-up area, BHK config, provision for extra floor, commercial use on GF | These fields drive the C++ structural engine from scratch. Column grid, foundation, beam spans, slab thickness, seismic detailing all change. Full Track A re-run required. |
| MED — Significant rework | Rs. 999 | Plot orientation, budget, parking provision, living/dining room count | These fields change the room layout algorithm output significantly but do not require full structural re-run. Partial Track A re-run + full Track B re-run. |
| LOW — Minor rework | Rs. 499 | Utility/store room, pooja room, study room, bedroom window count | Small rooms within existing structural shell. Room layout algorithm re-runs but structural engine output is unchanged or minimally affected. |


## 6A.6 UPP Schema — Field Lock Implementation
Field lock state is stored directly in the UPP JSONB object. Every locked field carries a lock_meta sub-object tracking its state and change history.

### Lock metadata structure (per locked field)
// Inside UPP JSONB — example for plot.length_m
"plot": {
"length_m": {
"value": 12.0,
"locked": true,
"lock_meta": {
"locked_at": "2026-06-01T10:32:00Z",
"locked_by_form_version": "v1.2",
"change_count": 0,
"max_changes": 2,
"impact_tier": "HIGH",
"change_fee_inr": 1999,
"change_log": [
{
"change_number": 1,
"changed_at": "2026-06-03T14:22:00Z",
"old_value": 10.0,
"new_value": 12.0,
"fee_charged": 0,
"drawings_invalidated": ["SITE","FP_GF","FP_FF","FOUND","COL","BEAM"],
"payment_ref": null
}
]
}
}
}

### field_lock_rules table (PostgreSQL)

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK | Unique rule identifier |
| field_path | string | Dot-notation UPP path. e.g. plot.length_m, building.floor_count, rooms.bathroom_count |
| display_label | string | Human-readable label shown on confirmation form |
| is_locked_post_confirm | boolean | True = field becomes immutable after form submission |
| impact_tier | enum | HIGH \| MED \| LOW — determines change fee |
| change_fee_inr | int | Strike 2 fee in INR. 499 \| 999 \| 1999 |
| drawings_affected | string[] | Drawing codes that must be invalidated if this field changes. e.g. ['SITE','FP_GF','FOUND','COL'] |
| tracks_affected | string[] | Tracks that must re-run. e.g. ['A'] or ['A','C','D'] |
| reason_locked | text | Plain-English reason shown to user on the form |
| admin_override_allowed | boolean | True only for documented system errors. Requires admin role + reason log entry. |


### project_field_changes table (per change event)

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK |  |
| project_id | FK | Links to projects table |
| field_path | string | Which UPP field was changed |
| change_number | int | 1 = free, 2 = paid, 3+ = blocked |
| old_value | JSONB | Previous value |
| new_value | JSONB | New value entered |
| fee_charged_inr | int | 0 for Strike 1. Paid amount for Strike 2. |
| payment_ref | string \| null | Razorpay order ID for paid changes |
| drawings_invalidated | string[] | Drawing codes invalidated by this change |
| changed_by_user_id | FK |  |
| admin_override | boolean | True if an admin unlocked this field outside normal flow |
| admin_override_reason | text \| null | Mandatory if admin_override=true |
| created_at | timestamp |  |


## 6A.7 Ollama Pre-Lock Sanity Check (Option B Enforcement)
Before the confirmation form is shown to the user, the Ollama sanity check engine evaluates the completed UPP for logical inconsistencies. The goal is to catch genuine errors — typos, unit confusions, implausible combinations — before the user locks them in. It does NOT evaluate aesthetics, preferences, or design quality.

### Sanity check rules — seeded set

| Rule code | Check | Trigger condition | Message shown to user |
| --- | --- | --- | --- |
| SAN_PLOT_001 | Plot area implausibly small | plot.area_sqm < 20 | Your plot area is {area} sqm — that's smaller than a single parking space. Did you mean {area × 100} sqm, or enter dimensions in a different unit? |
| SAN_PLOT_002 | Plot area implausibly large | plot.area_sqm > 50000 | Your plot area is {area} sqm — larger than 5 football fields. Please confirm this is correct before proceeding. |
| SAN_PLOT_003 | Floor count vs FSI | floors × plot.area_sqm × coverage > fsi_allowed × plot.area_sqm × 1.3 | Your {floors}-floor plan would exceed the FSI limit for {city} by more than 30%. The layout algorithm will apply FSI limits automatically — but please confirm your intended floor count. |
| SAN_BUILD_001 | Budget vs built-up area | budget_inr / built_up_sqm < 800 | Your budget of Rs. {budget} works out to Rs. {per_sqft}/sqft. Ahmedabad construction costs start at Rs. 1,800/sqft. Please confirm your budget or adjust your floor count. |
| SAN_BUILD_002 | BHK vs floor count | bhk > floors × 4 | You've specified {bhk} BHK across {floors} floors. That's {per_floor} bedrooms per floor which is unusually dense. Please confirm. |
| SAN_ROOM_001 | Bathroom count vs bedroom count | bathrooms > bedrooms × 2 + 1 | You have {bathrooms} bathrooms for {bedrooms} bedrooms. That's a high ratio — please confirm, or we can adjust bathroom count now. |
| SAN_ROOM_002 | No bathroom | bathrooms == 0 | No bathrooms are specified. This is likely an error — please add at least one. |
| SAN_ROOM_003 | Kitchen count > 2 for residential | building_type == residential AND kitchens > 2 | You have {kitchens} kitchens specified. For a residential project, this is unusual. Please confirm — or did you mean 1 kitchen with a separate utility area? |
| SAN_SOIL_001 | High seismic zone + soft soil + many floors | seismic_zone IN (IV,V) AND soil_type == soft AND floors >= 3 | CRITICAL: Soft soil in Seismic Zone {zone} with {floors} floors is a high-risk combination. ArchAI will apply IS 13920 ductile detailing and may recommend pile foundations. Please confirm you have conducted a soil test — SBC assumption will be conservative. |


If any rule fires, the user sees a 'Please review before confirming' panel above the form, listing each flagged item with an Edit button. The user must either edit the flagged value or explicitly tick 'I confirm this is correct' for each flag before the submit button is enabled.
Rules that fire do NOT block the form — they require acknowledgement. The user is in control. The system is transparent about what it found and why.

## 6A.8 Form Submission — What Happens on Click
The 'CONFIRM PROJECT' button at the bottom of the form triggers the following sequence:
- Step 1: Final client-side validation — all mandatory fields present, all sanity flags acknowledged.
- Step 2: UPP JSONB written to PostgreSQL with locked=true on all HIGH/MED/LOW fields. Timestamp recorded as project.confirmed_at.
- Step 3: project_status transitions from draft → confirmed. Drawing generation queue unlocked.
- Step 4: Confirmation screen shown: 'Your project is confirmed. We are now generating your drawings.' List of what will be generated shown with estimated completion time.
- Step 5: Track A queue entry created. Track B synthesis begins immediately. Track C and D queued for after Track A.
- Step 6: Confirmation email sent to user with: project summary, list of locked fields, reminder of change policy (1 free, 1 paid, then locked), and link to their project dashboard.

## 6A.9 Design Principles — What the Form Is Not

| It IS | It is NOT |
| --- | --- |
| A transparent review of everything the user told ArchAI | A surprise terms page with legal small print |
| A plain-English explanation of exactly what locks and why | A checkbox that says 'I agree to all terms' |
| An editable form — user can change any field before submitting | A read-only summary the user cannot modify |
| A per-field lock status shown inline next to each value | A single paragraph at the bottom explaining the policy |
| A sanity-checked document that flags implausible values before locking | A blind submission that locks wrong data |
| A record the user can download as PDF (project brief) | A one-time screen that disappears after submit |
| Clear about what happens if they want to change a locked field later | Vague about change process or fees |


## 6A.10 College Demo Implementation Notes
- F2 build: form is a static HTML page populated from UPP Python dict. Lock logic is enforced in Python — fields marked locked in UPP cannot be updated via the edit endpoint.
- F2 build: Ollama sanity check runs as a Python function evaluating the UPP dict against the 9 seeded rules above. No DB table needed for F2 — rules are hardcoded in Python.
- F3 build: Full field_lock_rules and project_field_changes tables live. Razorpay Strike 2 payment flow integrated. Admin override panel in dashboard.
- College demo walkthrough: show a test project where SAN_BUILD_001 fires (budget too low). Show user acknowledging the flag. Show form submission. Show dashboard with locked fields. Attempt a Strike 1 change — show affected drawings list. Compelling demonstration of the full system.

---

<!-- FILE 8: ArchAI_Ch6B_Onboarding_Flow.docx -->

# ArchAI_Ch6B_Onboarding_Flow.docx

**ArchAI**
**Chapter 6B — User Onboarding Flow**
*From first visit to first message — every screen, every word, every decision*

# 6B.1 Overview — The Onboarding Philosophy
The onboarding flow has one goal: get the user to their first real conversation with ArchAI in under 90 seconds from landing on the site. Every screen, every piece of copy, and every decision in the flow is designed around reducing that number without cutting corners on clarity.
Three principles govern ArchAI's onboarding:
- Value before commitment — users watch the explainer and start V1 before creating an account. They see the product working before they give us their phone number.
- Language from the first second — language is detected automatically from the browser and the interface switches immediately. No language selection screen. No extra click.
- No dead ends — every screen has a clear, singular next action. There is no point in the flow where a new user has to figure out what to do.


| Spec item | Decision |
| --- | --- |
| Platform at launch | Web browser — desktop and mobile responsive. Mobile app in a later phase. |
| Sign-up methods | Google SSO, Apple SSO, or phone number + OTP. User's choice. No email+password option — reduces friction and avoids password reset flow. |
| Account required for V1? | No. Guest mode — user starts V1 immediately after the explainer video. Account creation is prompted before V2 begins (after core project data is collected). |
| Account required for Confirmation Form? | Yes. The Confirmation Form locks fields and commits data. Requires a verified account before submission. |
| Languages at launch | English, Hindi, Gujarati — all three at launch. Language auto-detected from browser settings. User can override at any point. |
| Free tier project limit | 1 active project. Starting a second project requires either completing/archiving the first, or upgrading to a paid plan. |
| Explainer video length | 60 seconds maximum. Shows: what ArchAI does → how the conversation works → what the output looks like → how much it costs. No voiceover — subtitles in all 3 languages. |
| First AI message tone | Warm, personal, curious. Matches the 'helpful neighbour' tone from Ch. 5B. Not robotic, not corporate. |



# 6B.2 Complete Onboarding Flow — Step by Step
The onboarding flow has 11 steps from landing page to first V1 question. Steps 1–4 are pre-account. Steps 5–7 are account creation (triggered mid-flow). Steps 8–11 are post-account project start.


| Step | Screen / Action | User does | System does | Time target |
| --- | --- | --- | --- | --- |
| 1 | Landing page | Reads headline, watches hero animation or video thumbnail | Detects browser language. Sets interface language. Loads explainer video thumbnail. | 0–15 sec |
| 2 | Explainer video | Watches 60-second explainer (subtitled, no voiceover) | Tracks video completion. 'Start designing' CTA appears after 30 sec (skippable). | 15–75 sec |
| 3 | Start screen (guest) | Clicks 'Start designing your home' — no sign-up yet | Creates a guest session with a temporary session ID. Stores in localStorage. | 75–80 sec |
| 4 | Language confirm (if needed) | Confirms or changes language (only shown if browser language is ambiguous) | Sets session.language. Persists choice in localStorage. | 80–85 sec |
| 5 | V1 chat begins | Reads AI greeting. Types first response. | AI sends first message (Q1 — name). V1 state machine starts (S0 → S1). | 85–120 sec |
| 6 | V1 progresses (guest) | Answers V1 questions freely — family, plot, building, budget | Collects UPP fields in session memory. Advisory triggers fire. No DB write yet. | 120–600 sec |
| 7 | Account prompt (end of V1) | Sees account prompt after floor count + BHK confirmed (minimum V1 complete) | Shows account prompt with 'Your project is saved — create a free account to continue to the detail questions and get your design.' | At V1 completion |
| 8 | Sign-up (Google / Apple / OTP) | Chooses sign-up method. Completes in one step. | Creates user record. Migrates guest session UPP to new project record in DB. Sends welcome message. | 30–60 sec |
| 9 | Welcome confirmation | Sees 'Your project is saved' screen with project summary | Renders project summary from UPP collected so far. Shows progress: 'V1 complete — continuing to preferences.' | 10–15 sec |
| 10 | V2 begins | Continues conversation — Block D (lifestyle) is next | Conversation resumes seamlessly. S5 state starts. User doesn't feel the technical transition. | Continues |
| 11 | Project dashboard access | Can now access the project dashboard at any time from the top nav | Dashboard shows project status: V1 complete, V2 in progress. Drawing generation locked until Confirmation Form. | Ongoing |



# 6B.3 Screen-by-Screen Specification

## Screen 1 — Landing Page
The landing page has one job: get the user to click 'Start designing your home' within 30 seconds. It does not try to explain everything. It shows one powerful visual and one bold claim.


| [SCREEN] LANDING PAGE   \|   All 3 languages<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI logo]                                         [EN] [HI] [GU]  [Sign in]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>HERO HEADLINE (large, bold):<br>'Your home, designed by AI.'<br>SUBHEADING:<br>'Tell ArchAI about your family, your plot, and your dreams.<br>Get a complete set of architectural drawings in minutes.'<br>[60-sec explainer video thumbnail — play button]<br>┌──────────────────────────────────────────┐<br>│   ▶  Start designing your home  (FREE)   │  ← PRIMARY CTA, large blue button<br>└──────────────────────────────────────────┘<br>TRUST STRIP:  [3 sample drawings]  [BOQ sample]  [Price comparison vs architect]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>No sign-up required to start  \|  Rs. 2,999 for a full drawing set  \|  3 languages<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Hero headline | Your home, designed by AI. | आपका घर, AI द्वारा डिज़ाइन किया गया। | તમારું ઘર, AI દ્વારા ડિઝાઇન કર્યું. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Subheading | Tell ArchAI about your family, your plot, and your dreams. Get a complete set of architectural drawings in minutes. | ArchAI को अपने परिवार, प्लॉट, और सपनों के बारे में बताएं। मिनटों में पूरा आर्किटेक्चरल ड्रॉइंग सेट पाएं। | ArchAI ને તમારા પરિવાર, પ્લોટ, અને સ્વપ્ન વિશે કહો. મિનિટોમાં સંપૂર્ণ ડ્રૉઇંગ સૅટ મળો. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Primary CTA | Start designing your home  (FREE) | अपना घर डिज़ाइन करना शुरू करें  (मुफ़्त) | ઘર ડિઝાઇન કરવાનું શરૂ કરો  (મફત) |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Footer strip | No sign-up required to start  \|  Rs. 2,999 for a full drawing set  \|  Available in English, Hindi, and Gujarati | शुरू करने के लिए कोई साइन-अप नहीं  \|  Rs. 2,999 में पूरा ड्रॉइंग सेट  \|  3 भाषाओं में उपलब्ध | શરૂ કરવા માટે Sign-up ની જરૂર નહીં  \|  Rs. 2,999 માં સંપૂર્ણ ડ્રૉઇંગ  \|  3 ભાષામાં ઉપલબ્ધ |


**Design notes:**
- One primary CTA only. No secondary CTA on the hero. No 'learn more' link. No navigation links above the fold.
- The trust strip shows real ArchAI output — an actual sample floor plan, elevation, and BOQ extract. Not stock photos or illustrations.
- Footer strip answers the three most common pre-purchase questions: is it free to try? How much does it cost? Can I use my language?
- Mobile: hero headline reduces to 28pt. Video thumbnail is full width. CTA button is full width and sticky at bottom of viewport.


## Screen 2 — Explainer Video
The 60-second explainer video is the highest-value onboarding element. It answers 'what is this?' more efficiently than any text. It is subtitled in all 3 languages. No voiceover — works in silent mode on mobile.


| Timestamp | Visual | Subtitle text (English) |
| --- | --- | --- |
| 0–5 sec | A family standing in front of an empty plot. Excited expressions. | 'Building a home is one of the biggest decisions of your life.' |
| 5–12 sec | Split screen: traditional architect (expensive, slow) vs ArchAI chat interface (fast, conversational). | 'Traditionally, you need an architect. That takes months and costs lakhs.' |
| 12–20 sec | ArchAI chat UI shown. AI asks 'How many bedrooms do you need?' — user types '3BHK'. AI responds naturally. | 'ArchAI designs your home through a conversation. Just answer questions — like talking to a knowledgeable friend.' |
| 20–30 sec | UPP filling up in real-time animation as the conversation progresses. | 'It learns about your family, your plot, your budget, your preferences — and remembers everything.' |
| 30–40 sec | Drawings appearing: floor plan, elevation, 3D render. BOQ document shown. | 'In minutes, ArchAI generates a complete set of architectural drawings and a bill of quantities.' |
| 40–50 sec | Price comparison: Architect — Rs. 50,000–3,00,000 + months. ArchAI — Rs. 2,999 + minutes. | 'A complete design for Rs. 2,999 — fraction of the cost of a traditional architect.' |
| 50–60 sec | Family reviewing drawings on a tablet together. Happy. Home being built in background. | 'Your home. Your design. Your budget. Start designing for free — no sign-up required.' |


**Video production notes:**
- No voiceover. Subtitles only. Subtitle language switches based on user's detected language.
- Animation style: clean 2D line animation with ArchAI brand colours. Not live action (too expensive for F2 build). F2 uses a slide-based video mock.
- 'Start designing' CTA button appears overlaid on the video at the 30-second mark. User can click without watching the rest.
- Video is hosted on YouTube or Vimeo with embed. If video fails to load, the CTA button is shown immediately without delay.
- F2 / college demo: the video can be a narrated screen recording of the actual ArchAI conversation and output. Real product is more convincing than animation anyway.


## Screen 3 — Guest Start Screen
After clicking the CTA, the user lands on a minimal screen that transitions them into the chat. It is not a sign-up screen. It explicitly tells them they are starting without an account.


| [SCREEN] GUEST START   \|   English shown — switches per language<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI logo]                                                              [Sign in]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>'Let's design your home.'<br>'I'll ask you a few questions about your family, your plot, and what you want.'<br>'No sign-up needed for now — you can create a free account later.'<br>Designing in:  [🇮🇳 English ▾]   ← language selector, defaults to detected lang<br>┌──────────────────────────────────────────┐<br>│          Let's start  →                  │  ← PRIMARY CTA<br>└──────────────────────────────────────────┘<br>'Already have a project?  Sign in →'        ← secondary link, small<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Headline | Let's design your home. | आइए आपका घर डिज़ाइन करते हैं। | ચાલો તમારું ઘર ડિઝાઇન કરીએ. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Subtext line 1 | I'll ask you a few questions about your family, your plot, and what you want. | मैं आपके परिवार, प्लॉट, और आपकी इच्छाओं के बारे में कुछ सवाल पूछूँगा। | હું તમારા પરિવાર, પ્લોટ, અને ઇચ્છાઓ વિશે થોડા સવાલ પૂછીશ. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Subtext line 2 | No sign-up needed for now — you can create a free account later. | अभी साइन-अप की ज़रूरत नहीं — बाद में मुफ़्त अकाउंट बना सकते हैं। | અત્યારે Sign-up ની જરૂર નહીં — પછી ફ્રી અકાઉન્ટ બનાવી શકો. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| CTA button | Let's start  → | शुरू करें  → | શરૂ કરો  → |


**Design notes:**
- Language dropdown defaults to auto-detected language. Only 3 options: English, Hindi, Gujarati. Simple flag + language name.
- 'Sign in' link is present but de-emphasised — this is not a sign-in page. Returning users can find it without it being prominent.
- No forms on this screen. No fields to fill. One click and the conversation starts.
- Mobile: full screen, minimal. Headline 28pt. CTA button full width, sticky bottom.


## Screen 4 — V1 Chat Interface (Guest Mode)
The chat interface is where the user spends most of their onboarding time. It must feel conversational, warm, and responsive. The guest mode banner is always visible — it reminds the user their session is temporary and creates a gentle urgency to create an account.


| [SCREEN] V1 CHAT — GUEST MODE   \|   English shown<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI] Designing as Guest  \|  Session saved for 24 hours  [Create free account ↗]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[AI bubble]<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Hi! I'm ArchAI — I help families design their home from scratch, step by   │<br>│  step.                                                                       │<br>│                                                                              │<br>│  Before we get into your plot and plans, can I ask your name? It just makes │<br>│  our conversation feel a bit more natural.                                   │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>12:34 PM<br>[User message — right aligned]<br>┌───────────────────────────────┐<br>│  Raju                         │<br>└───────────────────────────────┘<br>12:34 PM<br>[AI typing indicator → then response]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[Message input field — 'Type your answer...']              [Send ▶]<br>[MCQ option buttons appear here when AI asks MCQ questions]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |


**First AI message (Q1) — full text:**


| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| AI first message | Hi! I'm ArchAI — I help families design their home from scratch, step by step.  Before we get into your plot and plans, can I ask your name? It just makes our conversation feel a bit more natural. | नमस्ते! मैं ArchAI हूँ — मैं परिवारों को उनका घर शुरू से डिज़ाइन करने में मदद करता हूँ, कदम दर कदम।  आपके प्लॉट और योजनाओं पर जाने से पहले, क्या मैं आपका नाम पूछ सकता हूँ? | નમસ્તે! હું ArchAI છું — હું પરિવારોને શરૂઆતથી ઘર ડિઝાઇન કરવામાં મદદ કરું છું.  તમારા પ્લોટ અને યોજનાઓ ઉપર જઈ એ પહેલાં, શું હું તમારું નામ પૂછી શકું? |


### Chat UI Component Specification

| Component | Behaviour | Design spec |
| --- | --- | --- |
| Guest mode banner | Always visible at top. 'Session saved for 24 hours' with countdown. 'Create free account' link in blue. | Yellow background (#FFF8E1). 14px text. Dismissable after account creation. |
| AI message bubble | Left-aligned. ArchAI avatar (small icon). Light grey background. Black text. Timestamp below. | Background #F3F4F6. Border radius 12px. Max width 80% of chat area. Avatar 24px circle. |
| User message bubble | Right-aligned. No avatar. ArchAI brand blue background. White text. Timestamp below. | Background #1A5FA5. Border radius 12px. Max width 80%. White text. |
| Typing indicator | Three pulsing dots appear after user sends message. Replaced by AI response when ready. | Animated CSS. Appears within 200ms of user send. Never shows for more than 30 seconds. |
| MCQ buttons | When AI asks an MCQ question, clickable option buttons appear below the AI message. Clicking sends the option as the user's message. | White buttons with border. Full width. 44px height (touch-friendly). Single selection auto-sends. |
| SCALE input | When AI asks a scale question (1–5), a horizontal slider appears. | 1–5 labeled slider. Thumb is draggable. Submit button to confirm selection. |
| MULTI-select | When AI asks a multi-select, checkboxes appear. User selects multiple then taps 'Confirm'. | Checkbox list. 44px rows. 'Confirm selection' button at bottom. |
| Text input | Free text input field. 'Type your answer...' placeholder. Send button. Enter key sends. | Full width. 52px height. Send button on right. Disabled when AI is typing. |
| Language switcher | Accessible from top bar at any time. Changes AI response language immediately from next message. | Flag + language name dropdown. Top right corner. Persists in session and account. |
| Progress indicator | Subtle progress bar below the banner. Shows V1 completion (based on mandatory fields filled vs total mandatory fields). | Thin blue progress bar. Label: 'Project setup X% complete'. Not shown during V2. |



## Screen 5 — Account Creation Prompt (End of V1)
When the minimum V1 fields are confirmed (city, plot dimensions, floor count, BHK count, bathroom count, and budget), the AI delivers the V1→V2 handoff message and then the account prompt appears inline in the chat — not as a modal or a redirect to a new page.


| [SCREEN] ACCOUNT PROMPT — inline in chat   \|   English shown<br>──────────────────────────────────────────────────────────────────────────────────────────<br>[AI message — V1 completion summary]<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Perfect — I have your project basics. Here's what I have so far:           │<br>│                                                                              │<br>│  • Plot: 12 × 18 metres, North-facing, Satellite, Ahmedabad               │<br>│  • Building: G+1 residential, 3BHK, 2 bathrooms, covered parking           │<br>│  • Budget: Rs. 45 lakhs  \|  Soil: Medium (assumed)                         │<br>│                                                                              │<br>│  Now I'd like to ask about how you want your home to feel — your lifestyle  │<br>│  and preferences. This takes about 10–15 minutes.                           │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>┌── SAVE YOUR PROJECT ─────────────────────────────────────────────────────────┐<br>│  Your project details are saved in this browser for 24 hours.               │<br>│  Create a free account to save permanently and continue on any device.      │<br>│                                                                              │<br>│  [G]  Continue with Google        ← SSO button                             │<br>│  [A]  Continue with Apple         ← SSO button                             │<br>│  [📱] Continue with phone number  ← OTP button                             │<br>│                                                                              │<br>│  ─────────────────────────────────                                          │<br>│  [Skip for now — continue as guest]  ← small link                          │<br>└──────────────────────────────────────────────────────────────────────────────┘ |
| --- |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Prompt headline | Save your project | अपना प्रोजेक्ट सेव करें | તમારો પ્રોજેક્ટ Save કરો |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Prompt body | Your project details are saved in this browser for 24 hours. Create a free account to save permanently and continue on any device. | आपके प्रोजेक्ट की जानकारी इस ब्राउज़र में 24 घंटे तक सेव है। स्थायी रूप से सेव करने और किसी भी डिवाइस पर जारी रखने के लिए मुफ़्त अकाउंट बनाएं। | તમારી પ્રોજેક્ટ માહિતી 24 કલાક સ્ટોર છે. કાયમ Save કરવા ને ગમે ત્યાંથી ચાલુ રાખવા ફ્રી અકાઉન્ટ બનાવો. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Skip link | Skip for now — continue as guest | अभी छोड़ें — गेस्ट के रूप में जारी रखें | અત્યારે Skip — Guest તરીકે ચાલુ |


**Behaviour notes:**
- The account prompt appears as an inline card in the chat — not a modal, not a redirect. The conversation context stays visible above it.
- 'Skip for now' is a small, de-emphasised link. It allows the user to continue as a guest through V2. The prompt will appear again before the Confirmation Form (at which point it is mandatory).
- After clicking any sign-up method, the flow completes within the same browser tab. SSO uses a popup. OTP shows a phone number input below the button.
- After successful account creation: the inline card is replaced by a green confirmation message: 'Project saved to your account.' The conversation continues immediately.


## Screen 6 — Phone Number OTP Sign-Up
The OTP sign-up flow happens inline in the chat. It is a 3-step sub-flow: enter number → enter OTP → done. No redirect.


| [SCREEN] OTP SIGN-UP — 3 steps inline   \|   English shown<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Step 1 — Phone number entry:<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Enter your phone number                                                    │<br>│  ┌──────────┐ ┌─────────────────────────────────┐                          │<br>│  │  +91  ▾  │ │  98765 43210                    │                          │<br>│  └──────────┘ └─────────────────────────────────┘                          │<br>│  [Send OTP →]                                                               │<br>│  By continuing, you agree to our Terms of Use and Privacy Policy.          │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>Step 2 — OTP entry:<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Enter the 6-digit code sent to +91 98765 43210                             │<br>│  ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐                                      │<br>│  │ _ │ │ _ │ │ _ │ │ _ │ │ _ │ │ _ │                                      │<br>│  └───┘ └───┘ └───┘ └───┘ └───┘ └───┘                                      │<br>│  Resend code in 30 seconds                                                  │<br>│  [Verify →]                                                                 │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>Step 3 — Confirmation:<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  ✓  Project saved to your account.                                          │<br>│     Welcome, Raju!                                                          │<br>└──────────────────────────────────────────────────────────────────────────────┘ |
| --- |


**Technical notes:**
- OTP provider: Twilio Verify or MSG91. MSG91 preferred for India — better delivery rates, lower cost.
- OTP expires in 10 minutes. Resend button appears after 30 seconds.
- Country code defaults to +91 (India). Dropdown shows all countries but India is always at top.
- Successful OTP → user record created in PostgreSQL → guest session UPP migrated to project record → welcome confirmation shown inline.
- Failed OTP (3 attempts): account creation blocked for 15 minutes. 'Too many attempts — please try again in 15 minutes' message shown.


## Screen 7 — Post-Account Welcome Screen
After account creation, the user sees a brief project summary screen before V2 begins. This screen serves two purposes: confirm what was captured in V1, and set expectations for what comes next.


| [SCREEN] POST-ACCOUNT WELCOME   \|   English shown<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI]  Raju's Project                    [Dashboard]  [Raju ▾]  [Sign out]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>✓  Your project is saved, Raju!<br>Here's what we know so far:<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  📍 Plot:      12 × 18 m  ·  North-facing  ·  Satellite, Ahmedabad          │<br>│  🏠 Building:  G+1  ·  3BHK  ·  2 bathrooms  ·  Parking for 1 car          │<br>│  💰 Budget:    Rs. 45 lakhs  (mid-range finishes)                           │<br>│  👨‍👩‍👧‍👦 Family:   4 people  ·  No elderly members  ·  No future growth planned   │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>What's next:  I'll ask about your lifestyle preferences — how you want the home<br>to feel, what materials you like, and what services you need. About 10–15 minutes.<br>┌───────────────────────────────────────────┐<br>│  Continue designing  →                    │  ← PRIMARY CTA<br>└───────────────────────────────────────────┘<br>'Something wrong above?  Edit before continuing  →'  ← small link<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Headline | Your project is saved, [Name]! | [नाम], आपका प्रोजेक्ट सेव हो गया! | [નામ], તમારો પ્રોજેક્ટ Save થઈ ગયો! |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| What's next | I'll ask about your lifestyle preferences — how you want the home to feel, what materials you like, and what services you need. About 10–15 minutes. | मैं आपकी जीवनशैली की प्राथमिकताओं के बारे में पूछूँगा — आप घर को कैसा महसूस करना चाहते हैं, कौन सी सामग्री पसंद करते हैं, और क्या सेवाएँ चाहते हैं। लगभग 10–15 मिनट। | હું તમારી lifestyle preferences વિશે પૂછીશ — ઘર કેવું અનુભવવા ઇચ્છો, કઈ સામગ્રી ગમે, ક્યા services — આશરે 10–15 મિનિટ. |



| Element | English | Hindi | Gujarati |
| --- | --- | --- | --- |
| Edit link | Something wrong above?  Edit before continuing | ऊपर कुछ गलत है?  जारी रखने से पहले बदलें | ઉપર કઈ ખોટું?  આગળ જતા પહેલાં Edit કરો |


This screen is shown for a maximum of 30 seconds. If the user does not interact, it auto-advances to V2. The 'Edit before continuing' link takes the user back into the V1 chat to correct any captured values — before they are locked.


# 6B.4 Guest Session Technical Handling


| Scenario | What happens | Data retention |
| --- | --- | --- |
| User starts V1, does not create account, closes browser | Guest session stored in localStorage with 24-hour expiry. UPP in memory not persisted to DB. | Lost after 24 hours. No DB record. |
| User returns within 24 hours (same browser) | localStorage session ID found. Guest session restored. User continues from where they left off. 'Welcome back — continue your project?' prompt shown. | UPP restored from localStorage. No DB write yet. |
| User creates account during V1 | Guest session UPP migrated to new PostgreSQL project record. localStorage guest session ID replaced with authenticated session token. | All V1 data persisted. No data lost. |
| User creates account at Confirmation Form (final prompt) | Same as above. All V1 + V2 data migrated. Confirmation Form is shown immediately after account creation. | All data persisted. |
| User attempts Confirmation Form without account | System intercepts. Account prompt shown. 'You need a free account to save and confirm your project.' Cannot bypass. | V1+V2 data still in localStorage. Migrates on account creation. |
| Guest session expires (24 hours, no account) | localStorage cleared. User lands on landing page. 'Your session has expired — start a new project or sign in' message shown. | All data lost. User must restart. |
| User has an account and returns | Standard login flow. Existing projects shown in dashboard. User resumes active project or starts new one. | All persisted data available. |


# 6B.5 Welcome Email — Triggered on Account Creation
A welcome email is sent immediately on account creation. It serves as confirmation and a helpful nudge to continue if the user drops off after signing up.


| [SCREEN] WELCOME EMAIL   \|   English shown — sent in user's preferred language<br>──────────────────────────────────────────────────────────────────────────────────────────<br>From:    noreply@archai.in<br>To:      [user's registered contact]<br>Subject: Your ArchAI project is saved — continue designing<br>─────────────────────────────────────────────────────────────<br>Hi Raju,<br>Welcome to ArchAI! Your project has been saved.<br>Here's what you've told us so far:<br>• Plot: 12 × 18 m, North-facing, Satellite, Ahmedabad<br>• Building: G+1, 3BHK, 2 bathrooms<br>• Budget: Rs. 45 lakhs<br>[ Continue designing your home → ]   ← large CTA button<br>What happens next:<br>1. We'll ask about your lifestyle and material preferences<br>2. You'll review and confirm your project<br>3. ArchAI will generate your drawings<br>Questions? Reply to this email or visit archai.in/help<br>— The ArchAI Team<br>─────────────────────────────────────────────────────────────<br>ArchAI  ·  archai.in  ·  Ahmedabad, India<br>You received this because you created an ArchAI account.<br>Unsubscribe \| Privacy Policy |
| --- |


# 6B.6 Error States in Onboarding

| Error scenario | What user sees | What system does |
| --- | --- | --- |
| Explainer video fails to load | Video placeholder with play icon. 'Video unavailable — but you can still start for free.' CTA visible immediately. | Log video load failure. Show CTA without waiting. Video attempt retried silently. |
| SSO (Google/Apple) fails or is cancelled | 'Sign-up was cancelled — try again or use your phone number.' OTP option highlighted. | Guest session maintained. No data lost. |
| OTP not received within 60 seconds | 'Didn't get the code? Check your number or try again.' Resend button active. Support link shown. | Re-send OTP. Log delivery failure for monitoring. |
| Network drops during V1 conversation | AI typing indicator stays on screen. After 10 seconds: 'Connection lost — reconnecting...' After 30 seconds: 'We lost connection. Your answers are saved — refresh to continue.' | localStorage UPP snapshot taken every 5 messages. Restore from snapshot on reconnect. |
| Ollama NLP extraction fails | AI message: 'I didn't quite catch that — could you say it again, perhaps a bit differently?' Retries extraction once. If fails again, falls back to simpler direct question for the same field. | Log extraction failure. Increment retry counter. Switch to fallback prompt pattern. |
| Guest session localStorage blocked (private/incognito browser) | 'Your browser is in private mode — your session won't be saved automatically. Create a free account now to save your project.' Account prompt shown earlier. | Detect localStorage unavailability. Trigger account prompt at start of V1 instead of end. |
| User under 18 detected (DOB entry or explicit statement) | 'ArchAI is designed for adults planning their own home. If you are under 18, please use this with a parent or guardian.' Conversation continues normally — advisory only. | Log age-related flag in session. No restriction. |



# 6B.7 Returning User Flow
A returning user who has an account sees a different landing experience from a first-time guest. The landing page CTA changes, and the dashboard is the primary destination.


| [SCREEN] RETURNING USER — LANDING PAGE   \|   Authenticated user detected<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI logo]                  Welcome back, Raju  [Dashboard]  [Raju ▾]  [Sign out]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>'Welcome back, Raju!'<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Your active project                                                        │<br>│  ─────────────────────────────────────────────────────────────────────────  │<br>│  3BHK G+1  ·  Satellite, Ahmedabad  ·  Rs. 45L                            │<br>│  Status: V2 in progress — lifestyle preferences  (65% complete)            │<br>│                                                                              │<br>│  [Continue designing →]              [View project dashboard →]            │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>[+ Start a new project]  ← secondary link (disabled if free tier has active project)<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |


Free tier returning user with active project — 'Start a new project' is shown but disabled with a tooltip: 'Free accounts support 1 active project. Complete or archive your current project to start a new one, or upgrade to a paid plan.'


# 6B.8 Build Phase Implementation Notes

| Phase | Onboarding scope | What is live | What is mocked / placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | Landing page + explainer + chat V1 + account prompt flow | Working chat V1 with Ollama NLP extraction. Working OTP (or mock OTP for demo). Google SSO if time allows. localStorage guest session. | Explainer video is a narrated screen recording. No Apple SSO. No welcome email. Account prompt is shown but account creation stores in local SQLite, not production PostgreSQL. |
| F3 | Full onboarding as specced | All SSO options live. Production PostgreSQL. Welcome email via SendGrid. Full guest session migration. | None — all features live. |
| F4 | Onboarding A/B testing | A/B test: 60-second video vs 30-second video. A/B test: account prompt at end of V1 vs after Q15 (language question) vs at start. | — |
| F5 | Mobile app onboarding | iOS and Android native app with same flow. Biometric sign-in (Face ID, fingerprint). | — |


**College demo walkthrough for onboarding (5-minute demo segment):**
- Open the landing page in browser. Show hero headline and trust strip. Click 'Start designing'.
- Show the guest start screen. Change language to Hindi or Gujarati to demonstrate multilingual. Switch back to English.
- Show V1 conversation starting. Answer Q1 (name). Show AI personalising immediately with the name.
- Answer 4–5 V1 questions naturally. Show MCQ buttons appearing for MCQ questions. Show the conversational tone.
- Reach the V1 completion point. Show the account prompt appearing inline in the chat.
- Complete mock OTP sign-up. Show the post-account welcome screen with V1 summary.
- Show the project dashboard link appearing in the top nav. Click to show the dashboard (covered in Ch. 17).

---

<!-- FILE 9: ArchAI_Ch7_UPP_Schema.docx -->

# ArchAI_Ch7_UPP_Schema.docx

**ArchAI**
**Chapter 7 — User Project Profile (UPP) Schema**
*Complete JSONB schema · All 200+ fields · Lock metadata · Interior sub-object · MEP sub-object*

# 7.1 Overview — What the UPP Is
The User Project Profile (UPP) is the single source of truth for every project in ArchAI. It is a PostgreSQL JSONB column on the projects table that stores every answer collected during V1 and V2, every extracted field value, every lock status, every conflict resolution, and every preference that drives the design.
The UPP is the contract between the conversation engine and every downstream system — Track A, Track B, Track C, Track D, the advisory engine, the confirmation form, the dashboard, and the notification system all read from the UPP. Nothing is computed from the raw conversation messages — all usable data lives in the UPP.


| UPP property | Value |
| --- | --- |
| Storage | PostgreSQL JSONB column on projects table. One row per project. |
| Size | Typically 15-40 KB per project. Well within PostgreSQL JSONB limits. |
| Validation | Pydantic model (Python) validates structure on every write. Invalid writes rejected. |
| Locking | After Confirmation Form submission: locked fields have locked=true in their lock_meta. FastAPI enforces lock — rejects updates to locked fields without a valid change_request_id. |
| Versioning | Full UPP snapshot stored in upp_history table on every change. Rollback possible to any previous version. |
| Access pattern | Read frequently (every conversation message, every dashboard load). Write infrequently (after each extraction batch). Reads are cheap — JSONB indexed on key fields. |
| Languages | All text values stored in English internally. Hindi/Gujarati conversation text stored in conversation_messages table, not in UPP. |



# 7.2 Top-Level UPP Structure

| UPP — top-level structure (all sub-objects expanded in subsequent sections)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>{<br>// ── META ─────────────────────────────────────────────────────────────────<br>'project_id':           'uuid',<br>'user_id':              'uuid \| null',          // null for guest sessions<br>'created_at':           'ISO8601 timestamp',<br>'confirmed_at':         'ISO8601 timestamp \| null',<br>'session_language':     'english \| hindi \| gujarati',<br>'project_status':       'draft \| v1_complete \| v2_complete \| confirmed \| generating \| complete',<br>'plan_tier':            'free \| basic \| complete \| premium \| pro',<br>'is_guest_session':     'boolean',<br>// ── USER ─────────────────────────────────────────────────────────────────<br>'user': { ... },               // Section 7.3<br>// ── FAMILY ───────────────────────────────────────────────────────────────<br>'family': { ... },             // Section 7.4<br>// ── PROJECT CONTEXT ───────────────────────────────────────────────────────<br>'project': { ... },            // Section 7.5<br>// ── PLOT ─────────────────────────────────────────────────────────────────<br>'plot': { ... },               // Section 7.6 — ALL FIELDS LOCKED AFTER CONFIRM<br>// ── BUILDING ─────────────────────────────────────────────────────────────<br>'building': { ... },           // Section 7.7 — ALL FIELDS LOCKED AFTER CONFIRM<br>// ── ROOMS ────────────────────────────────────────────────────────────────<br>'rooms': { ... },              // Section 7.8 — COUNTS LOCKED, PREFERENCES EDITABLE<br>// ── PARKING ──────────────────────────────────────────────────────────────<br>'parking': { ... },            // Section 7.9 — LOCKED<br>// ── LIFESTYLE ────────────────────────────────────────────────────────────<br>'lifestyle': { ... },          // Section 7.10 — ALL EDITABLE<br>// ── PREFERENCES ──────────────────────────────────────────────────────────<br>'preferences': { ... },        // Section 7.11 — ALL EDITABLE<br>// ── INTERIOR ─────────────────────────────────────────────────────────────<br>'interior': { ... },           // Section 7.12 — ALL EDITABLE (Track C inputs)<br>// ── MEP ──────────────────────────────────────────────────────────────────<br>'mep': { ... },                // Section 7.13 — ALL EDITABLE (Track D inputs)<br>// ── EXTERIOR ─────────────────────────────────────────────────────────────<br>'exterior': { ... },           // Section 7.14 — ALL EDITABLE<br>// ── CONFLICT & ADVISORY LOG ───────────────────────────────────────────────<br>'conflict_log':   [],          // Array of detected conflict events<br>'skip_log':       [],          // Array of skipped questions with reason<br>'advisory_queue': [],          // Array of advisory items triggered for this project<br>// ── TRACK OUTPUTS ─────────────────────────────────────────────────────────<br>'track_a_status':  'pending \| running \| complete \| failed',<br>'track_b_status':  'pending \| running \| complete \| failed',<br>'track_c_status':  'not_purchased \| pending \| running \| complete \| failed',<br>'track_d_status':  'not_purchased \| pending \| running \| complete \| failed',<br>} |
| --- |



# 7.3 user sub-object

| UPP.user — user identity and communication preferences<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'user': {<br>'name':                   'string \| null',<br>'first_name':             'string \| null',    // extracted from name<br>'preferred_language':     'english \| hindi \| gujarati',<br>'previous_home_type':     'flat \| house \| null',<br>'is_construction_professional': 'boolean',<br>'contractor_status':      'own_contractor \| needs_vendor \| null',<br>} |
| --- |


# 7.4 family sub-object

| UPP.family — family composition and life stage<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'family': {<br>'total_occupants':        'integer \| null',<br>'age_groups':             ['child' \| 'teen' \| 'adult' \| 'elderly'],  // array<br>'has_elderly':            'boolean',<br>'has_children':           'boolean',<br>'has_teens':              'boolean',<br>'has_differently_abled':  'boolean',<br>'mobility_aid':           'wheelchair \| walker \| none \| null',<br>'has_wfh':                'boolean',<br>'wfh_count':              'integer \| null',   // number of WFH family members<br>'has_pets':               'boolean',<br>'pet_type':               'dog_small \| dog_large \| cat \| other \| null',<br>'future_growth_expected': 'boolean',<br>'future_growth_type':     'new_child \| parent_joining \| general \| null',<br>'future_accessibility_need': 'boolean',<br>} |
| --- |


# 7.5 project sub-object

| UPP.project — project context and motivation<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'project': {<br>'primary_reason':         'first_home \| upgrade \| growing_family \| retirement \| investment \| null',<br>'residence_type':         'permanent \| holiday_second_home \| null',<br>'target_completion':      'string \| null',    // free text from Q12<br>'plot_ownership_status':  'purchased \| planning \| null',<br>'plot_context':           'gated_society \| independent_public_road \| null',<br>'budget_inr':             'integer \| null',<br>'budget_range_min':       'integer \| null',<br>'budget_range_max':       'integer \| null',<br>'budget_flexibility':     'strict \| moderate \| flexible \| null',<br>} |
| --- |


# 7.6 plot sub-object — LOCKED fields
All plot fields are locked after Confirmation Form submission. Every field has a lock_meta object tracking change history.


| UPP.plot — plot dimensions, soil, location, regulatory<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'plot': {<br>// ── DIMENSIONS (LOCKED, HIGH impact) ──────────────────────────────────<br>'length_m':          { 'value': float, 'locked': true, 'lock_meta': { ... } },<br>'width_m':           { 'value': float, 'locked': true, 'lock_meta': { ... } },<br>'area_sqm':          { 'value': float, 'locked': true, 'lock_meta': { ... } },<br>'length_raw':        'float \| null',    // original user input before conversion<br>'width_raw':         'float \| null',<br>'unit_entered':      'feet \| metres \| gaj \| sqft \| unknown',<br>// ── SHAPE (LOCKED, HIGH) ───────────────────────────────────────────────<br>'shape':             { 'value': 'rectangular \| L_shaped \| triangular \| chamfered \| irregular', 'locked': true, 'lock_meta': { ... } },<br>'shape_details':     'string \| null',   // for non-rectangular plots<br>'chamfer_m':         'float \| null',<br>// ── LOCATION (LOCKED, HIGH) ────────────────────────────────────────────<br>'city':              { 'value': 'string', 'locked': true, 'lock_meta': { ... } },<br>'area_locality':     'string \| null',<br>'state':             'string \| null',<br>'country':           'string',           // default India<br>'country_id':        'FK to countries table',<br>'jurisdiction':      'string \| null',    // AUDA \| AMC \| local body<br>// ── ORIENTATION (LOCKED, MED) ──────────────────────────────────────────<br>'road_facing_direction': { 'value': 'north \| south \| east \| west', 'locked': true, 'lock_meta': { ... } },<br>'road_position':         'front \| side \| rear \| null',<br>'is_corner_plot':        'boolean',<br>// ── SOIL & STRUCTURAL (LOCKED, HIGH) ──────────────────────────────────<br>'soil_type':         { 'value': 'hard_rock \| medium \| soft \| black_cotton \| unknown', 'locked': true, 'lock_meta': { ... } },<br>'soil_type_assumed': 'boolean',          // true if user said unknown — medium assumed<br>'sbc_kpa':           'float \| null',     // Safe Bearing Capacity from soil test or assumed<br>'soil_test_done':    'boolean',<br>'seismic_zone':      { 'value': 'II \| III \| IV \| V', 'locked': true, 'lock_meta': { ... } },<br>'wind_speed_ms':     'float \| null',     // from CountryStandards<br>// ── REGULATORY ────────────────────────────────────────────────────────<br>'road_width_m':      'float \| null',<br>'fsi_value':         'float \| null',<br>'fsi_known':         'boolean',<br>'fsi_type':          'standard \| premium_tdr \| null',<br>'fsi_calculated':    'boolean',<br>// ── SITE CONDITIONS ───────────────────────────────────────────────────<br>'slope_type':        'flat \| gentle \| moderate \| steep',<br>'slope_direction':   'string \| null',<br>'flood_risk':        'boolean \| mild \| high \| below_road',<br>'plinth_height_mm':  'integer',          // default 450<br>'has_existing_structure': 'boolean',<br>'has_trees_to_preserve':  'boolean',<br>'has_borewell':      'boolean',<br>'water_table':       'normal \| high \| seasonal_high \| null',<br>'adjacent_structures': 'none \| one_side \| multiple_sides \| party_wall',<br>'party_wall_agreement': 'boolean \| not_applicable \| null',<br>// ── SETBACKS (from CountryStandards, not user input) ──────────────────<br>'front_setback_m':   'float',<br>'side_setback_m':    'float',<br>'rear_setback_m':    'float',<br>'buildable_area_sqm': 'float',           // computed: plot - setbacks<br>} |
| --- |


## 7.6.1 lock_meta structure (shared by all locked fields)

| lock_meta — embedded in every locked field object<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'lock_meta': {<br>'locked_at':              'ISO8601 timestamp',<br>'locked_by_form_version': 'string',<br>'change_count':           'integer',     // 0 = no changes yet<br>'max_changes':            2,             // always 2 (1 free + 1 paid)<br>'impact_tier':            'HIGH \| MED \| LOW',<br>'change_fee_inr':         'integer',     // 499 \| 999 \| 1999<br>'change_log': [<br>{<br>'change_number':       'integer',    // 1 or 2<br>'changed_at':          'ISO8601 timestamp',<br>'old_value':           'any',<br>'new_value':           'any',<br>'fee_charged':         'integer',    // 0 for change 1, fee for change 2<br>'payment_ref':         'string \| null',  // Razorpay order ID<br>'drawings_invalidated': ['SITE', 'FP_GF', ...]<br>}<br>]<br>} |
| --- |



# 7.7 building sub-object — LOCKED fields

| UPP.building — building type, floors, structure<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'building': {<br>'floor_count':            { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'use_type':               { 'value': 'residential \| mixed_use_commercial \| mixed_use_rental \| residential_with_home_office', 'locked': true, 'lock_meta': { ... } },<br>'bhk_label':              'string',              // e.g. 3BHK<br>'total_bua_sqm':          { 'value': 'float', 'locked': true, 'lock_meta': { ... } },<br>'provision_extra_floor':  { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'commercial_on_gf':       { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_basement':           { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'basement_use':           'parking_only \| parking_storage \| parking_plus_occupied \| null',<br>'ceiling_height_preference': 'standard_3m \| tall_3_6m \| double_height \| mixed',<br>'has_usable_terrace':     'boolean',<br>'has_lift_provision':     'boolean',<br>'lift_shaft_size_m':      1.6,<br>} |
| --- |


# 7.8 rooms sub-object — COUNTS locked, PREFERENCES editable

| UPP.rooms — room counts (locked) and preferences (editable)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'rooms': {<br>// ── LOCKED COUNTS ────────────────────────────────────────────────────<br>'bedroom_count':   { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'bathroom_count':  { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'kitchen_count':   { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'living_count':    { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'dining_combined_with_living': { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_pooja_room':  { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_utility':     { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_study':       { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_store':       { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'has_servant_quarters': { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'ground_floor_bedroom_required': { 'value': 'boolean', 'locked': true, 'lock_meta': { ... } },<br>'custom_rooms':    [{ 'type': 'string', 'placement_preference': 'string' }],<br>// ── EDITABLE PREFERENCES ─────────────────────────────────────────────<br>'master_bedroom': {<br>'has_attached_bath':     'boolean',<br>'has_private_balcony':   'boolean',<br>'size_preference':       'standard \| large \| null',<br>},<br>'kitchen': {<br>'layout_type':           'closed \| open \| semi_open',<br>'preferred_orientation': 'south_east \| east \| garden_adjacent \| none',<br>'countertop_material':   'granite \| quartz \| marble \| corian \| stainless_steel \| null',<br>'cabinet_finish':        'laminate \| acrylic_gloss \| pu_painted \| wood_veneer \| matte \| null',<br>},<br>'bathroom': {<br>'fittings_preference':   'western_wc_shower \| western_wc_bathtub \| indian_wc \| null',<br>'tile_preference':       'string \| null',<br>},<br>'pooja_room': {<br>'type':                  'full_room \| niche \| null',<br>'size_sqm':              'float \| null',<br>},<br>'living_room': {<br>'has_tv_wall':           'boolean',<br>'size_preference':       'standard \| large \| null',<br>},<br>'has_formal_dining':       'boolean',<br>'has_breakfast_counter':   'boolean',<br>} |
| --- |


# 7.9 parking sub-object — LOCKED

| UPP.parking<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'parking': {<br>'type':            { 'value': 'none \| stilt \| basement \| surface', 'locked': true, 'lock_meta': { ... } },<br>'car_count':       { 'value': 'integer', 'locked': true, 'lock_meta': { ... } },<br>'two_wheeler_count': 'integer',<br>'ev_charging_provision': 'boolean',<br>} |
| --- |


# 7.10 lifestyle sub-object — ALL EDITABLE

| UPP.lifestyle — how the family lives and uses the home<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'lifestyle': {<br>'entertaining_frequency': 'rarely \| occasional \| regularly \| very_often',<br>'cooking_style':          'serious_daily \| moderate \| minimal',<br>'outdoor_space_priority': 'integer 1-5',<br>'natural_light_priority': 'integer 1-5',<br>'hobby_spaces':           ['music \| gym \| home_theatre \| art_studio \| other'],<br>'av_room_spec':           'casual \| dedicated_theatre \| audiophile \| null',<br>'gym_equipment_type':     'cardio \| mixed \| heavy_weights \| null',<br>'storage_priority':       'low \| moderate \| high',<br>'bedroom_privacy_preference': 'clustered \| separated_master \| floors_separated',<br>'open_plan_preference':   'open \| closed \| semi_open',<br>'has_service_entrance':   'boolean',<br>} |
| --- |


# 7.11 preferences sub-object — ALL EDITABLE

| UPP.preferences — Vastu, sustainability, security beliefs<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'preferences': {<br>'vastu_compliance_level':      'strict \| general \| none \| none_assumed',<br>'vastu_vs_layout_priority':    'vastu \| layout \| case_by_case',<br>'auspicious_entrance_direction': 'north \| south \| east \| west \| avoid_south \| vastu_standard \| custom \| null',<br>'vertical_stacking_beliefs':   ['no_bedroom_above_pooja', ...],<br>'auspicious_stair_count':      'integer \| odd_any \| none \| null',<br>'has_tulsi_spot':              'boolean',<br>'tulsi_placement':             'ne_corner \| flexible \| null',<br>'custom_beliefs_notes':        'string \| null',<br>'sustainability_level':        'none \| moderate \| full',<br>'security_level':              'basic \| standard \| high',<br>'material_exclusions':         ['high_voc', 'formaldehyde', ...],<br>} |
| --- |


# 7.12 interior sub-object — ALL EDITABLE (Track C inputs)

| UPP.interior — style, materials, colours, finishes<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'interior': {<br>// ── STYLE ────────────────────────────────────────────────────────────<br>'style_description_raw':    'string \| null',    // free text from Q47<br>'reference_description':    'string \| null',    // free text from Q48<br>'style_archetype':          'warm_contemporary \| modern_minimal \| indian_traditional \| scandinavian \| indo_contemporary \| rustic_modern \| colonial \| eclectic \| luxury_modern \| budget_neutral',<br>'style_confidence':         'HIGH \| MED \| LOW',<br>'all_default':              'boolean',          // true if user skipped Block D<br>// ── COLOUR ───────────────────────────────────────────────────────────<br>'colour_temperature_preference': 'warm \| cool \| mixed \| ai_recommended',<br>'natural_light_driven_lrv': 'boolean',          // true if natural light is priority 4-5<br>// ── MATERIALS ────────────────────────────────────────────────────────<br>'finish_quality_tier':      'basic \| mid_range \| premium \| luxury',<br>'finish_default':           'boolean',          // true if user skipped Block F<br>'flooring_preference':      'vitrified_tile \| marble \| engineered_wood \| epoxy \| ai_recommended \| null',<br>'window_frame_preference':  'aluminium \| upvc \| wood \| steel \| ai_recommended \| null',<br>'grill_preference':         'security_all \| decorative \| ground_floor_only \| none',<br>'main_door_preference':     'solid_wood \| engineered_wood \| steel \| flush \| null',<br>'false_ceiling_rooms':      ['living', 'master_bedroom', 'all', ...],<br>'privacy_glass_notes':      'string \| null',<br>// ── LIGHTING ─────────────────────────────────────────────────────────<br>'false_ceiling_lighting':   'boolean',<br>// ── PAINT ────────────────────────────────────────────────────────────<br>'colour_palette_generated': 'boolean',<br>} |
| --- |


# 7.13 mep sub-object — ALL EDITABLE (Track D inputs)

| UPP.mep — MEP services and technology preferences<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'mep': {<br>// ── ELECTRICAL ───────────────────────────────────────────────────────<br>'ac_rooms':                 ['master_bedroom', 'living_room', ...],<br>'ac_conduit_all_bedrooms':  'boolean',<br>'all_default':              'boolean',<br>// ── WATER HEATING ────────────────────────────────────────────────────<br>'water_heating_type':       'individual_electric \| solar_central \| solar_with_backup \| null',<br>'water_source':             'municipal \| borewell \| both',<br>'water_tank_capacity_litres': 'integer \| null',<br>'has_dual_tank_system':     'boolean',<br>// ── LEGAL & RAINWATER ────────────────────────────────────────────────<br>'has_rwh':                  'boolean',<br>'rwh_legal_advisory':       'boolean',<br>// ── SECURITY ─────────────────────────────────────────────────────────<br>'cctv_count':               'integer',<br>'cctv_positions':           ['gate', 'parking', 'front_entry', ...],<br>'has_video_door_phone':     'boolean',<br>'vdp_type':                 'wired \| smart_wifi \| null',<br>// ── ENERGY ───────────────────────────────────────────────────────────<br>'solar_provision':          'none \| conduit_only \| structural_and_conduit \| full_system',<br>'solar_design_scope':       'conduit_only \| full_system \| null',<br>'has_ev_charging':          'boolean',<br>// ── SMART HOME ───────────────────────────────────────────────────────<br>'smart_home_level':         'none \| basic_conduit \| standard \| full_knx',<br>// ── BACKUP POWER ─────────────────────────────────────────────────────<br>'backup_power_type':        'none \| inverter \| generator',<br>// ── FIRE SAFETY ──────────────────────────────────────────────────────<br>'fire_safety_level':        'none \| minimum \| standard \| enhanced',<br>} |
| --- |


# 7.14 exterior sub-object — ALL EDITABLE

| UPP.exterior — compound wall, gate, visibility<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'exterior': {<br>'finish_preference':        'smooth_paint \| textured_paint \| stone_cladding \| combination \| null',<br>'compound_wall_type':       'none \| standard_plastered \| high_rear_side \| premium_stone',<br>'gate_type':                'manual_swing \| manual_sliding \| electric_sliding \| electric_swing \| null',<br>'visibility_preference':    'open \| moderate \| private',<br>} |
| --- |



# 7.15 conflict_log and skip_log arrays

| UPP.conflict_log — array of detected conflict events<br>──────────────────────────────────────────────────────────────────────────────────────────<br>'conflict_log': [<br>{<br>'rule_code':      'CONF_NUM_001',<br>'detected_at':    'ISO8601 timestamp',<br>'field_a':        'rooms.bedroom_count',<br>'value_a':        3,<br>'field_b':        'project.bhk_label',<br>'value_b':        '4BHK',<br>'status':         'resolved',<br>'resolved_at':    'ISO8601 timestamp',<br>'resolution':     'User confirmed 3 bedrooms. bhk_label updated to 3BHK.',<br>'resolved_field': 'project.bhk_label',<br>'resolved_value': '3BHK'<br>}<br>]<br>'skip_log': [<br>{<br>'question_id':    'Q63',<br>'block':          'E',<br>'reason':         'vastu_compliance_level=none — entire Vastu block skipped',<br>'skipped_at':     'ISO8601 timestamp',<br>'default_applied': 'preferences.vastu_compliance_level=none'<br>}<br>] |
| --- |



# 7.16 PostgreSQL Table Definition

| SQL — projects table with UPP JSONB column<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CREATE TABLE projects (<br>id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),<br>user_id           UUID REFERENCES users(id) ON DELETE SET NULL,<br>session_id        UUID REFERENCES conversation_sessions(id),<br>-- UPP: the single source of truth for all project data<br>upp               JSONB NOT NULL DEFAULT '{}',<br>-- Denormalised key fields for fast querying without JSONB parsing<br>city              TEXT GENERATED ALWAYS AS (upp->>'plot'->>'city') STORED,<br>floor_count       INTEGER GENERATED ALWAYS AS ((upp->'building'->>'floor_count')::int) STORED,<br>bedroom_count     INTEGER GENERATED ALWAYS AS ((upp->'rooms'->>'bedroom_count')::int) STORED,<br>budget_inr        BIGINT GENERATED ALWAYS AS ((upp->'project'->>'budget_inr')::bigint) STORED,<br>plan_tier         TEXT GENERATED ALWAYS AS (upp->>'plan_tier') STORED,<br>project_status    TEXT GENERATED ALWAYS AS (upp->>'project_status') STORED,<br>created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW(),<br>confirmed_at      TIMESTAMPTZ,<br>track_a_started_at TIMESTAMPTZ,<br>track_a_completed_at TIMESTAMPTZ,<br>track_b_completed_at TIMESTAMPTZ,<br>updated_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()<br>);<br>-- Indexes for common query patterns<br>CREATE INDEX idx_projects_user_id ON projects(user_id);<br>CREATE INDEX idx_projects_status  ON projects(project_status);<br>CREATE INDEX idx_projects_city    ON projects(city);<br>CREATE INDEX idx_projects_upp_gin ON projects USING GIN (upp);<br>-- UPP history table for full versioning<br>CREATE TABLE upp_history (<br>id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),<br>project_id  UUID REFERENCES projects(id) ON DELETE CASCADE,<br>upp_snapshot JSONB NOT NULL,<br>changed_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),<br>change_reason TEXT,     -- 'v1_extraction' \| 'v2_extraction' \| 'confirmation' \| 'field_change'<br>changed_by  UUID        -- user_id or NULL for system changes<br>); |
| --- |



# 7.17 Build Phase Notes

| Phase | UPP scope | What is live | What is placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | Core fields only | plot, building, rooms (counts), family, project, preferences.vastu_compliance_level. Lock meta for HIGH impact fields. Stored in SQLite for demo. | interior sub-object (empty). mep sub-object (empty). exterior sub-object (empty). conflict_log (empty array). advisory_queue (empty). |
| F3 | Full UPP | All sub-objects live. PostgreSQL production. Full lock enforcement. Full conflict_log and skip_log. UPP history table active. | — |
| F4 | UPP analytics | Anonymised UPP aggregation for product insights — most common room counts, budgets, Vastu preferences by city. | — |


---

<!-- FILE 10: ArchAI_Ch8_Track_A_Structural.docx -->

# ArchAI_Ch8_Track_A_Structural.docx

**ArchAI**
**Chapter 8 — Track A: Structural Drawing Engine**
*Pipeline · Column grid · Room layout · Foundation · Staircase · Slab & beam · IS codes · SVG generation · BOQ · Approval drawings*

# 8.1 Track A Overview — What the Structural Engine Does
Track A is the C++ computational engine at the heart of ArchAI. It takes the confirmed, locked UPP as its only input and produces the complete structural drawing package as its output. It runs entirely offline — no AI, no internet, no external dependency. It is deterministic: the same UPP always produces the same drawings.
Track A runs after the user submits the Confirmation Form. It typically completes in 2–5 minutes on a standard server. The output is a set of SVG files — one per drawing — that are then converted to PDF for download and rendered in the in-browser drawing viewer.


| Property | Value |
| --- | --- |
| Language | C++17 with standard library. No external graphics libraries in core engine. SVG output is hand-generated XML. |
| Input | Confirmed UPP JSONB (deserialized from PostgreSQL via FastAPI bridge) |
| Output | 18 SVG files (or subset per plan tier) + 1 structural BOQ JSON + 1 engine_log JSON |
| Execution model | Single-threaded per project. Stateless. Can run multiple projects in parallel on separate threads. |
| Execution time | 2–5 minutes for a standard G+1 3BHK. G+2 or larger: up to 10 minutes. |
| Error handling | Any IS code violation that cannot be auto-resolved halts generation. Error code + field written to engine_log. FastAPI surfaces to user. |
| Determinism | Same UPP → same output. No randomness. Seeded pseudo-random only for layout tiebreakers (same seed per project_id). |
| CountryStandards access | Engine reads from PostgreSQL CountryStandards tables at startup. Cached in-memory for the duration of the run. |



# 8.2 Track A Pipeline — 12-Step Execution Sequence
The engine executes in strict sequential order. Each step depends on the output of the previous. Steps cannot be reordered or parallelised except where explicitly noted.


| Step | Name | Input | Output | IS codes applied | Estimated time |
| --- | --- | --- | --- | --- | --- |
| 1 | UPP validation & standards load | UPP JSON from FastAPI | Validated UPP struct + CountryStandards struct loaded into memory | None — pre-computation | < 1 sec |
| 2 | Site plan generation | UPP.plot + CountryStandards.setbacks | SITE.svg — plot boundary, setbacks, road, parking outline, north arrow | GDCR setback rules, road width FSI rules | 5–10 sec |
| 3 | FSI & BUA calculation | UPP.plot + UPP.building + CountryStandards.fsi | BUA_remaining float. Floor count vs FSI check. If BUA exceeded: halt + error FSI_EXCEEDED | GDCR FSI rules per city + road width | < 1 sec |
| 4 | Column grid generation | UPP.rooms + UPP.building + BUA_remaining | ColumnGrid struct — grid of column positions (x,y) with span lengths | IS 456: max L/d ratio, min column spacing 3m, max span 6m for standard residential | 10–20 sec |
| 5 | Room layout algorithm | UPP.rooms + UPP.preferences + ColumnGrid | RoomLayout struct — each room assigned a bounding box within the column grid | IS 456 room area minimums, NBC corridor widths, NBC staircase dimensions | 20–40 sec |
| 6 | Foundation design | UPP.plot.soil_type + UPP.plot.sbc_kpa + UPP.building + ColumnGrid | FoundationSpec struct — foundation type, depth, width per column footing | IS 1904 (foundation), IS 1893 seismic zone check | 10–15 sec |
| 7 | Staircase design | RoomLayout + UPP.building + UPP.preferences.auspicious_stair_count | StaircaseSpec struct — position, step count, riser, tread, headroom | NBC Part 4 staircase rules, IS 456 stair slab | 5–10 sec |
| 8 | Slab & beam sizing | RoomLayout + ColumnGrid + UPP.building | SlabSpec + BeamSpec per span — thickness, reinforcement tier | IS 456 slab L/d ratio, IS 13920 ductile detailing if seismic Zone III+ | 15–25 sec |
| 9 | RCC detailing | SlabSpec + BeamSpec + FoundationSpec + IS 13920 flag | RCC_Detail struct — bar sizes, spacing, cover, hooks per element type | IS 456, IS 13920 (seismic), IS 1786 (steel grade) | 10–15 sec |
| 10 | SVG drawing generation | All structs from steps 2–9 | 18 SVG files (or subset per plan tier). Each drawing is a standalone SVG file. | Per drawing — title block, scale bar, north arrow per IS 962 drawing standards | 30–60 sec |
| 11 | BOQ generation | All structs + CountryStandards.boq_rates | structural_boq.json — item-wise quantities, unit rates, totals | IS 1200 method of measurement | 10–20 sec |
| 12 | Output packaging & log | All SVG files + BOQ JSON | engine_log.json (status, warnings, IS code flags), output_manifest.json (file list + sizes) | — | < 5 sec |



# 8.3 Input / Output Contract — FastAPI Bridge
The C++ engine communicates with FastAPI through a well-defined JSON contract. FastAPI serialises the UPP from PostgreSQL and writes it to a temp file. The C++ engine reads the file, processes it, and writes output files to a designated output directory. FastAPI then reads the output manifest and stores the files.

## 8.3.1 Input JSON structure

| INPUT — upp_input.json (written by FastAPI, read by C++ engine)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>{<br>'project_id': 'uuid',<br>'confirmed_at': '2026-06-15T10:32:00Z',<br>'plan_tier': 'basic \| complete \| premium \| pro',<br>'upp': {<br>'user': { 'name': 'Raju', 'preferred_language': 'english' },<br>'plot': {<br>'length_m': 12.0,<br>'width_m': 18.0,<br>'area_sqm': 216.0,<br>'shape': 'rectangular',<br>'road_facing_direction': 'north',<br>'soil_type': 'medium',<br>'sbc_kpa': 150,<br>'seismic_zone': 'III',<br>'slope_type': 'flat',<br>'road_width_m': 7.5,<br>'flood_risk': false,<br>'plinth_height_mm': 450<br>},<br>'building': {<br>'floor_count': 2,<br>'use_type': 'residential',<br>'provision_extra_floor': true,<br>'ceiling_height_preference': 'standard_3m',<br>'has_usable_terrace': true<br>},<br>'rooms': {<br>'bedroom_count': 3,<br>'bathroom_count': 2,<br>'master_bedroom': { 'has_attached_bath': true },<br>'kitchen': { 'layout_type': 'closed', 'preferred_orientation': 'south_east' },<br>'has_pooja_room': true,<br>'has_study': false,<br>'has_utility': true,<br>'has_store': true<br>},<br>'parking': { 'type': 'stilt', 'car_count': 1 },<br>'preferences': {<br>'vastu_compliance_level': 'general',<br>'vastu_vs_layout_priority': 'case_by_case',<br>'auspicious_stair_count': 'odd_any'<br>},<br>'project': { 'budget_inr': 4500000, 'budget_flexibility': 'moderate' }<br>},<br>'country_standards': {<br>'city': 'Ahmedabad',<br>'state': 'Gujarat',<br>'country': 'India',<br>'jurisdiction': 'AUDA',<br>'seismic_zone': 'III',<br>'wind_speed_ms': 39,<br>'fsi_base': 1.8,<br>'front_setback_m': 3.0,<br>'side_setback_m': 1.5,<br>'rear_setback_m': 1.5,<br>'max_height_m': 15.0,<br>'drawing_standard': 'IS_962',<br>'currency': 'INR'<br>}<br>} |
| --- |


## 8.3.2 Output manifest structure

| OUTPUT — output_manifest.json (written by C++ engine, read by FastAPI)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>{<br>'project_id': 'uuid',<br>'generation_status': 'success \| partial \| failed',<br>'generated_at': '2026-06-15T10:34:22Z',<br>'duration_seconds': 142,<br>'plan_tier': 'basic',<br>'drawings': [<br>{ 'code': 'SITE', 'filename': 'SITE.svg', 'size_bytes': 45230, 'scale': '1:200', 'sheet_size': 'A2' },<br>{ 'code': 'FP_GF', 'filename': 'FP_GF.svg', 'size_bytes': 82410, 'scale': '1:100', 'sheet_size': 'A1' },<br>{ 'code': 'FP_FF', 'filename': 'FP_FF.svg', 'size_bytes': 79320, 'scale': '1:100', 'sheet_size': 'A1' },<br>{ 'code': 'BOQ_STRUCT', 'filename': 'BOQ_STRUCT.svg', 'size_bytes': 31200, 'scale': 'NTS', 'sheet_size': 'A3' },<br>{ 'code': 'RPT', 'filename': 'RPT.svg', 'size_bytes': 28900, 'scale': 'NTS', 'sheet_size': 'A3' }<br>],<br>'boq': { 'filename': 'structural_boq.json', 'total_estimate_inr': 3820000 },<br>'is_code_flags': [<br>{ 'code': 'IS13920', 'applied': true, 'reason': 'Seismic Zone III — ductile detailing mandatory' },<br>{ 'code': 'IS1904', 'applied': true, 'reason': 'Medium soil SBC 150 kPa — standard isolated footings' }<br>],<br>'warnings': [<br>{ 'code': 'SOIL_TEST_ADVISORY', 'message': 'Soil type assumed medium. Soil test recommended before foundation work.' }<br>],<br>'errors': []<br>} |
| --- |



# 8.4 Column Grid Algorithm (Step 4)
The column grid is the structural skeleton of the building. It defines where every column is placed. All rooms, beams, slabs, and walls derive from this grid. Getting it right is the most consequential single computation in Track A.

## 8.4.1 Column placement rules

| Rule | Value | IS code basis | Notes |
| --- | --- | --- | --- |
| Maximum beam span (residential) | 6.0m | IS 456 — economical span for RCC beams | Longer spans require deeper beams which reduce headroom |
| Minimum column spacing | 3.0m | IS 456 — minimum practical for room planning | Columns closer than 3m create unusable narrow bays |
| Preferred column spacing | 4.0m–5.0m | Best practice — balances structural efficiency with room planning | 4.5m is the sweet spot for most Indian residential |
| Column size (G+1, medium soil) | 230×300mm minimum | IS 456 Cl. 25.1 — minimum column dimension 150mm | 230mm matches standard brick module |
| Column size (G+2+, Zone III) | 300×450mm | IS 13920 — ductile frame requirements for seismic zones | Larger columns for seismic ductility |
| Edge column setback from plot boundary | = municipality setback rule (typically 1.5–3.0m) | GDCR — setback rules | First column row placed at setback line, not plot boundary |
| Corner column | Always at corner of building footprint | Structural necessity | Corner columns carry loads from two directions |
| Staircase column | Column at each corner of staircase void | IS 456 — opening in slab requires perimeter beam and column | Staircase width 1.0–1.2m internal clear |


## 8.4.2 Column grid generation algorithm

| COLUMN GRID ALGORITHM — pseudocode<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function generate_column_grid(upp, country_standards) -> ColumnGrid:<br># Step 1: Define buildable zone (plot minus setbacks)<br>buildable_w = upp.plot.width_m - country_standards.side_setback_m * 2<br>buildable_l = upp.plot.length_m - country_standards.front_setback_m - country_standards.rear_setback_m<br># Step 2: Calculate number of bays in each direction<br># Target span: 4.0–5.0m. Try 4.5m first, adjust to fit buildable zone.<br>target_span = 4.5<br>n_bays_x = round(buildable_w / target_span)<br>n_bays_y = round(buildable_l / target_span)<br>span_x = buildable_w / n_bays_x  # actual span after rounding<br>span_y = buildable_l / n_bays_y<br># Step 3: Validate spans against IS 456 limits<br>if span_x > 6.0 or span_y > 6.0:<br>add_intermediate_column()  # halve the oversized span<br>if span_x < 3.0 or span_y < 3.0:<br>remove_intermediate_column()  # merge undersized bays<br># Step 4: Place corner and perimeter columns<br>grid = ColumnGrid()<br>for i in range(n_bays_x + 1):<br>for j in range(n_bays_y + 1):<br>x = country_standards.side_setback_m + i * span_x<br>y = country_standards.rear_setback_m + j * span_y<br>grid.add_column(x, y, size=get_column_size(upp, country_standards))<br># Step 5: Apply Vastu adjustments (if vastu_compliance_level != none)<br>if upp.preferences.vastu_compliance_level != 'none':<br>grid = apply_vastu_column_adjustments(grid, upp)<br># Step 6: Add staircase columns (after staircase position is determined)<br>stair_pos = estimate_staircase_position(grid, upp)<br>grid.add_staircase_columns(stair_pos)<br>return grid |
| --- |


## 8.4.3 Vastu adjustments to column grid
- North-east zone: no column in the exact NE corner — the NE zone is reserved for the pooja room or open space. Nearest column shifted 300–500mm away from true NE corner.
- South-west zone: master bedroom preferred here. Column grid adjusted to give a clear rectangular bay in the SW zone, sized for master bedroom + attached bathroom.
- South-east zone: kitchen preferred. Column grid gives a clean bay accessible from the service entrance side.
- Central zone: if a chowk (courtyard) is requested, the central column is omitted and a perimeter beam spans the void.


# 8.5 Room Layout Algorithm (Step 5)
The room layout algorithm assigns each room from the UPP to a bay or set of bays in the column grid. It is a constraint-satisfaction problem — many rooms, many bays, many constraints. The algorithm uses a priority-ordered placement strategy rather than brute-force search.

## 8.5.1 Room placement priority order

| Priority | Room | Placement rule | Reason |
| --- | --- | --- | --- |
| 1 | Staircase | Placed first — central or near-centre, accessible from both floors | All upper-floor rooms depend on staircase position |
| 2 | Master bedroom | SW zone preferred (Vastu). Must be on external wall. Must have window. | Highest privacy room, Vastu SW, often largest room |
| 3 | Kitchen | SE zone preferred (Vastu). Must be on external wall for ventilation exhaust. | Vastu SE, ventilation requirement |
| 4 | Pooja room | NE zone (Vastu). Small room — fits in corner bay. | Vastu NE mandatory for strict/general compliance |
| 5 | Bathrooms | Adjacent to bedrooms. On internal walls where possible. Must have plumbing riser access. | Plumbing risers must align vertically across floors |
| 6 | Living room | North or east facing preferred. Largest single bay or combined bays. Road-facing side. | Social space benefits from natural light and road access |
| 7 | Dining room / combined | Adjacent to kitchen. Combined with living if open plan preference. | Functional adjacency |
| 8 | Other bedrooms | Near master bedroom wing. Privacy cluster or separated per Q57. | Privacy preference from UPP |
| 9 | Study / utility / store | Fill remaining bays. Flexible placement. | Less constrained rooms fill what's left |
| 10 | Parking (stilt) | Ground floor GF — entire ground level is parking + staircase + utility access. | Stilt parking replaces GF living space |


## 8.5.2 Room sizing rules

| Room | Minimum area | Preferred area | NBC / IS basis |
| --- | --- | --- | --- |
| Master bedroom | 11.0 sqm (118 sqft) | 14–18 sqm | NBC 2016 Part 4 — habitable room min 9.5 sqm (ArchAI uses 11 sqm as comfortable minimum) |
| Other bedrooms | 9.5 sqm (102 sqft) | 11–14 sqm | NBC 2016 Part 4 minimum |
| Living room | 11.0 sqm | 18–25 sqm | NBC minimum — ArchAI targets 1.5× minimum for comfort |
| Kitchen (closed) | 5.0 sqm (54 sqft) | 7–10 sqm | NBC 2016 — minimum kitchen 4.5 sqm. ArchAI adds 0.5 sqm buffer. |
| Bathroom (full) | 2.4 sqm (26 sqft) | 3.5–5.0 sqm | IS 1172 — sanitary fitting clearances |
| Bathroom (WC only) | 1.2 sqm | 1.5–2.0 sqm | Minimum WC + washbasin clearance |
| Staircase void | 3.0 sqm minimum | 3.5–4.5 sqm | NBC — min 1.0m clear width, 1.2m preferred |
| Pooja room | 2.5 sqm | 4.0–6.0 sqm | No IS minimum — ArchAI default: comfortable standing + mandir cabinet |
| Study room | 5.0 sqm | 8–11 sqm | No IS minimum — desk + chair + 1.0m circulation |
| Utility room | 3.0 sqm | 4.5–6.0 sqm | No IS minimum — washing machine + drying space |
| Storeroom | 2.0 sqm | 3.0–4.5 sqm | No IS minimum — under-stair or dedicated |
| Corridor / circulation | 1.0m min width | 1.2m preferred | NBC Part 4 — corridor width |


## 8.5.3 Adjacency rules

| Room A | Must be adjacent to | Must not be adjacent to | Preferred separation |
| --- | --- | --- | --- |
| Kitchen | Dining room, utility room, service entrance | Master bedroom (noise + smells) | 1 wall minimum between kitchen and master bedroom |
| Master bedroom | Attached bathroom, private balcony (if requested) | Kitchen, staircase, road-facing wall | Away from main staircase landing |
| Pooja room | Open or quiet space (NE corner) | Toilet/bathroom above or adjacent (IS 3016 Vastu) | Clear visual line from entrance (auspicious) |
| Bathroom (common) | 2+ bedrooms within 1 room distance | Kitchen (plumbing riser conflict risk) | Central to bedroom cluster |
| Staircase | Living room or corridor (accessible from GF) | Directly inside a bedroom | Near building centre — minimises dead corridor |
| Utility room | Kitchen, service entrance, bathroom | Master bedroom, living room | Near back of house |
| Study room | Away from living room (acoustic separation) | Adjacent to kitchen or TV wall | Corner location preferred for quiet |



# 8.6 Foundation Design Algorithm (Step 6)

## 8.6.1 Foundation type selection

| Condition | Foundation type selected | IS code | Notes |
| --- | --- | --- | --- |
| SBC ≥ 150 kPa, G+0 to G+2, no seismic Zone IV/V | Isolated column footing | IS 1904, IS 456 | Standard residential. Most common case in Ahmedabad. |
| SBC 75–150 kPa, G+1 to G+2 | Wider isolated footing or combined footing | IS 1904 | Wider footing to spread load over softer soil. |
| SBC < 75 kPa OR black cotton soil | Raft foundation | IS 1904, IS 2720 | Entire building on one continuous slab. Equalises differential settlement. |
| G+3 or higher in Zone III/IV, any soil | Strip footing or raft with IS 13920 frame | IS 1904, IS 13920 | Higher loads + seismic = ductile frame with raft preferred. |
| Seismic Zone IV or V, any storey count | Under-reamed piles (if soft soil) or deep raft | IS 2911, IS 1904 | Zone IV/V requires extra caution on foundation design. |
| Plot below adjacent road (flood risk) | Raised raft or pad-and-beam with damp proof course | IS 1904, IS 3414 (DPC) | Flood-risk plots need waterproofed foundation and raised plinth. |


## 8.6.2 Isolated footing sizing calculation

| FOUNDATION SIZING — IS 1904 method<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function size_isolated_footing(column, sbc_kpa, floor_count, provision_extra_floor):<br># Column load calculation (simplified for residential)<br># Tributary area = area each column is responsible for<br>tributary_area = column.span_x * column.span_y  # sqm<br># Dead load: slab + beams + walls<br># IS 875 Part 1: RCC slab 25 kN/m3, brick wall 20 kN/m3<br>slab_load_kN_m2 = 0.150 * 25  # 150mm slab @ 25 kN/m3 = 3.75 kN/sqm<br>wall_load_kN_m2 = 2.5  # approximate distributed wall load<br>finishes_kN_m2 = 1.5  # floor finishes, ceiling<br>dead_load_kN_m2 = slab_load_kN_m2 + wall_load_kN_m2 + finishes_kN_m2<br># Live load: IS 875 Part 2 — residential = 2.0 kN/sqm<br>live_load_kN_m2 = 2.0<br># Total load per floor per tributary area<br>load_per_floor = (dead_load_kN_m2 + live_load_kN_m2) * tributary_area<br># Number of floors (include extra floor if provision requested)<br>effective_floors = floor_count + (1 if provision_extra_floor else 0)<br># Total column load<br>P_total_kN = load_per_floor * effective_floors<br># Add self-weight of column (approx 10% of total)<br>P_total_kN *= 1.10<br># Required footing area: A = P / SBC<br># Apply 1.1 factor for eccentricity<br>A_required_sqm = (P_total_kN / sbc_kpa) * 1.1<br># Square footing: side = sqrt(A_required)<br>footing_side_m = ceil(sqrt(A_required_sqm) * 20) / 20  # round up to 50mm<br># Minimum depth: IS 1904 — D_min = 500mm or D = P/(B×q) whichever greater<br>footing_depth_m = max(0.5, P_total_kN / (footing_side_m * sbc_kpa * footing_side_m))<br>footing_depth_m = ceil(footing_depth_m * 10) / 10  # round up to 100mm<br>return FootingSpec(<br>size=footing_side_m,<br>depth=footing_depth_m,<br>load_kN=P_total_kN,<br>sbc_kpa=sbc_kpa<br>) |
| --- |



# 8.7 Staircase Design Algorithm (Step 7)

## 8.7.1 Step count and riser/tread calculation

| STAIRCASE DESIGN — NBC + Vastu preference<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function design_staircase(upp, floor_height_m):<br># Floor height = ceiling height + slab thickness<br># Typical: 3.0m ceiling + 0.15m slab = 3.15m floor-to-floor<br>floor_to_floor = floor_height_m  # e.g. 3.15m<br># NBC 2016 Part 4 staircase rules:<br># Riser: 150mm min, 190mm max (residential)<br># Tread: 250mm min (residential)<br># Tread × Riser relationship: 2R + T = 600–640mm (NBC recommendation)<br># Calculate optimal step count<br>ideal_riser = 0.170  # 170mm is the most comfortable riser<br>raw_steps = floor_to_floor / ideal_riser<br># Apply Vastu preference (odd number)<br>if upp.preferences.auspicious_stair_count == 'odd_any':<br>step_count = nearest_odd(round(raw_steps))<br>elif upp.preferences.auspicious_stair_count is not None:<br>requested = upp.preferences.auspicious_stair_count  # e.g. 17<br>riser_check = floor_to_floor / requested<br>if 0.150 <= riser_check <= 0.190:<br>step_count = requested<br>else:<br># Cannot use requested count — riser out of safe range<br>step_count = nearest_odd(round(raw_steps))<br>log_warning(f'Requested step count {requested} gives riser {riser_check:.3f}m — out of NBC range. Using {step_count} steps instead.')<br>else:<br>step_count = round(raw_steps)  # no preference — round to nearest<br>actual_riser = floor_to_floor / step_count<br>actual_tread = 600 - 2 * actual_riser  # 2R + T = 600 relationship<br>actual_tread = max(actual_tread, 0.250)  # NBC minimum<br># Stair width: NBC 1.0m minimum, 1.2m preferred for residential<br>stair_width = 1.2 if upp.building.floor_count <= 2 else 1.5<br># Headroom: NBC minimum 2.1m clear headroom on stair<br>headroom_check = check_headroom(step_count, actual_riser, floor_to_floor)<br>assert headroom_check >= 2.1, 'Headroom violation — staircase layout issue'<br>return StaircaseSpec(<br>step_count=step_count,<br>riser_m=actual_riser,<br>tread_m=actual_tread,<br>width_m=stair_width,<br>going_m=step_count * actual_tread,  # total horizontal run<br>is_odd=step_count % 2 == 1<br>) |
| --- |



# 8.8 Slab & Beam Sizing (Step 8)

## 8.8.1 Slab thickness rules — IS 456

| Slab type | L/d ratio (IS 456) | Effective span | Result (typical 4.5m span) | Notes |
| --- | --- | --- | --- | --- |
| One-way slab (simply supported) | 20 | 4.5m | 225mm | For spans where L/B > 2 |
| One-way slab (continuous) | 26 | 4.5m | 173mm → use 175mm | Continuous slab is more efficient |
| Two-way slab (simply supported) | 20 (shorter span) | 4.5m both ways | 225mm | For L/B ≤ 2 |
| Two-way slab (continuous) | 32 | 4.5m both ways | 141mm → use 150mm | Most common for Indian residential |
| Minimum slab thickness | — | — | 120mm absolute minimum | IS 456 Cl. 24.1 |
| Roof slab (flat, usable terrace) | Same as floor + 10% extra | — | 165mm for 4.5m span | Extra for waterproofing dead load |


## 8.8.2 Beam sizing rules — IS 456

| Beam type | Depth rule | Width rule | Typical result (4.5m span) | IS 456 clause |
| --- | --- | --- | --- | --- |
| Main beam (T-beam in slab) | L/12 to L/15 | Width ≥ 200mm, ≥ b/3 where b=slab thickness | 300–375mm deep × 230mm wide | Cl. 23.2 |
| Secondary beam | L/15 to L/18 | Same as above | 250–300mm deep | Cl. 23.2 |
| Cantilever beam (balcony) | L/7 | Width ≥ 150mm | Span × 2 depth vs main beam | Cl. 23.2 — conservative for cantilever |
| Lintel over door/window | 60mm per 300mm span (rule of thumb) | Width = wall thickness | 200–225mm for 1.2m opening | Standard practice |
| IS 13920 ductile beam (Zone III+) | Depth ≥ 300mm, L/d ≤ 4 | Width ≥ 200mm, ≥ 0.3 × depth | 300×230mm minimum | IS 13920 Cl. 6.1 |



# 8.9 IS Code Enforcement Layer (Step 8 overlay)
Every IS code check is applied as a named rule in the enforcement layer. Violations are classified as HALT (stop generation), WARN (continue with flag), or NOTE (informational log). The enforcement layer runs after each structural step and before SVG generation.


| Rule code | IS code | Check | Violation action |
| --- | --- | --- | --- |
| IS456_SLAB_MIN | IS 456 Cl. 24.1 | Slab thickness ≥ 120mm | HALT — cannot generate slab drawing below minimum |
| IS456_BEAM_DEPTH | IS 456 Cl. 23.2 | Beam L/d ratio within limits | HALT — beam is under-designed |
| IS456_COVER | IS 456 Cl. 26.4 | Clear cover: 20mm for slabs, 25mm for beams (moderate exposure) | WARN — noted in RCC details |
| IS13920_ZONE | IS 13920 | Applied for Seismic Zone III, IV, V — ductile detailing mandatory | HALT if not applied in Zone III+ |
| IS13920_BEAM | IS 13920 Cl. 6.1 | Beam width ≥ 200mm, depth ≥ 300mm, L/d ≤ 4 in seismic zones | HALT if violated in Zone III+ |
| IS13920_COLUMN | IS 13920 Cl. 7.1 | Column min dimension 200mm, Ag ≥ 0.8% steel ratio | HALT if violated in Zone III+ |
| IS875_LL | IS 875 Part 2 | Live load: 2.0 kN/sqm residential, 4.0 kN/sqm commercial | HALT if wrong live load applied |
| IS1893_BASE | IS 1893 | Seismic coefficient applied correctly for Zone and soil type | HALT if seismic design omitted in Zone III+ |
| IS1904_FOUND | IS 1904 | Foundation depth and size adequate for SBC | HALT if footing size undersized |
| NBC_STAIR | NBC 2016 Part 4 | Riser 150–190mm, tread ≥ 250mm, width ≥ 1.0m, headroom ≥ 2.1m | HALT if any NBC stair rule violated |
| NBC_ROOM_MIN | NBC 2016 Part 4 | Habitable room area ≥ 9.5 sqm, kitchen ≥ 4.5 sqm | WARN — flag room as below NBC minimum |
| NBC_CORRIDOR | NBC 2016 Part 4 | Corridor width ≥ 1.0m | HALT if corridor under 1.0m |
| GDCR_SETBACK | GDCR / Local bylaws | Building footprint within permitted setbacks | HALT if setback violated |
| GDCR_FSI | GDCR / Local bylaws | Total BUA ≤ FSI × plot area | HALT if FSI exceeded |
| GDCR_HEIGHT | GDCR / Local bylaws | Total building height ≤ permitted by local bylaws | HALT if height exceeded |



# 8.10 SVG Drawing Generation (Step 10)
Each drawing is generated as a standalone SVG file. SVG is used because it is vector-format (scalable to any print resolution), can be rendered in-browser without conversion, and can be exported to PDF and DXF programmatically.

## 8.10.1 Drawing-level specification

| Drawing code | Drawing name | Scale | Sheet size | Contents |
| --- | --- | --- | --- | --- |
| SITE | Site Plan | 1:200 | A2 | Plot boundary, setbacks, road, building footprint, parking, north arrow, dimensions, FSI note |
| FP_GF | Ground Floor Plan | 1:100 | A1 | All rooms with labels, dimensions, door swings, window positions, column positions, structural grid |
| FP_FF | First Floor Plan | 1:100 | A1 | Same as GF but first floor — staircase landing, rooms, balconies, terrace access |
| ROOF | Roof Plan | 1:100 | A1 | Slab outline, terrace area, parapet, OHT position, staircase head, drainage slope arrows |
| FOUND | Foundation Plan | 1:100 | A1 | Column footing positions and sizes, footing depth table, soil type note, IS 1904 reference |
| COL | Column Layout | 1:100 | A1 | Column positions with column size labels, grid lines, column schedule table |
| BEAM | Beam Layout | 1:100 per floor | A1 | Beam positions with size labels (e.g. B1: 230×375), beam schedule table |
| SLAB | Slab Details | 1:50 sections | A1 | Slab cross-sections, thickness dimensions, reinforcement tier (light/standard/heavy), IS 456 reference |
| RCC | RCC Details | 1:20 details | A1 | Bar bending schedules, section details for typical beam/column/slab junctions, IS 13920 detailing if applicable |
| ELEV_F | Front Elevation | 1:100 | A1 | Building facade, window positions, door, floor lines, parapet, overall height dimension |
| ELEV_R | Rear Elevation | 1:100 | A1 | Rear facade, service entrance, AC outdoor unit positions |
| ELEV_L | Left Side Elevation | 1:100 | A2 | Side facade, balcony, compound wall |
| ELEV_S | Right Side Elevation | 1:100 | A2 | Side facade |
| SEC_AA | Section A-A | 1:100 | A1 | Vertical cut through building — shows all floor heights, slab thicknesses, staircase, plinth, foundation depth |
| ELEC | Electrical Layout | 1:100 | A1 | Room-wise electrical points — light, fan, AC, socket positions. DB location. Circuit legend. |
| PLMB | Plumbing Plan | 1:100 | A1 | Water supply risers, OHT, plumbing fixtures, drain connections |
| BOQ_STRUCT | Structural BOQ | NTS | A3 | Item-wise quantities table — earthwork, concrete, steel, brickwork, plaster, with rates and totals |
| RPT | AI Design Summary Report | NTS | A3 | Cover page + 3–4 page summary — plain-language project description, material notes, advisory digest |


## 8.10.2 SVG standard elements (all drawings)

| Element | Standard | Specification |
| --- | --- | --- |
| Title block | IS 962 | Bottom-right corner. Project name, drawing name, drawing code, scale, date, revision, ArchAI logo, sheet size. |
| North arrow | IS 962 | Top-right area on plan drawings. 20mm diameter circle with N pointer. |
| Scale bar | IS 962 | Below north arrow or in title block area. Graphical scale bar (not just text scale). |
| Line weights | IS 962 | Cut lines: 0.5mm. Outline: 0.35mm. Dimension lines: 0.18mm. Grid lines: 0.13mm. |
| Dimension style | IS 962 | Dimension lines with arrows (not ticks). Text above dimension line. Millimetres for small dims, metres for overall. |
| Grid references | IS 962 | Column grid labelled A, B, C... (X-axis) and 1, 2, 3... (Y-axis). Grid lines extend 5mm beyond building outline. |
| Hatching | IS 962 | Cut walls: diagonal hatching at 45°. Earth in sections: stipple. Concrete: diagonal cross-hatch. |
| Text | IS 962 | Room labels: 3.5mm. Dimension text: 2.5mm. Title block text: 4–7mm. Font: ISO standard (similar to Arial Narrow). |



# 8.11 Structural BOQ Generation (Step 11)
The structural BOQ is generated from the structural model output — actual calculated quantities, not estimates. Rates come from the CountryStandards.standards_boq_rates table which is seeded with current market rates per city.


| BOQ item | IS 1200 ref | Quantity calculation | Unit | Rate source |
| --- | --- | --- | --- | --- |
| Earthwork excavation — foundation | IS 1200 Part 1 | Footing size × depth × number of footings × 1.3 (bulkage factor) | Cum | boq_rates.earthwork_exc_cum |
| Plain cement concrete (PCC) — foundation bed | IS 1200 Part 2 | Footing area × 75mm thick PCC bed | Cum | boq_rates.pcc_m10_cum |
| RCC — column footings | IS 1200 Part 2 | Footing volume × number (isolated footing or raft area × thickness) | Cum | boq_rates.rcc_m20_cum |
| RCC — columns | IS 1200 Part 2 | Column c/s area × floor height × number of columns × all floors | Cum | boq_rates.rcc_m20_cum |
| RCC — beams | IS 1200 Part 2 | Beam c/s × length per floor × all floors (subtract column volume at junctions) | Cum | boq_rates.rcc_m20_cum |
| RCC — slabs | IS 1200 Part 2 | Slab area × thickness per floor (net area, subtract staircase void) | Cum | boq_rates.rcc_m20_cum |
| Reinforcement steel | IS 1200 Part 2 | Slab: 80–100 kg/cum. Beam: 120–150 kg/cum. Column: 150–200 kg/cum. | MT | boq_rates.steel_tmt_mt |
| Brickwork / AAC blockwork — external walls | IS 1200 Part 4 | Wall area (length × height) × wall thickness. Subtract openings. | Cum | boq_rates.aac_block_cum |
| Brickwork — internal walls | IS 1200 Part 4 | Same method, 115mm wall | Cum | boq_rates.brick_half_cum |
| Plaster — external (both faces) | IS 1200 Part 12 | Wall area × 2 (both faces) + soffits | Sqm | boq_rates.plaster_ext_sqm |
| Plaster — internal | IS 1200 Part 12 | Room-wise wall area + ceiling area | Sqm | boq_rates.plaster_int_sqm |
| Waterproofing — terrace / roof | IS 1200 Part 5 | Roof slab area + parapet inner face up to 300mm | Sqm | boq_rates.waterproofing_sqm |
| Formwork — slabs | IS 1200 Part 6 | Slab soffit area per floor | Sqm | boq_rates.formwork_slab_sqm |
| Formwork — beams & columns | IS 1200 Part 6 | Exposed surface area of beams + columns | Sqm | boq_rates.formwork_beam_sqm |
| Anti-termite treatment | IS 6313 | Ground floor area + external perimeter × 300mm depth | Sqm + RMt | boq_rates.antitermite_sqm |
| Damp proof course (DPC) | IS 3414 | Plinth beam perimeter × DPC width | RMt | boq_rates.dpc_rmt |



# 8.12 Approval Drawing Format (Step 10 variant)
Approval drawings are a separate output variant of the structural drawings, formatted specifically for submission to the municipality (AUDA, AMC, or local body). They differ from the design drawings in specific ways required by the approving authority.


| Difference | Design drawings | Approval drawings |
| --- | --- | --- |
| Scale | 1:100 for floor plans | 1:200 for floor plans (standard AUDA requirement for submission) |
| Title block | ArchAI branding + project name | Statutory title block per AUDA/AMC format — includes architect's stamp line, owner's signature block, site address in prescribed format |
| Contents | Full structural detail | Simplified — floor plan outlines, site plan, elevation outlines, FSI calculation table, setback dimension table. No RCC details. |
| FSI table | Shown in BOQ | Mandatory in approval drawing — BUA per floor, total BUA, FSI calculation, premium FSI if applicable |
| Setback table | Shown in SITE drawing | Mandatory dedicated setback table showing proposed vs permitted setbacks |
| Architect / engineer stamp | Not applicable | Stamp line present but blank in ArchAI output. User fills in with their licensed architect or structural engineer stamp before submission. |
| DXF format | PDF + SVG + DXF (Pro plan) | DXF required for AutoCAD submission in most municipalities |
| Available on | Premium plan and above (or AMC add-on) | Same |


**Note on professional stamp requirement:**
ArchAI approval drawings include a stamp block with the text 'Licensed Architect / Structural Engineer (to be stamped before submission)'. ArchAI is not a licensed architectural firm and cannot stamp drawings for municipal submission. The Expert Review add-on (Rs. 3,999) provides a licensed engineer's review and stamp, making the drawings submission-ready.

---

<!-- FILE 11: ArchAI_Ch10_Track_B_Report.docx -->

# ArchAI_Ch10_Track_B_Report.docx

**ArchAI**
**Chapter 10 — Track B: AI Design Summary Report**
*Pipeline · 8-section structure · Ollama prompt chain · Personalisation · PDF generation · EN/HI/GU*

# 10.1 Overview — What Track B Does
Track B generates the AI Design Summary Report — a plain-English document that explains the structural design in human language, interprets the technical choices made by the C++ engine, and delivers the Smart Advisory Layer priority 3-5 advisories in the context of the specific project.
It is the bridge between the technical output of Track A and the homeowner who has no engineering background. A typical user receives 18 SVG drawings from Track A that they may not fully understand. Track B gives them a 12-16 page document in their language that tells them: what was designed, why, what to watch out for, and what their next steps are.
Track B runs immediately after Track A completes successfully. It uses Ollama (Llama 3 8B, temperature 0.4 for readable prose) and takes 3-6 minutes to complete.


| Property | Value |
| --- | --- |
| Input | UPP (confirmed) + Track A engine_log.json + Track A structural model data + Smart Advisory queue for this project |
| Output | 1 PDF report (12-16 pages) + 1 raw markdown file (stored for re-rendering) |
| Language | User preferred language — English, Hindi, or Gujarati. Full report in chosen language. |
| Ollama model | Llama 3 8B — temperature 0.4 for natural readable prose. Higher than extraction (0.05) because narrative benefits from natural variation. |
| Execution time | 3-6 minutes after Track A completes |
| Sections | 8 named sections. Each generated by a separate Ollama call. |
| Personalisation | Every paragraph contains at least one reference to the user specific project data — name, city, dimensions, rooms, budget, family details. |
| Word count target | 2,500-4,000 words total. Equivalent to 12-16 pages A4 at comfortable reading size. |



# 10.2 Report Structure — 8 Sections

| Section | Title | Content | Words | Tone |
| --- | --- | --- | --- | --- |
| Cover | Project cover page | Project name, family name, city, date, ArchAI logo, drawing count, plan tier | — | Visual layout |
| S1 | Welcome and Project Overview | Warm introduction. Summary of what ArchAI generated for this specific family. | 150-200 | Warm, personal |
| S2 | Your Plot and Location | Plain-English description of plot size, orientation, setbacks, FSI, seismic zone, climate. | 200-300 | Educational, grounded |
| S3 | Your Home — The Design | Structural design walkthrough: floor layout, room placement reasoning, staircase, ceiling heights. | 400-600 | Explanatory, clear |
| S4 | Foundation and Structure | Foundation type and why, seismic zone implications, columns, beams, IS codes in plain English. | 300-400 | Technical but accessible |
| S5 | Your Budget Estimate | BOQ interpretation: total, major cost drivers, what is not included, comparison to market rates. | 250-350 | Practical, honest |
| S6 | Things Your Architect Would Tell You | Smart Advisory Layer priority 3-5 advisories woven into natural paragraphs by theme. | 400-600 | Advisory, neighbourly |
| S7 | Your Next Steps | Clear action list: soil test, contractor, approval drawings, what to confirm before construction. | 200-300 | Action-oriented, direct |
| S8 | About Your Drawings | Brief guide to reading the drawing package, what each drawing shows, how to use with contractor. | 150-200 | Practical, simple |



# 10.3 Ollama Prompt Chain — Section by Section
Each section is generated by a separate Ollama call. The system prompt is shared across all calls. Section-specific user prompts inject the relevant UPP data and Track A output. Previous sections are NOT passed as context — each section is independent to avoid token limits and context drift.

## 10.3.1 Shared system prompt — Track B narrative agent

| OLLAMA PROMPT — SYSTEM PROMPT — Track B narrative agent (all sections)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>You are ArchAI's report writer. You write the AI Design Summary Report for homeowners<br>who are building their first home. Your writing must be:<br>1. PLAIN AND SIMPLE: Write as if explaining to a knowledgeable neighbour, not a structural<br>engineer. No jargon without explanation. If you use a technical term, define it in the<br>same sentence in brackets.<br>2. PERSONAL: Every paragraph must reference the user's specific project. Use the user's<br>name, their city, their room count, their family details. Never write generic advice.<br>3. WARM BUT HONEST: Be encouraging and positive, but do not hide problems or gloss over<br>important warnings. If something needs attention, say so clearly.<br>4. LANGUAGE: Write in {language}. If Hindi or Gujarati: use natural spoken register,<br>not formal or bureaucratic. Technical terms in English with {language} explanation.<br>5. LENGTH: Target word count for this section: {target_words} words.<br>Do not pad. Every sentence must add value.<br>6. FORMAT: Plain paragraphs only. No bullet points. No markdown. No headers.<br>The section title is added by the system — do not repeat it in the text.<br>7. OUTPUT: Return only the prose text. No preamble, no sign-off, no commentary. |
| --- |


## 10.3.2 Section S1 — Welcome and Project Overview

| OLLAMA PROMPT — USER PROMPT — Section S1<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the opening section of the AI Design Summary Report for this project.<br>PROJECT DETAILS:<br>Family: {upp.user.name} - {upp.family.total_occupants} people in {upp.plot.city}<br>Project: {floor_count_label} {bhk_label} home<br>Plot: {upp.plot.length_m}m x {upp.plot.width_m}m, {upp.plot.road_facing_direction}-facing<br>Budget: Rs. {budget_display}<br>Drawings generated: {drawing_count} drawings on {plan_tier} plan<br>Date: {today}<br>Write a warm, personal welcome (150-200 words) that:<br>- Addresses {upp.user.name} by first name<br>- Summarises what ArchAI has designed for their specific family<br>- Mentions the city and the specific home type<br>- Sets a positive, confident tone for the rest of the report<br>- Feels like a letter from a knowledgeable friend, not a corporate document<br>- Does NOT list features — that comes in later sections |
| --- |



| SAMPLE OUTPUT — Section S1 — English sample output<br>Congratulations, Raju — your home design is ready.<br>We spent the last few minutes going through everything you shared with us — your family<br>of four in Satellite, Ahmedabad, your 12x18 metre north-facing plot, and your vision for<br>a comfortable 3BHK G+1 home. ArchAI has generated 5 drawings tailored specifically to<br>your project: the site plan, both floor plans, the structural bill of quantities, and this<br>report.<br>This report is your companion to those drawings. It explains what was designed and why,<br>translates the technical decisions into plain language, and gives you the things your<br>architect would tell you before construction starts. Read it once before sharing your<br>drawings with your contractor — it will make every conversation with them more productive.<br>Let us walk through your home. |
| --- |


## 10.3.3 Section S2 — Plot and Location

| OLLAMA PROMPT — USER PROMPT — Section S2<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the Plot and Location section for {name}'s project.<br>PLOT DETAILS:<br>Dimensions: {length_m}m x {width_m}m = {area_sqm} sqm<br>Orientation: {road_facing_direction}-facing<br>City: {city}, {state} \| Jurisdiction: {jurisdiction}<br>Seismic zone: Zone {seismic_zone}<br>Soil type: {soil_type} (SBC: {sbc_kpa} kPa)<br>Front setback: {front_setback_m}m \| Side: {side_setback_m}m \| Rear: {rear_setback_m}m<br>Buildable area: {buildable_sqm} sqm after setbacks<br>FSI applied: {fsi_base} \| Max permitted BUA: {max_bua_sqm} sqm<br>Climate: {climate_type}<br>Write 200-300 words explaining:<br>- What the plot dimensions mean in practical terms (use a relatable comparison)<br>- What the orientation means for light and temperature in daily life<br>- What setbacks are in plain English and how much buildable area remains<br>- What Seismic Zone {seismic_zone} means for this home — without being alarming<br>- One sentence on {city} climate and what it means for design choices<br>- Do NOT use raw numbers like FSI or SBC without explaining them first |
| --- |



| SAMPLE OUTPUT — Section S2 — English sample output<br>Your plot is 12 metres wide and 18 metres deep — roughly the size of four standard<br>parking spaces end to end. That gives you 216 square metres of land, a comfortable<br>size for a 3BHK G+1 home.<br>Your plot faces north — one of the most favourable orientations for both Vastu and<br>practical comfort. North-facing homes receive gentle, diffused light throughout the day<br>without the harsh afternoon sun that west-facing homes get.<br>Every plot in Ahmedabad must leave certain gaps from the boundary — called setbacks —<br>to ensure ventilation and emergency access. For your Satellite plot under AUDA rules,<br>we reserved 3 metres at the front, 1.5 metres on each side, and 1.5 metres at the rear.<br>After these setbacks, you have 189 square metres of buildable area.<br>Ahmedabad falls in Seismic Zone III — moderate earthquake risk. This means your<br>structural design follows IS 13920 ductile detailing rules, where columns and beams<br>are designed to flex rather than crack under seismic load. ArchAI has applied this<br>automatically. Ahmedabad's hot-dry climate has also influenced specific material and<br>orientation choices throughout the design. |
| --- |


## 10.3.4 Section S3 — Your Home Design

| OLLAMA PROMPT — USER PROMPT — Section S3<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the main home design section.<br>DESIGN DETAILS:<br>Floor count: {floor_count_label}<br>BHK: {bhk_label}<br>Ground floor rooms: {gf_rooms_list}<br>First floor rooms: {ff_rooms_list}<br>Room placement reasoning: {vastu_placement_notes}<br>Staircase: {step_count} steps, {riser_mm}mm riser, {tread_mm}mm tread<br>Staircase position: {staircase_position}<br>Ceiling height: {ceiling_height_m}m ({ceiling_height_ft} feet)<br>Parking: {parking_description}<br>Vastu compliance: {vastu_level}<br>Special rooms: {special_rooms_list}<br>Write 400-600 words explaining:<br>- How the home is organised across floors — what is downstairs, what is upstairs<br>- Why key rooms are placed where they are (Vastu, light, access, privacy)<br>- The staircase: where it is, how many steps, why that number<br>- Ceiling height and how it affects the feel of the home<br>- What the family's daily movement through the home looks like<br>- Write as if walking the reader room by room through their own home |
| --- |


## 10.3.5 Section S4 — Foundation and Structure

| OLLAMA PROMPT — USER PROMPT — Section S4<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the Foundation and Structure section.<br>STRUCTURAL DETAILS:<br>Foundation type: {foundation_type_label}<br>Footing size: {footing_size_m}m x {footing_size_m}m, depth {footing_depth_m}m<br>Reason for foundation choice: {foundation_selection_reason}<br>Column size: {column_size_label} ({column_dimensions_mm}mm)<br>Typical beam: {beam_typical_size}<br>Slab thickness: {slab_thickness_mm}mm<br>IS codes applied: {is_codes_list}<br>Seismic detailing applied: {seismic_detailing}<br>Soil test advisory: {soil_test_advisory}<br>Write 300-400 words explaining:<br>- What foundation type was designed and why (soil + floor count drove it)<br>- What a footing is in plain English (2 sentences max)<br>- Column and beam sizes — what they do and why these sizes<br>- Slab thickness and what it means for the home<br>- IS 456 and IS 13920 in plain English (one sentence each)<br>- Soil test advisory if applicable<br>- End with one reassuring sentence about structural safety |
| --- |


## 10.3.6 Section S5 — Budget Estimate

| OLLAMA PROMPT — USER PROMPT — Section S5<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the Budget Estimate section.<br>BOQ SUMMARY:<br>Total structural estimate: Rs. {total_estimate_display}<br>Foundation: Rs. {foundation_total_display}<br>RCC structure: Rs. {rcc_total_display}<br>Masonry: Rs. {masonry_total_display}<br>Plaster and finishes: Rs. {plaster_total_display}<br>User budget: Rs. {budget_display}<br>Budget status: {budget_comparison}<br>City rate range: Rs. {rate_min}-{rate_max}/sqft<br>This project rate: Rs. {project_rate}/sqft<br>Write 250-350 words explaining:<br>- Total structural estimate and whether it fits the stated budget<br>- The 3 biggest cost items and what drives each<br>- What is NOT included (finishes, MEP, interior design — separate add-ons)<br>- How the estimate compares to typical {city} market rates<br>- If over budget: 2-3 specific ways to reduce cost without compromising safety<br>- If within budget: how much flexibility remains for finishes<br>- Always end with: add 10-15% contingency for unforeseen costs<br>- Be honest — do not make numbers look better than they are |
| --- |


## 10.3.7 Section S6 — Things Your Architect Would Tell You

| OLLAMA PROMPT — USER PROMPT — Section S6 (advisory section)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the advisory section for {name}'s project.<br>Deliver Smart Advisory Layer advisories as natural conversational prose.<br>ADVISORIES FOR THIS PROJECT:<br>{advisory_list}<br>Each advisory: title, body, cost_saving_inr (if any), priority (3-5)<br>INSTRUCTIONS:<br>- Group related advisories into natural paragraphs — do NOT list them as bullets<br>- Each advisory becomes 2-4 sentences within a paragraph<br>- Reference specific project data in each advisory<br>- Include cost saving or cost impact where it exists<br>- Group order: Electrical provisions > Waterproofing > Future-proofing > Legal/compliance<br>- Write as if a knowledgeable friend is giving personal advice<br>- Target: 400-600 words across all advisories<br>- Tone: warm, direct, practical — here is what I would do if this were my home |
| --- |



| SAMPLE OUTPUT — Section S6 — Advisory paragraph sample<br>Before your walls are plastered, there are a few small things that cost almost nothing<br>now but would be expensive to add later.<br>Every bedroom should have an AC conduit sleeve laid from inside the room through the<br>external wall before plastering. For your three bedrooms, that is about Rs. 600-800<br>per room — Rs. 2,400 total. If you decide to add AC later without this provision,<br>cutting and patching the plastered wall costs Rs. 3,500-5,000 per room and leaves<br>visible repair marks. Similarly, pre-laying a 32-amp conduit from your electrical board<br>to the parking area costs Rs. 800 now. An EV charging point retrofitted after the floor<br>is poured costs Rs. 6,000-12,000 and involves cutting finished concrete.<br>On the terrace, a 25mm empty conduit from the roof to your meter room takes 20 minutes<br>to lay and costs Rs. 400. When you are ready for solar panels — and in Ahmedabad with<br>over 300 sunny days per year, solar typically pays back in 5-7 years — the conduit is<br>already in place. |
| --- |


## 10.3.8 Section S7 — Your Next Steps

| OLLAMA PROMPT — USER PROMPT — Section S7<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write the Next Steps section for {name}.<br>PROJECT STATUS:<br>Plan tier: {plan_tier}<br>Drawings generated: {drawing_list}<br>Drawings locked to higher plan: {locked_drawing_list}<br>Soil test done: {soil_test_done}<br>Approval drawings needed: {approval_required}<br>Write 200-300 words with a clear action sequence covering:<br>1. If soil test not done: get soil test before anything else<br>2. Share drawings with contractor — what to ask them<br>3. Approval drawings — how to get them stamped and submitted<br>4. If drawings are locked on lower plan: what upgrading unlocks<br>5. What to confirm before construction actually starts<br>Do NOT number the steps — write as flowing paragraphs.<br>Be direct — say do this then this, not you may wish to consider. |
| --- |


## 10.3.9 Section S8 — About Your Drawings

| OLLAMA PROMPT — USER PROMPT — Section S8<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Write a brief guide to the drawing package for {name}.<br>DRAWINGS IN PACKAGE:<br>{drawing_list_with_descriptions}<br>Write 150-200 words explaining:<br>- What the drawings are for (contractor, approval, checking work on site)<br>- One sentence description of each drawing in the package<br>- How to read a scale drawing (briefly — if 1:100 scale, 1cm on paper = 1m on site)<br>- What approval drawings are and where they are in this package<br>- End with: if anything in your drawings looks wrong, use the ArchAI dashboard to<br>request a revision before sharing with your contractor |
| --- |



# 10.4 Report Personalisation Engine
Every section prompt injects specific UPP values as placeholders before the prompt is sent to Ollama. The personalisation engine (Python layer between FastAPI and Ollama) resolves all placeholders. This ensures the report never contains generic statements.


| Placeholder | Source | Example resolved value |
| --- | --- | --- |
| {name} | UPP.user.name | Raju |
| {city} | UPP.plot.city | Ahmedabad |
| {floor_count_label} | building.floor_count mapped | Ground plus 1 upper floor (G+1) |
| {bhk_label} | rooms.bedroom_count + BHK | 3BHK |
| {gf_rooms_list} | RoomLayout.gf_rooms natural language | living room, dining area, kitchen, utility room, and stilt parking |
| {ff_rooms_list} | RoomLayout.ff_rooms natural language | master bedroom with attached bathroom, two bedrooms, common bathroom, and study room |
| {vastu_placement_notes} | Room placement reasons from engine | Master bedroom placed in south-west (Vastu recommended). Kitchen in south-east (Vastu fire zone). Pooja room in north-east. |
| {foundation_type_label} | FoundationSpec.type mapped | isolated column footings |
| {total_estimate_display} | BOQ.total formatted | Rs. 38.2 lakhs |
| {budget_comparison} | budget vs BOQ comparison | within budget by Rs. 6.8 lakhs |
| {advisory_list} | advisory_queue filtered priority 3-5 | JSON array of advisory objects |
| {drawing_list_with_descriptions} | output_manifest.drawings with descriptions | SITE (Site Plan): shows your plot boundary and building footprint... |
| {language} | UPP.user.preferred_language | English / Hindi / Gujarati |



# 10.5 Multilingual Report Output
When the user preferred language is Hindi or Gujarati, the entire report is generated in that language. The same Ollama prompts are used — the system prompt specifies the language and the model writes in it.


| Challenge | Handling strategy |
| --- | --- |
| Technical terms (IS codes, BOQ, RCC, FSI) | Always use English term first, followed by language explanation in brackets. Example: IS 13920 (bhookamp pratirodhak design ke niyam) in Hindi. |
| Numbers and units | Indian number format in all languages: Rs. 38.2 lakh. Metres and millimetres in Roman numerals. |
| Gujarati and Hindi script rendering in PDF | PDF uses Noto Sans (Unicode font family supporting Devanagari and Gujarati) embedded in the PDF. |
| Natural register | Hindi: aap ki family ke liye not formal phrasing. Gujarati: spoken register not bureaucratic. |
| Mixed script handling | Technical proper nouns (IS 456, BOQ, FSI, ArchAI) appear in English even in Hindi and Gujarati reports. |
| Validation | Ollama response checked for script consistency. If mixed script detected, that section is regenerated. |



# 10.6 PDF Generation Technical Stack

| Component | Tool | Notes |
| --- | --- | --- |
| Markdown to HTML | Python markdown2 | Converts Ollama markdown output to HTML |
| HTML to PDF | WeasyPrint 60+ | Best Unicode support for Hindi and Gujarati script rendering |
| Font embedding | Noto Sans (Google Fonts, OFL licensed) | Required for Devanagari and Gujarati script in PDF |
| Cover page | Custom Jinja2 HTML template | Not Ollama-generated — templated layout with UPP values injected |
| BOQ summary table | Python tabulate to HTML table embedded in WeasyPrint | Formatted from BOQ JSON |
| Drawing thumbnails on cover | SVG to PNG at 150 DPI via cairosvg, embedded in cover HTML | Small greyscale previews of all generated drawings |
| File size target | Under 5MB for full report | Compressed PDF. Thumbnails kept small. |
| Storage | S3 or local file server via FastAPI file pipeline (Ch. 19D) | Same pipeline as drawing files |


## 10.6.1 PDF page layout specification

| Element | Specification |
| --- | --- |
| Page size | A4 (210mm x 297mm) |
| Margins | Top 20mm, Bottom 20mm, Left 25mm, Right 25mm |
| Body font | Noto Sans — English, Hindi (Devanagari), and Gujarati in one font family |
| Body text size | 11pt body, 14pt section headings, 20pt report title, 10pt captions |
| Colour scheme | ArchAI blue (#1A5FA5) for headings. Black for body. Light grey (#F7F9FC) for callout boxes. |
| Cover page | Full-page with ArchAI logo, project name, family name, city, date, drawing count. Blue header band. |
| Section separators | Each section starts on a new page (except S7 and S8 which may share a page) |
| Page numbers | Bottom centre. Format: Page N of M |
| Page header | Every page except cover: ArchAI Design Report — [Project Name] in small grey text |
| Advisory callout boxes | Priority 3 advisories: yellow (#FFF8E1) background with left border accent. Priority 4-5: standard body text. |
| BOQ summary table | Section S5 includes a 3-column mini-table (Item \| Quantity \| Estimated Cost) formatted in PDF |
| Drawing thumbnail strip | Cover page includes small greyscale thumbnails of all generated drawings |



# 10.7 Build Phase Implementation

| Phase | Track B scope | What is live | What is placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | English only, simplified | S1, S2, S3, S4 generated by Ollama in English. PDF via WeasyPrint. Cover page with thumbnails. | S5 uses static BOQ template. S6 uses 3 hardcoded advisories. S7 and S8 use static templates. No Hindi or Gujarati. |
| F3 | Full 8 sections, 3 languages | All sections Ollama-generated. Hindi and Gujarati support. Full BOQ integration. Full advisory integration. PDF with all formatting. | Fine-tuning on report quality (F4). |
| F4 | Report quality improvement | Training pairs from user feedback (thumbs up/down per section) used to improve Ollama prompts. A/B testing tone and length. | — |
| F5 | Report v2 — live market data | BOQ section compares estimates to live market rates from supplier email system. Contractor matching advisory in S7. | — |


**College demo walkthrough for Track B (2-minute demo segment):**
- After Track A drawings are shown, click AI Report in the Reports section of the dashboard.
- Show the cover page with drawing thumbnails. Point out the personalised project name, city, and date.
- Open Section S3 (Home Design). Read 2-3 sentences aloud. Point out the specific room placements and family details.
- Open Section S6 (Advisory). Show the EV conduit advisory with the Rs. 800 vs Rs. 6,000-12,000 cost comparison.
- Show the PDF download button. Download and open the PDF to show print quality and layout.

---

<!-- FILE 12: ArchAI_Ch16_Frontend_Admin.docx -->

# ArchAI_Ch16_Frontend_Admin.docx

**ArchAI**
**Chapter 16 — Frontend Stack, Chat UI, Confirmation Form UI, Admin Panel**
*16A: Tech Stack  |  16B: Conversation UI  |  16C: Confirmation Form UI  |  17B: Admin Panel*

# Chapter 16A — Frontend Tech Stack Decision


| Component | Decision | Reason |
| --- | --- | --- |
| Framework | React 18 with Next.js 14 (App Router) | Server-side rendering for fast initial load and SEO on landing page. Client components for the interactive chat. Industry standard, large talent pool, excellent ecosystem. |
| Language | TypeScript | Type safety for the complex UPP schema. Catches errors at build time rather than runtime — critical given the 200+ field UPP structure. |
| Styling | Tailwind CSS | Utility-first, fast to build with, consistent design tokens, small bundle size with purging. |
| State management | Zustand (lightweight) + React Query (server state) | Zustand for UI state (chat scroll position, modal state). React Query for all API data — automatic caching, refetching, and loading states. |
| Forms | React Hook Form + Zod | React Hook Form for performant form handling. Zod for schema validation matching the backend Pydantic UPP schema. |
| SVG rendering | Native React SVG (no library needed) | Track A/C/D output is already SVG — render directly as React components with dangerouslySetInnerHTML (sanitised) or inline SVG parsing. |
| Real-time updates | Polling (F2) → WebSocket (F3) | F2: poll generation status every 3 seconds. F3: WebSocket for instant updates (drawing ready, conflict detected) without polling overhead. |
| Mobile strategy | Responsive web (F2-F4), PWA (F4), Native app (F5) | Mobile-first responsive design covers F2 college demo and most commercial users. PWA adds installability. Native app only once there is product-market fit signal to justify the investment. |
| Hosting (F2) | Local dev server (localhost:3000) | Simplest for college demo — no deployment needed. |
| Hosting (F3) | Vercel or Netlify | Zero-config Next.js deployment, automatic preview deployments, edge CDN for fast global access. |



# Chapter 16B — Conversation UI Detailed Specification
This extends the chat UI component spec from Chapter 6B with the full technical implementation details — component architecture, state management, and interaction patterns for the V1/V2 conversation interface.

## 16B.1 Component Architecture

| frontend/components/chat/ — component tree<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ChatContainer.tsx          # Top-level container. Manages scroll, message list, input bar.<br>ChatHeader.tsx           # Guest mode banner / project name / progress bar<br>MessageList.tsx          # Scrollable message history<br>MessageBubble.tsx      # Single message — AI or user, with timestamp<br>TypingIndicator.tsx    # Animated dots shown while AI is processing<br>ConflictCard.tsx       # Inline conflict resolution card (HIGH/MED severity)<br>AccountPromptCard.tsx  # Inline account creation prompt (Ch 6B Screen 5)<br>InputBar.tsx             # Bottom input area — switches based on question type<br>TextInput.tsx          # Free text input with send button<br>McqButtons.tsx         # MCQ option buttons<br>ScaleSlider.tsx        # 1-5 scale slider with confirm button<br>MultiSelectList.tsx    # Checkbox list with confirm button<br>YesNoButtons.tsx       # Simple Yes/No button pair<br>LanguageSwitcher.tsx     # Top-right language dropdown<br>hooks/<br>useConversation.ts       # Main hook: sends messages, manages conversation state<br>useGuestSession.ts       # localStorage guest session management<br>useExtractionResult.ts   # Handles MED confidence confirmations<br>stores/<br>chatStore.ts             # Zustand store: messages[], currentQuestion, isTyping, language |
| --- |


## 16B.2 Question Type to Input Component Mapping

| Question type (from UPP schema) | Input component rendered | Submit behaviour |
| --- | --- | --- |
| NUM | TextInput (numeric keyboard on mobile) | Send button or Enter key |
| MCQ | McqButtons — one button per option | Auto-sends on tap. No separate confirm needed. |
| YES/NO | YesNoButtons — 2 large buttons | Auto-sends on tap. |
| SCALE | ScaleSlider — 1-5 horizontal slider with labels | Requires explicit 'Confirm' tap after sliding (prevents accidental submission while dragging). |
| MULTI | MultiSelectList — checkboxes | Requires explicit 'Confirm selection' button — allows multiple taps before submit. |
| FREE | TextInput — multi-line for longer answers (Q47, Q48, Q69) | Send button or Enter (Shift+Enter for newline). |


## 16B.3 Conversation State Flow (Frontend)

| hooks/useConversation.ts — core conversation hook<br>──────────────────────────────────────────────────────────────────────────────────────────<br>export function useConversation(projectId: string) {<br>const [messages, setMessages] = useState<Message[]>([]);<br>const [isTyping, setIsTyping] = useState(false);<br>const [currentQuestion, setCurrentQuestion] = useState<Question \| null>(null);<br>const [pendingConflicts, setPendingConflicts] = useState<Conflict[]>([]);<br>const sendMessage = async (content: string) => {<br>// 1. Optimistically add user message to UI<br>const userMsg = { role: 'user', content, timestamp: Date.now() };<br>setMessages(prev => [...prev, userMsg]);<br>setIsTyping(true);<br>try {<br>// 2. Call backend<br>const response = await api.post(`/projects/${projectId}/messages`, {<br>content,<br>language: useChatStore.getState().language<br>});<br>// 3. Handle conflicts (HIGH severity blocks further input)<br>if (response.conflicts.length > 0) {<br>setPendingConflicts(response.conflicts);<br>const highConflict = response.conflicts.find(c => c.severity === 'HIGH');<br>if (highConflict) {<br>// Render conflict card instead of next question<br>setMessages(prev => [...prev, { role: 'conflict', conflict: highConflict }]);<br>setIsTyping(false);<br>return; // Block further input until resolved<br>}<br>}<br>// 4. Add AI response message<br>setMessages(prev => [...prev, {<br>role: 'assistant', content: response.message.content, timestamp: Date.now()<br>}]);<br>// 5. Update current question (determines next input component)<br>setCurrentQuestion(response.message.next_question);<br>// 6. Check for account prompt trigger (V1 complete)<br>if (response.state.trigger_account_prompt) {<br>setMessages(prev => [...prev, { role: 'account_prompt' }]);<br>}<br>// 7. Snapshot to localStorage every 5 messages (guest session resilience)<br>if (messages.length % 5 === 0) {<br>useGuestSession.getState().saveSnapshot(messages, projectId);<br>}<br>} catch (error) {<br>// Reconnection handling — see Ch 6B.6 error states<br>setMessages(prev => [...prev, { role: 'error', error }]);<br>} finally {<br>setIsTyping(false);<br>}<br>};<br>return { messages, isTyping, currentQuestion, sendMessage, pendingConflicts };<br>} |
| --- |



# Chapter 16C — Confirmation Form UI
The Confirmation Form is the scrollable review screen shown at the end of V2, before the user locks their project. It is the single most consequential screen in the product — every LOCKED field shown here becomes expensive to change afterward. The UI must make this absolutely clear without being intimidating.

## 16C.1 Form Layout

| [SCREEN] CONFIRMATION FORM   —   Full project review before locking<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI]  Review Your Project                                    [Save & exit]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>Almost there! Review everything below carefully. Fields marked LOCKED cannot<br>be changed for free after you confirm — see why this matters below.<br>┌─ SANITY CHECK ALERTS (if any) ──────────────────────────────────────────────┐<br>│  ⚠ Your budget (Rs. 20L) seems low for a 1,500 sqft G+1 home in Ahmedabad.  │<br>│     Typical range: Rs. 30-42L for this scope. [Review budget] [Acknowledge] │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>PLOT                                                          🔒 LOCKED SECTION<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Dimensions        12m × 18m (216 sqm)                          [Edit] 🔒    │<br>│  City              Ahmedabad, Gujarat                            [Edit] 🔒    │<br>│  Orientation       North-facing                                  [Edit] 🔒    │<br>│  Soil type         Medium (assumed — soil test recommended)      [Edit] 🔒    │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>BUILDING                                                       🔒 LOCKED SECTION<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Floor count       G+1                                           [Edit] 🔒    │<br>│  BHK               3BHK, 2 bathrooms                             [Edit] 🔒    │<br>│  Budget            Rs. 45 lakhs                                  [Edit] 🔒    │<br>│  Parking           Stilt, 1 car                                  [Edit] 🔒    │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>LIFESTYLE & PREFERENCES                                       ✓ EDITABLE ANYTIME<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  Style             Warm Contemporary                             [Edit]       │<br>│  Vastu compliance  General                                       [Edit]       │<br>│  Kitchen layout    Semi-open                                     [Edit]       │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>┌─ WHAT HAPPENS WHEN I CONFIRM? ───────────────────────────────────────────────┐<br>│  • LOCKED fields become fixed. 1 free change, then Rs. 499-1,999 per change. │<br>│  • EDITABLE fields can be changed anytime, free, before Track C/D runs.      │<br>│  • ArchAI starts generating your structural drawings (2-5 minutes).          │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>☐ I have reviewed all locked fields and understand the change policy<br>┌──────────────────────────────────────────────┐<br>│       Confirm and generate my drawings  →    │  ← disabled until checkbox<br>└──────────────────────────────────────────────┘ |
| --- |


## 16C.2 Locked Field Component Behaviour

| State | Visual | Edit button behaviour |
| --- | --- | --- |
| Locked, unconfirmed (pre-submit) | Lock icon, field editable normally — locking only applies after Confirm button is clicked | Edit opens the field for direct editing — no fee, no impact warning (project not confirmed yet) |
| Locked, post-confirm, 0 changes used | Lock icon, grey 'LOCKED' badge | Edit opens the Ch17.7 Change Request flow (free first change) |
| Locked, post-confirm, 1 change used | Lock icon, orange 'LOCKED — 1 change used' badge | Edit opens Change Request flow showing Rs. fee for second change |
| Locked, post-confirm, 2 changes used (final) | Lock icon, red 'PERMANENTLY LOCKED' badge | Edit button disabled/greyed. Tooltip: 'No further changes possible for this field.' |
| Editable field | No lock icon, green 'EDITABLE' badge (subtle, not loud) | Edit opens field directly — no warnings, no fees, ever |


## 16C.3 Sanity Check Alert Component
Sanity check alerts (from the Smart Advisory Layer's pre-confirmation checks) appear at the top of the form. They use the same severity-based visual treatment as conflict cards in the chat — HIGH severity alerts cannot be dismissed without an explicit acknowledgement action.


| Severity | Visual treatment | Dismissal |
| --- | --- | --- |
| HIGH | Red border, red background tint, warning icon | Requires clicking 'Acknowledge' — logged with timestamp. Confirm button stays disabled until all HIGH alerts acknowledged. |
| MED | Orange border, orange background tint | Can be dismissed with a single click 'Got it' — no separate logging required. |
| LOW | Blue informational style, no border accent | Shown but does not block form submission. Dismissible or simply scrolls past. |



# Chapter 17B — Admin Panel
The admin panel is an internal-only interface for the ArchAI team to manage advisory rules, review supplier catalogue uploads, oversee user projects, and monitor system health. It is gated behind an admin role JWT claim and is not discoverable from the main user-facing app.

## 17B.1 Admin Panel Sections

| Section | Purpose | Key actions |
| --- | --- | --- |
| Dashboard overview | System health at a glance | Active projects count, Track A/B/C/D success rates, Ollama mode status, recent errors |
| Project oversight | View and manage any user's project | Search by user/city/status. View full UPP. View generation logs. Manually retry failed Track A/B jobs. |
| Advisory rules manager | CRUD interface for the Smart Advisory Layer's 40+ trigger rules (Ch. 14) | Add/edit/disable advisory rules. Test a rule against sample UPP data. View trigger frequency analytics. |
| Conflict rules manager | CRUD interface for the 30 conflict detection rules (Ch. 5D) | Add/edit/disable conflict rules. View conflict frequency and resolution patterns. |
| Supplier catalogue manager | Upload and review supplier pricing catalogues (Ch. 37) | Upload CSV/PDF catalogue. Review parsed pricing before publishing. View Delta-E colour match results. |
| CountryStandards manager | Manage city-level standards data (Ch. 21) | Add new cities. Edit FSI, setback, seismic zone, BOQ rate data per city. |
| User management | View and manage user accounts | Search users. View account status. Manually verify accounts. Handle support escalations. |
| Content management | Manage notification templates and onboarding copy | Edit email/SMS templates (Ch. 18) without code deployment. Edit explainer video script. |
| Analytics | Product usage analytics | Conversion funnel (landing → V1 → V2 → confirm → paid). Most common UPP values by city. Drop-off points. |


## 17B.2 Advisory Rules Manager — Screen Spec

| [SCREEN] ADMIN — ADVISORY RULES MANAGER   —   Internal tool, admin role required<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI Admin]  Advisory Rules                           [+ New Rule]  [Logout]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[Domain: All ▾]  [Priority: All ▾]  [Status: Active ▾]  [Search rules...]<br>─────────────────────────────────────────────────────────────────────────────────────<br>Rule code         Domain      Priority  Trigger count (30d)   Status     Actions<br>─────────────────────────────────────────────────────────────────────────────────────<br>ADV_ELEC_001       Electrical    4         1,204                Active    [Edit][⏸]<br>ADV_ELEC_002       Electrical    5           892                Active    [Edit][⏸]<br>ADV_WATERPROOF_003 Waterproof    3           445                Active    [Edit][⏸]<br>ADV_LEGAL_001       Legal         1           312                Active    [Edit][⏸]<br>ADV_LOW_MAIN_001    Materials     5            87                Active    [Edit][⏸]<br>─────────────────────────────────────────────────────────────────────────────────────<br>[Editing: ADV_ELEC_001]<br>┌───────────────────────────────────────────────────────────────────────────────┐<br>│  Trigger condition (SQL):                                                     │<br>│  ┌─────────────────────────────────────────────────────────────────────────┐ │<br>│  │ upp->'mep'->>'ac_rooms' IS NULL                                          │ │<br>│  │ OR jsonb_array_length(upp->'mep'->'ac_rooms') = 0                        │ │<br>│  └─────────────────────────────────────────────────────────────────────────┘ │<br>│  [Test against sample project ▾]              [Run test] → 3/10 match       │<br>│                                                                               │<br>│  Message template (EN):                                                      │<br>│  ┌─────────────────────────────────────────────────────────────────────────┐ │<br>│  │ Pre-laying AC conduit costs Rs. 600-800 per room now vs Rs. 3,500-5,000 │ │<br>│  │ after plastering. Want me to add this to at least your master bedroom?  │ │<br>│  └─────────────────────────────────────────────────────────────────────────┘ │<br>│  [Edit Hindi version]  [Edit Gujarati version]                               │<br>│                                                                               │<br>│  Priority: [4 ▾]   Domain: [Electrical ▾]   Status: [● Active]              │<br>│                                                                               │<br>│  [Save changes]  [Disable rule]  [Delete rule]                              │<br>└───────────────────────────────────────────────────────────────────────────────┘ |
| --- |


## 17B.3 Project Oversight — Screen Spec

| [SCREEN] ADMIN — PROJECT OVERSIGHT   —   Internal tool, admin role required<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI Admin]  Projects                                              [Logout]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[Status: All ▾]  [City: All ▾]  [Plan: All ▾]  [Search by user/email/phone...]<br>─────────────────────────────────────────────────────────────────────────────────────<br>User       City        Status              Plan      Track A    Track B   Created<br>─────────────────────────────────────────────────────────────────────────────────────<br>Raju S.    Ahmedabad   Confirmed→Gen...    Basic     ⟳ Running  ○ Pending  2h ago<br>Priya M.   Surat       Complete             Premium   ✓ Done     ✓ Done    1d ago<br>Amit P.    Vadodara    V2 in progress       Free      —          —         3h ago<br>Kiran D.   Ahmedabad   Track A FAILED       Complete  ✗ Failed   —         5h ago<br>─────────────────────────────────────────────────────────────────────────────────────<br>[Viewing: Kiran D. — Track A FAILED]<br>┌───────────────────────────────────────────────────────────────────────────────┐<br>│  Error code: SETBACK_VIOLATION                                                │<br>│  Engine log: 'Building footprint extends 0.4m beyond rear setback boundary'   │<br>│  UPP snapshot: [View full UPP JSON]                                           │<br>│                                                                                │<br>│  [Retry generation]  [View conversation history]  [Contact user]              │<br>└───────────────────────────────────────────────────────────────────────────────┘ |
| --- |



## 17B.4 Admin Access Control

| Control | Implementation |
| --- | --- |
| Authentication | Separate admin login at /admin/login — not linked from main app. Requires existing user account with role=admin claim in JWT. |
| Role assignment | Admin role set manually in database by founding team. No self-service admin signup. |
| Audit logging | Every admin action (rule edit, project retry, user data view) logged to admin_audit_log table with admin_user_id, action, timestamp, before/after values. |
| Sensitive data masking | Safe room and security-related UPP fields (Ch. 5 Block H) shown masked by default in admin panel — requires explicit 'reveal' click, which is itself logged. |
| Session timeout | Admin sessions expire after 30 minutes of inactivity (shorter than regular user sessions) given the sensitivity of access. |
| IP allowlisting (F3+) | Production admin panel restricted to allowlisted IP ranges (office, team VPN) in addition to authentication. |



# Build Phase Implementation — Chapter 16 and Admin Panel

| Phase | Scope | What is live | What is mocked |
| --- | --- | --- | --- |
| F2 (college demo) | Core chat UI + basic confirmation form | Chat UI fully functional (all input types). Confirmation form with LOCKED/EDITABLE display (no real lock enforcement needed for demo — single pass through). | No admin panel in F2 — rules managed by direct DB edits during development. No WebSocket — polling only. No PWA. |
| F3 | Full UI + Admin panel v1 | Admin panel: project oversight, advisory rules manager, conflict rules manager live. WebSocket real-time updates. | Supplier catalogue manager UI (manual DB entry continues). Analytics dashboard (F4). |
| F4 | Admin panel v2 + PWA | Full admin panel including analytics and content management. PWA installable on mobile. | — |
| F5 | Native mobile app | iOS and Android native apps sharing API with web. | — |


---

<!-- FILE 13: ArchAI_Ch17_Dashboard.docx -->

# ArchAI_Ch17_Dashboard.docx

**ArchAI**
**Chapter 17 — User Dashboard**
*Project status · Drawing viewer · Download centre · Revision history · Change request flow*

# 17.1 Overview — What the Dashboard Does
The project dashboard is the home base for every user with a confirmed or in-progress ArchAI project. It is the place users return to after the conversation — to track progress, view and download drawings, manage revisions, and request changes.
The dashboard has three primary purposes:
- Status visibility — the user always knows exactly where their project is in the pipeline. No black box. No 'we'll email you when it's ready' without context.
- Output access — every generated drawing, document, BOQ, and report is accessible, downloadable, and viewable in-browser from one place.
- Control — the user can request changes, manage the confirmation form, purchase add-ons, and contact support — all from the dashboard.


| Dashboard section | Purpose | Available from |
| --- | --- | --- |
| Project Overview | Project summary card — plot, building, budget, status, progress | Account creation |
| Project Timeline | Visual pipeline showing V1 → V2 → Confirmation → Track A → Track B → Track C → Track D | Account creation |
| Conversation | Resume or review the V1/V2 conversation at any time | Account creation |
| Confirmation Form | View, submit, and manage the locked-field form | End of V2 |
| Drawings | View all generated drawings in-browser. Download as PDF, DXF, SVG, PNG. | After Track A completes |
| Reports | Download AI Design Summary Report (Track B), BOQ, material spec sheet | After Track B completes |
| Revision History | See every version of every drawing. Compare versions. | After first drawing generation |
| Change Requests | Request a field change (Strike 1/2). Track status. Pay for Strike 2. | After Confirmation Form submission |
| Add-ons & Upgrades | Purchase Track C/D add-ons, BOQ upgrades, expert review, extra revisions | After Basic plan purchase |
| Project Settings | Rename project, archive project, delete project, export UPP data | Account creation |
| Support | Contact support, raise a dispute, access FAQs | Always |



# 17.2 Main Dashboard Screen
The main dashboard is the first screen after login for a returning user with an active project. It shows all critical project information at a glance and provides one-click access to every section.


| [SCREEN] MAIN DASHBOARD   —   Authenticated user, active project, V2 in progress<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[ArchAI]  Raju's Project  ▾          [+ New project]    [EN▾]    [Raju ▾]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[Overview] [Conversation] [Drawings] [Reports] [Changes] [Add-ons] [Settings]<br>─────────────────────────────────────────────────────────────────────────────────────<br>PROJECT OVERVIEW CARD<br>┌───────────────────────────────────────────────────────────────────────────────┐<br>│  Raju's Home  ·  Satellite, Ahmedabad                    Started: 12 Jun 2026│<br>│  ─────────────────────────────────────────────────────────────────────────── │<br>│  3BHK G+1  ·  12×18m plot  ·  North-facing  ·  Rs. 45L budget              │<br>│  Medium soil (assumed)  ·  Seismic Zone III  ·  AUDA jurisdiction           │<br>└───────────────────────────────────────────────────────────────────────────────┘<br>PROJECT PIPELINE<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  ✓ V1 Complete  →  ◑ V2 (65%)  →  ○ Confirm  →  ○ Track A  →  ○ Track B   │<br>│                                    ○ Track C (add-on)  ○ Track D (add-on)   │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>CURRENT ACTION  ─────────────────────────────────────────────────────────────────<br>┌──────────────────────────────────────────────────────────────────────────────┐<br>│  ▶  Continue V2 conversation — Lifestyle & Preferences                      │<br>│     Blocks D, E, F, G, H remaining  ·  Estimated 25–35 minutes             │<br>│     [Continue conversation →]  ← large blue button                         │<br>└──────────────────────────────────────────────────────────────────────────────┘<br>QUICK STATS  ────────────────────────────────────────────────────────────────────<br>┌────────────────┐  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐<br>│  Questions     │  │  Fields        │  │  Drawings      │  │  Plan          │<br>│  answered      │  │  locked        │  │  ready         │  │                │<br>│  42 / 107      │  │  0 / 28        │  │  0 / 18        │  │  FREE          │<br>└────────────────┘  └────────────────┘  └────────────────┘  └────────────────┘<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |


## 17.2.1 Project Pipeline — Status States

| Pipeline state | Icon | Meaning | User action available |
| --- | --- | --- | --- |
| Not started | ○ grey | This track has not begun. Waiting for previous track to complete or for add-on purchase. | Purchase add-on (for Track C/D) or wait for dependency. |
| In progress | ◑ blue with % | This track is actively being worked on (user in conversation, or drawings generating). | Continue conversation / wait for generation. |
| Awaiting user | ⚠ orange | Track is paused — waiting for user action. Confirmation Form not submitted, or payment needed. | Click to see what action is required. |
| Generating | ⟳ spinning blue | ArchAI is generating drawings or report. Background process. | Wait. Progress updates every 30 seconds. |
| Complete | ✓ green | Track fully complete. All outputs available for download. | View and download outputs. |
| Revision pending | ↺ orange | A change was requested. Drawings are being regenerated. | Wait for regeneration. View previous version meanwhile. |
| Error | ✗ red | Something went wrong. Contact support or retry. | Retry button. Support link. |



# 17.3 Project Timeline — Detailed Pipeline View
Clicking on the pipeline bar expands a detailed timeline view showing every step, its status, estimated time, and what outputs it produces.


| [SCREEN] PROJECT TIMELINE — expanded   —   After Track A complete, Track B in progress<br>──────────────────────────────────────────────────────────────────────────────────────────<br>PROJECT PIPELINE — DETAILED VIEW<br>─────────────────────────────────────────────────────────────────────────────────<br>✓  V1 — Project Basics          Completed  12 Jun 2026  10:32 AM<br>42 questions answered  ·  6 core fields confirmed<br>✓  V2 — Preferences             Completed  13 Jun 2026  2:15 PM<br>65 additional questions answered  ·  29 preference fields set<br>✓  Confirmation Form            Submitted  13 Jun 2026  2:48 PM<br>28 fields LOCKED  ·  14 fields EDITABLE  ·  0 change requests so far<br>✓  Track A — Structural         Completed  13 Jun 2026  3:02 PM  [View drawings]<br>18 drawings generated  ·  Basic plan purchased<br>SITE · FP_GF · FP_FF · BOQ_STRUCT · RPT<br>[Upgrade to Complete — Rs. 3,000 →]<br>⟳  Track B — AI Report          Generating...  Est. 2 minutes remaining<br>AI Design Summary Report · Plain-language explanation · Advisory digest<br>○  Track C — Interior Design    Locked — requires Premium plan + Tier add-on<br>[Unlock Interior Design →]<br>○  Track D — MEP                Available as add-on from any paid plan<br>[Add MEP package →]<br>─────────────────────────────────────────────────────────────────────────────────<br>Total time from V1 start to Track A complete: 4 hours 30 minutes |
| --- |



# 17.4 Drawings Section
The Drawings section shows every drawing that has been generated for the project. Drawings are grouped by track. Each drawing can be viewed in-browser and downloaded in multiple formats.


| [SCREEN] DRAWINGS SECTION   —   Basic plan — 5 of 18 structural drawings unlocked<br>──────────────────────────────────────────────────────────────────────────────────────────<br>DRAWINGS  ─  Raju's Project<br>─────────────────────────────────────────────────────────────────────────────────<br>[Track A — Structural ▾]  [Track C — Interior (locked)]  [Track D — MEP (add-on)]<br>TRACK A — STRUCTURAL DRAWINGS<br>─────────────────────────────────────────────────────────────────────────────────<br>✓ UNLOCKED (Basic plan — 5 drawings)<br>┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐<br>│  [thumbnail]       │  │  [thumbnail]       │  │  [thumbnail]       │<br>│  SITE PLAN         │  │  FLOOR PLAN GF     │  │  FLOOR PLAN FF     │<br>│  v1  ·  13 Jun     │  │  v1  ·  13 Jun     │  │  v1  ·  13 Jun     │<br>│  [View] [Download] │  │  [View] [Download] │  │  [View] [Download] │<br>└────────────────────┘  └────────────────────┘  └────────────────────┘<br>┌────────────────────┐  ┌────────────────────┐<br>│  [thumbnail]       │  │  [thumbnail]       │<br>│  STRUCTURAL BOQ    │  │  AI REPORT (PDF)   │<br>│  v1  ·  13 Jun     │  │  v1  ·  13 Jun     │<br>│  [View] [Download] │  │  [View] [Download] │<br>└────────────────────┘  └────────────────────┘<br>─ LOCKED — Upgrade to unlock ──────────────────────────────────────────────────<br>🔒 Roof Plan  🔒 Foundation Plan  🔒 Column Layout  🔒 Beam Layout<br>🔒 Slab Details  🔒 RCC Details<br>[Upgrade to Complete — Rs. 3,000 → includes 6 more drawings]<br>🔒 Elevations (4 views)  🔒 Sections  🔒 Electrical  🔒 Plumbing<br>[Upgrade to Premium — Rs. 7,000 more → includes these + Interior unlock]<br>─────────────────────────────────────────────────────────────────────────────────<br>[Download all unlocked drawings as ZIP]  [Share drawings (view-only link)] |
| --- |


## 17.4.1 Drawing Card — Component Specification

| Element | Specification |
| --- | --- |
| Drawing thumbnail | SVG rendered to PNG at 300px × 400px. Shows key drawing content (floor plan visible, not blank). Placeholder shown while generating. |
| Drawing code + name | e.g. 'FP_GF — Ground Floor Plan'. Code in monospace, name in regular. Version number shown (v1, v2 etc). |
| Date generated | Date and time of generation. If revised: 'v2  ·  14 Jun (revised from v1)'. |
| View button | Opens the in-browser drawing viewer (Section 17.5). Full-screen SVG viewer with zoom and pan. |
| Download button | Opens a format selector: PDF (default), SVG (raw), PNG (high-res), DXF (Pro plan and above only). Downloads to device. |
| Locked drawing | Greyed out card. Lock icon. Drawing code visible but no thumbnail. 'Unlock with [plan name]' below. |
| Revision badge | If drawing has been revised, a blue 'Revised' badge shows on the thumbnail. History accessible from the drawing viewer. |


## 17.4.2 Download Format Availability

| Format | Description | Available on |
| --- | --- | --- |
| PDF | Print-ready PDF at A1 or A2 size. Title block included. Compressed for email. | All plans |
| PNG (high-res) | 300 DPI PNG. Good for sharing on WhatsApp or email. No title block. | All plans |
| SVG (raw) | Raw vector file. Can be opened in Inkscape or Illustrator. No title block. | Complete plan and above |
| DXF (AutoCAD) | AutoCAD-compatible DXF file. Layers preserved. Full dimension annotations. | Pro Architect plan and above |
| ZIP (all drawings) | All unlocked drawings bundled in a single download. Format is PDF by default. | All plans |



# 17.5 In-Browser Drawing Viewer
The drawing viewer opens in a full-screen overlay when the user clicks 'View' on any drawing card. It allows the user to examine the drawing in detail, switch between drawings, and compare versions — all without downloading anything.


| [SCREEN] DRAWING VIEWER   —   Floor Plan GF — full screen overlay<br>──────────────────────────────────────────────────────────────────────────────────────────<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>[← Back to drawings]  FP_GF — Ground Floor Plan  v1  ·  13 Jun 2026      [✕ Close]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br>LEFT PANEL           │  CENTRE — SVG VIEWER CANVAS                  │  RIGHT PANEL<br>──────────────────── │  ──────────────────────────────────────────── │  ───────────<br>DRAWINGS             │                                                │  LAYERS<br>✓ SITE PLAN          │                                                │  ☑ Walls<br>▶ FP_GF (current)   │         [SVG FLOOR PLAN RENDERED HERE]        │  ☑ Dims<br>FP_FF              │                                                │  ☑ Rooms<br>BOQ_STRUCT         │         Zoom: [−] 100% [+]   [Fit to screen]  │  ☑ Furniture<br>AI_REPORT          │         Pan: drag to move                     │  ☐ Grid<br>──────────────────── │  ──────────────────────────────────────────── │  ───────────<br>VERSIONS             │  [← Prev drawing]          [Next drawing →]  │  ACTIONS<br>▶ v1 (current)       │                                                │  [Download ▾]<br>(no prior versions) │                                                │  [Share link]<br>│                                                │  [Request<br>│                                                │   revision]<br>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ |
| --- |



| Viewer feature | Behaviour | Tech implementation |
| --- | --- | --- |
| SVG rendering | Drawing is rendered as SVG in the browser. No image conversion. Full vector quality at any zoom level. | React SVG component. SVG loaded from file server via signed URL. |
| Zoom | Scroll to zoom. Pinch to zoom on mobile. [−] and [+] buttons. 'Fit to screen' resets. Min 10%, Max 400%. | CSS transform scale on SVG container. Smooth animation. |
| Pan | Click and drag to pan at any zoom level. On mobile: two-finger drag. | Mouse/touch event handlers on SVG container. |
| Layer toggle | Layers correspond to SVG groups (walls, dimensions, room labels, furniture, grid). Toggle visibility per layer. | SVG group display:none toggle. Layer state persisted in localStorage. |
| Drawing navigation | Left/right arrows navigate between all drawings in the current track. Keyboard arrow keys also work. | Previous/next drawing index from drawings list. |
| Version comparison | If a drawing has been revised, a 'Compare versions' slider appears. Slide to reveal v1 behind v2 as an overlay. | SVG overlay with clip-path slider. Only appears if version count > 1. |
| Share link | Generates a time-limited (7 days) view-only link. Recipient can view the drawing in browser without an ArchAI account. | Signed URL with 7-day expiry. View-only — no download, no account required for viewer. |
| Download from viewer | Same format options as the drawing card. Downloads current drawing in chosen format. | Same as drawing card download. |
| Request revision | Opens the change request flow (Section 17.7) for the drawing being viewed. | Links to change request section pre-filled with drawing code. |
| Mobile viewer | Full-screen. No left/right panels (collapsed to icon bar at bottom). Swipe left/right to switch drawings. | Responsive layout. Bottom navigation bar replaces side panels on narrow screens. |



# 17.6 Reports Section
The Reports section shows all non-drawing documents — the AI Design Summary Report, BOQ files, material specification sheets, and any engineer review certificates.


| [SCREEN] REPORTS SECTION   —   After Track B complete<br>──────────────────────────────────────────────────────────────────────────────────────────<br>REPORTS  ─  Raju's Project<br>─────────────────────────────────────────────────────────────────────────────────<br>┌─────────────────────────────────────────────────────────────────────────────┐<br>│  📄 AI Design Summary Report                              v1  ·  13 Jun    │<br>│     Plain-language description of your home design, material recommendations│<br>│     and things your architect would tell you.                               │<br>│     14 pages  ·  PDF                                                       │<br>│     [View]  [Download PDF]                                                  │<br>└─────────────────────────────────────────────────────────────────────────────┘<br>┌─────────────────────────────────────────────────────────────────────────────┐<br>│  📊 Structural Bill of Quantities (Estimate)              v1  ·  13 Jun    │<br>│     Room-wise material quantities and market-rate estimate.                 │<br>│     Basic plan — detailed line-item BOQ available in Complete plan.         │<br>│     [View]  [Download PDF]  [Download Excel]                               │<br>│     [Upgrade to Detailed BOQ — Rs. 1,499 →]                               │<br>└─────────────────────────────────────────────────────────────────────────────┘<br>🔒  Material Specification Sheet    Available with Interior Tier 2 (Track C)<br>🔒  MEP BOQ                          Available with MEP Complete add-on (Track D)<br>🔒  Engineer Review Certificate     Available as add-on — Rs. 2,999<br>🔒  Vastu Compliance Report          Available as add-on — Rs. 499<br>─────────────────────────────────────────────────────────────────────────────────<br>[Download all available reports as ZIP] |
| --- |



# 17.7 Change Request Flow
When a user wants to change a locked field after submitting the Confirmation Form, they go through the Change Request flow. This enforces the 3-strike policy from Chapter 6A without the user needing to understand the technical details.

## 17.7.1 Initiating a Change Request

| [SCREEN] CHANGE REQUEST — Step 1: Select field   —   After Confirmation Form submitted<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CHANGE REQUESTS  ─  Raju's Project<br>─────────────────────────────────────────────────────────────────────────────────<br>To change a locked field, select it below and follow the steps.<br>LOCKED FIELDS — click a field to request a change<br>─────────────────────────────────────────────────────────────────────────────────<br>PLOT<br>[Plot length: 12m]  [Plot width: 18m]  [Plot shape: Rectangular]<br>[City: Ahmedabad]  [Orientation: North]  [Soil type: Medium (assumed)]<br>BUILDING<br>[Building type: Residential]  [Floor count: G+1]  [BHK: 3]  [Budget: Rs. 45L]<br>[Parking: 1 car, stilt]  [Provision for extra floor: Yes]<br>ROOMS<br>[Bedrooms: 3]  [Bathrooms: 2]  [Kitchen: 1]  [Pooja room: Yes]  [Study: No]<br>─────────────────────────────────────────────────────────────────────────────────<br>CHANGE HISTORY<br>No changes made yet  ·  1 free change remaining per field |
| --- |


## 17.7.2 Change Request — Impact Screen

| [SCREEN] CHANGE REQUEST — Step 2: See impact   —   User clicked 'Plot length: 12m'<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CHANGE REQUEST — Plot length<br>─────────────────────────────────────────────────────────────────────────────────<br>You are requesting a change to:  PLOT LENGTH<br>Current value:  12 metres<br>New value:      ___________  metres<br>⚠  IMPACT OF THIS CHANGE:<br>─────────────────────────────────────────────────────────────────────────────────<br>The following drawings will be invalidated and must be regenerated:<br>✗ SITE PLAN (SITE)          ✗ FLOOR PLAN GF (FP_GF)     ✗ FLOOR PLAN FF (FP_FF)<br>✗ STRUCTURAL BOQ            ✗ AI REPORT<br>These drawings will NOT be affected:  (none — all 5 current drawings will regenerate)<br>Strike count for this field:  0 used  ·  1 FREE change remaining  ·  then Rs. 1,999<br>This is your FREE change — no charge.<br>┌──────────────────────────────────────────────┐<br>│  Confirm change and regenerate drawings  →   │  ← PRIMARY CTA<br>└──────────────────────────────────────────────┘<br>[Cancel — keep current value]<br>─────────────────────────────────────────────────────────────────────────────────<br>ℹ  After this FREE change, a second change to this field will cost Rs. 1,999.<br>A third change to this field is not permitted at any price. |
| --- |


## 17.7.3 Change Request — Strike 2 (Paid)

| [SCREEN] CHANGE REQUEST — Strike 2: Payment required   —   User's second change to same field<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CHANGE REQUEST — Plot length  (Second change)<br>─────────────────────────────────────────────────────────────────────────────────<br>You have already used your free change for this field.<br>A second change requires a one-time payment.<br>Field:       Plot length<br>From:        15m  (changed from 12m on 14 Jun 2026)<br>To:          ___________  metres<br>Change fee:  Rs. 1,999  (HIGH impact — structural core field)<br>⚠  DRAWINGS THAT WILL REGENERATE:<br>✗ SITE PLAN  ✗ FP_GF  ✗ FP_FF  ✗ STRUCTURAL BOQ  ✗ AI REPORT<br>─────────────────────────────────────────────────────────────────────────────────<br>⚠  FINAL WARNING:  After this paid change, NO FURTHER CHANGES are permitted<br>to Plot length at any price, for any reason.<br>─────────────────────────────────────────────────────────────────────────────────<br>┌──────────────────────────────────────────────┐<br>│  Pay Rs. 1,999 and regenerate drawings  →    │<br>└──────────────────────────────────────────────┘<br>[Cancel — keep current value of 15m]<br>Payment via:  [Razorpay — UPI · Cards · Net Banking · Wallets] |
| --- |


## 17.7.4 Change History Table

| [SCREEN] CHANGE HISTORY   —   User has made 2 changes across different fields<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CHANGE HISTORY — all fields<br>─────────────────────────────────────────────────────────────────────────────────<br>Field               Change#  Date         From       To         Fee       Status<br>─────────────────────────────────────────────────────────────────────────────────<br>Plot length          1 (free) 14 Jun 12:30  12m       15m        Rs. 0    Complete<br>Bathroom count       1 (free) 14 Jun 3:15   2         3          Rs. 0    Complete<br>Plot length          2 (paid) 15 Jun 9:00   15m       13.5m      Rs. 1,999 Complete<br>─────────────────────────────────────────────────────────────────────────────────<br>Plot length          LOCKED   —             —         —          —         FINAL<br>(no further changes permitted) |
| --- |



# 17.8 Add-ons & Upgrades Section
The Add-ons section surfaces the right upsells at the right time — after a user has seen the value of their existing drawings and is naturally ready to go deeper. It is not a pushy sales page. It shows exactly what each add-on produces.


| [SCREEN] ADD-ONS & UPGRADES   —   Basic plan user, after Track A complete<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ADD-ONS & UPGRADES  ─  Raju's Project<br>─────────────────────────────────────────────────────────────────────────────────<br>Your current plan:  BASIC  (Rs. 2,999 one-time)  ·  5 drawings unlocked<br>─────────────────────────────────────────────────────────────────────────────────<br>STRUCTURAL UPGRADES<br>┌─────────────────────────────────────────────────────────────────────────────┐<br>│  Complete Plan  ·  Rs. 3,000 more  (total Rs. 5,999)                       │<br>│  Adds: Roof · Foundation · Column · Beam · Slab · RCC drawings (6 more)   │<br>│  [Upgrade to Complete →]                                                   │<br>└─────────────────────────────────────────────────────────────────────────────┘<br>┌─────────────────────────────────────────────────────────────────────────────┐<br>│  Premium Plan  ·  Rs. 7,000 more  (total Rs. 9,999)                       │<br>│  Adds: Elevations · Sections · Electrical · Plumbing + unlocks Interior   │<br>│  [Upgrade to Premium →]                                                   │<br>└─────────────────────────────────────────────────────────────────────────────┘<br>INTERIOR DESIGN  (requires Premium plan)<br>🔒  Interior Tier 1 — Rs. 1,499  ·  Furniture placement + basic BOQ<br>🔒  Interior Tier 2 — Rs. 4,999  ·  Full professional design package<br>🔒  Interior Tier 3 — Rs. 7,999  ·  AI mood-to-design concept board<br>MEP — SERVICES & TECHNOLOGY  (available from any paid plan)<br>┌─────────────────────────────────────────────────────────────────────────────┐<br>│  MEP Basic  ·  Rs. 2,499  ·  Electrical + Water supply + Drainage          │<br>│  [Add MEP Basic →]                                                         │<br>└─────────────────────────────────────────────────────────────────────────────┘<br>INDIVIDUAL ADD-ONS<br>[Vastu Report Rs. 499]  [Colour Palette Rs. 499]  [Expert Review Rs. 2,999]<br>[Detailed BOQ Rs. 1,499]  [BOQ + Vendor Map Rs. 4,999]  [Extra Revisions Rs. 499] |
| --- |


**Add-on upsell timing rules:**
- Track A drawings visible → upgrade to Complete / Premium shown immediately. User can see the drawing thumbnails that are locked.
- Track A complete → MEP Basic add-on shown with specific advisory: 'Your home design is ready. Add MEP drawings so your contractor knows exactly where every wire and pipe goes.'
- Track B report visible → Interior Design add-on shown. 'Your drawings are ready. Want to see your rooms designed in detail? Add interior design.'
- Vastu report and colour palette add-ons are shown only if the user expressed interest in Vastu (Q63) or colour preferences during V2.
- Extra revisions add-on is shown only after the user has made their first revision request.


# 17.9 Project Settings

| Setting | Description | Restrictions |
| --- | --- | --- |
| Rename project | Change the project display name (default is '[Name]'s Home'). Name appears in dashboard and PDF cover. | Max 60 characters. |
| Project language | Change the language for all future conversation and dashboard text. Does not re-generate existing documents. | English, Hindi, Gujarati. |
| Archive project | Move project to archived state. Frees the free-tier project slot for a new project. Archived projects can be unarchived within 90 days. | Cannot archive a project with pending payments or active generation. |
| Delete project | Permanently delete all project data including UPP, drawings, and reports. Cannot be undone. | Requires typing 'DELETE' to confirm. Cannot delete if drawings have been downloaded. 30-day soft-delete before hard-delete. |
| Export UPP data | Download all collected project data (UPP fields) as a JSON file. Right to data portability. | No restrictions. |
| Download full project | Download all drawings and reports as a single ZIP file. | Only unlocked drawings and reports included. |



# 17.10 In-Dashboard Notifications
Notifications appear as a bell icon in the top navigation. They alert the user to events that need their attention without requiring them to monitor the dashboard constantly.


| Notification trigger | Message shown | Priority |
| --- | --- | --- |
| Track A drawings generated | 'Your structural drawings are ready! 5 drawings available to view and download.' | HIGH — shown as badge + email |
| Track B report generated | 'Your AI Design Summary Report is ready. 14 pages of plain-English design guidance.' | HIGH — shown as badge + email |
| Strike 1 change complete (drawings regenerated) | 'Your drawing revision is complete. [3] drawings have been updated.' | HIGH — badge + email |
| Strike 2 payment confirmed | 'Payment received — your revision is being processed. Drawings update in ~5 minutes.' | HIGH — badge + email |
| Smart Advisory — Priority 1 | '⚠ Important: [advisory title] — please review before your drawings are finalised.' | CRITICAL — shown inline in conversation AND as notification |
| Free tier project limit reached | 'You have 1 active project on the free plan. Archive or complete it to start a new one, or upgrade.' | MEDIUM — banner in dashboard |
| Guest session expiring soon (20 hours passed) | 'Your project session expires in 4 hours. Create a free account to save it permanently.' | HIGH — shown in chat and browser notification if permission granted |
| Add-on drawing generated | 'Your [Interior Tier 2 / MEP Basic] drawings are ready!' | HIGH — badge + email |
| Engineer review complete | 'Your expert review is complete. Download your certified drawings.' | HIGH — badge + email |



# 17.11 Build Phase Implementation Notes

| Phase | Dashboard scope | What is live | What is mocked |
| --- | --- | --- | --- |
| F2 (college demo) | Core dashboard only | Project overview card. Pipeline status. Drawing viewer (SVG). Download as PDF. Conversation resume link. | No revision history (only 1 version). No add-on purchase (static page). No notifications (manual refresh). No change request payment (Strike 1 only, no Razorpay). |
| F3 | Full dashboard as specced | All sections live. Razorpay for Strike 2. Email notifications via SendGrid. Version comparison in viewer. | — |
| F4 | Dashboard analytics | Conversion funnel tracking. Which add-on cards are clicked most. Which drawings are viewed most. | — |
| F5 | Mobile dashboard | Native iOS/Android dashboard app. Push notifications. | — |


**College demo walkthrough for dashboard (3-minute demo segment):**
- After V1/V2 completes and Track A generates, open the dashboard. Show the project overview card and pipeline.
- Click on 'Drawings'. Show the 5 unlocked drawing thumbnails. Click on FP_GF to open the drawing viewer.
- In the drawing viewer: zoom in, toggle a layer off, navigate to FP_FF with the arrow.
- Return to dashboard. Open 'Reports'. Show the AI Design Summary Report PDF viewer.
- Click 'Change Requests'. Click on 'Plot length'. Show the impact screen (which drawings will regenerate). Confirm the free change. Show the regeneration in progress.
- Show the Add-ons section. Point out the upgrade path from Basic to Complete to Premium. Do not complete a purchase — just show the flow.

---

<!-- FILE 14: ArchAI_Ch18_Notifications.docx -->

# ArchAI_Ch18_Notifications.docx

**ArchAI**
**Chapter 18 — Notification & Email System**
*Every trigger · Every channel · Every template · EN/HI/GU*

# 18.1 Overview — Notification System Architecture
ArchAI sends notifications and emails at every meaningful event in the project lifecycle. The system uses three channels — in-app notifications (dashboard bell), email (SendGrid), and SMS/WhatsApp (MSG91) — with different events routed to different channels based on urgency and user preference.


| Channel | Provider | When used | User can opt out? |
| --- | --- | --- | --- |
| In-app notification | Built-in (PostgreSQL + frontend polling) | All events — primary channel. Always shown regardless of opt-out preferences. | No — always shown in dashboard |
| Email | SendGrid | Account events, drawing ready, payment confirmations, revision complete, weekly digest | Yes — except account security emails |
| SMS | MSG91 (OTP only for F2) | OTP verification only in F2. Transactional SMS for drawing ready + payment in F3+ | Yes — except OTP |
| WhatsApp | MSG91 Business API (F4+) | Drawing ready notification, revision complete, payment receipt. India-first channel. | Yes |


Notification preference settings are accessible from the user's account settings. Email and SMS can be toggled per notification type. In-app notifications cannot be disabled.


# 18.2 Complete Notification Trigger Map
Every event that triggers a notification, what is sent on each channel, and the timing.


| # | Trigger event | In-app | Email | SMS | Timing |
| --- | --- | --- | --- | --- | --- |
| N01 | OTP sent (sign-up or login) | — | — | ✓ OTP code | Immediate |
| N02 | Account created successfully | ✓ Welcome message | ✓ Welcome email (see 18.4.1) | — | Immediate |
| N03 | Guest session expiring in 4 hours | ✓ Banner in chat | ✓ 'Your session expires soon' | — | At 20-hour mark |
| N04 | Guest session expired | — | ✓ 'Your session has expired — start again' | — | At 24-hour mark |
| N05 | V1 completed | ✓ 'V1 complete — continue to preferences' | — | — | Immediate |
| N06 | V2 completed | ✓ 'V2 complete — review and confirm your project' | — | — | Immediate |
| N07 | Confirmation Form submitted | ✓ 'Project confirmed! Generating drawings...' | ✓ Confirmation email with locked field list | — | Immediate |
| N08 | Track A generation started | ✓ 'Drawing generation in progress — usually 2–5 minutes' | — | — | Immediate |
| N09 | Track A complete — drawings ready | ✓ Badge + toast: 'Your drawings are ready!' | ✓ Drawings ready email (see 18.4.2) | ✓ 'ArchAI: Your home drawings are ready. View: archai.in/p/[id]' | Immediate |
| N10 | Track B report ready | ✓ 'Your AI Design Summary Report is ready' | ✓ Report ready email | — | Immediate |
| N11 | Track A generation failed | ✓ '⚠ Drawing generation failed — we are investigating' | ✓ Error email with support link | — | Immediate |
| N12 | Strike 1 change complete (revision ready) | ✓ Badge + toast: 'Revised drawings are ready' | ✓ Revision complete email | — | Immediate |
| N13 | Strike 2 payment initiated | ✓ 'Payment processing...' | — | — | Immediate |
| N14 | Strike 2 payment confirmed | ✓ 'Payment received — revision in progress' | ✓ Payment receipt email | ✓ 'ArchAI: Payment Rs. 1,999 received. Revision processing.' | Immediate |
| N15 | Strike 2 payment failed | ✓ '⚠ Payment failed — please try again' | ✓ Payment failed email | — | Immediate |
| N16 | Strike 2 revision complete | ✓ Badge: 'Revised drawings ready' | ✓ Revision complete email | — | Immediate |
| N17 | Add-on purchased | ✓ 'Add-on activated — generating...' | ✓ Purchase confirmation + what happens next | ✓ 'ArchAI: [Add-on] activated. Generating...' | Immediate |
| N18 | Add-on generation complete | ✓ Badge + toast | ✓ Add-on ready email | — | Immediate |
| N19 | Expert review complete | ✓ '⚠ Expert review complete — certified drawings available' | ✓ Expert review email with certificate download | ✓ SMS: 'Review complete — download at archai.in' | Immediate |
| N20 | Smart Advisory Priority 1 triggered | ✓ Inline in conversation (cannot be dismissed) | — | — | Immediate — blocks conversation flow |
| N21 | Weekly project digest (if project is idle > 7 days) | — | ✓ Weekly digest email (see 18.4.6) | — | Every 7 days of inactivity |
| N22 | Plan upgrade completed | ✓ 'Plan upgraded — new drawings unlocking' | ✓ Upgrade confirmation email | — | Immediate |
| N23 | Project archived | ✓ 'Project archived — you can start a new project now' | ✓ Archive confirmation | — | Immediate |
| N24 | Supplier catalogue received (admin only) | ✓ Admin panel only | ✓ Admin notification: 'New catalogue from [supplier]' | — | On catalogue receipt |



# 18.3 Email Templates — Complete Set
All emails are sent in the user's preferred language (English, Hindi, or Gujarati). The templates below show the English version. Subject lines are the same structure in all languages. Emails are sent from noreply@archai.in with reply-to support@archai.in.

## N02 — Welcome Email (account created)

| 📧  EMAIL TEMPLATE<br>Subject: Welcome to ArchAI — your home design journey starts here<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Welcome to ArchAI! Your account has been created and your project is saved.<br>Here's what you've told us so far:<br>• [Plot dimensions], [orientation], [city]<br>• [Building type], [floor count], [BHK]<br>• Budget: Rs. [budget]<br>What happens next:<br>1. Continue the conversation — tell us about your lifestyle and preferences<br>2. Review and confirm your project (locks the core details)<br>3. ArchAI generates your complete drawing set<br>[ Continue designing your home → ]    ← CTA button<br>Questions? Just reply to this email.<br>— The ArchAI Team<br>archai.in  \|  support@archai.in |
| --- |


## N07 — Confirmation Form Submitted

| 📧  EMAIL TEMPLATE<br>Subject: Your ArchAI project is confirmed — generating drawings now<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Your project has been confirmed. Here's what was locked in:<br>LOCKED FIELDS (cannot be changed without a change fee):<br>• Plot: [dimensions], [orientation], [city]<br>• Building: [floor count], [BHK], [budget]<br>• Rooms: [bedroom count] bedrooms, [bathroom count] bathrooms<br>• [all other locked fields listed]<br>ArchAI is now generating your structural drawings.<br>This typically takes 2–5 minutes.<br>We'll send you another email the moment they're ready.<br>CHANGE POLICY REMINDER:<br>• 1 free change per locked field<br>• 1 paid change (Rs. 499–1,999 depending on field)<br>• After 2 changes: permanently locked<br>[ View your project dashboard → ]<br>— The ArchAI Team |
| --- |


## N09 — Drawings Ready Email

| 📧  EMAIL TEMPLATE<br>Subject: Your ArchAI drawings are ready — [N] drawings available<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Great news — your structural drawings are ready!<br>DRAWINGS AVAILABLE ([plan name] plan):<br>✓ Site Plan<br>✓ Ground Floor Plan<br>✓ First Floor Plan<br>✓ Structural Bill of Quantities<br>✓ AI Design Summary Report<br>[ View and download your drawings → ]    ← CTA button<br>WHAT'S NEXT:<br>• Review your drawings carefully<br>• Download as PDF for your contractor<br>• Want more? Upgrade to get elevations, sections, and<br>electrical/plumbing drawings<br>[ Upgrade to Complete — Rs. 3,000 → 6 more drawings ]<br>[ Add MEP package — Rs. 2,499 → electrical + plumbing + drainage ]<br>— The ArchAI Team |
| --- |


## N14 — Payment Receipt

| 📧  EMAIL TEMPLATE<br>Subject: Payment confirmed — ArchAI receipt #[order_id]<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Your payment has been received.<br>RECEIPT DETAILS:<br>Order ID:        [razorpay_order_id]<br>Date:            [date]<br>Description:     [item description — e.g. 'Strike 2 change — Plot length']<br>Amount:          Rs. [amount]<br>Payment method:  [UPI / Card / Net Banking]<br>Status:          PAID<br>What happens next:<br>[If Strike 2]: Your revised drawings are being generated.<br>This usually takes 2–5 minutes.<br>[If add-on]:   Your [add-on name] is being generated.<br>This usually takes [estimated time].<br>We'll notify you when they're ready.<br>[ View project → ]<br>This is your official payment receipt. Keep it for your records.<br>For any payment issues: support@archai.in or reply to this email.<br>— The ArchAI Team |
| --- |


## N12 / N16 — Revision Complete

| 📧  EMAIL TEMPLATE<br>Subject: Your revised drawings are ready<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Your requested change has been processed and your drawings are updated.<br>CHANGE MADE:<br>Field:      [field name]<br>From:       [old value]<br>To:         [new value]<br>Change #:   [1 (free) / 2 (paid)]<br>DRAWINGS UPDATED:<br>[list of drawing codes that were regenerated]<br>[ View updated drawings → ]<br>[If Strike 2]: REMINDER — this was your final permitted change to [field name].<br>No further changes to this field are possible at any price.<br>— The ArchAI Team |
| --- |


## N19 — Expert Review Complete

| 📧  EMAIL TEMPLATE<br>Subject: Your ArchAI expert review is complete — certified drawings ready<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>A licensed structural engineer has reviewed your ArchAI drawings.<br>Your certified drawing package is ready for download.<br>REVIEW SUMMARY:<br>Reviewer:        [Engineer name], [credentials]<br>Date:            [date]<br>Status:          ✓ Reviewed and certified<br>Certificate ID:  [certificate_id]<br>CERTIFIED DOCUMENTS:<br>✓ All structural drawings with engineer's stamp<br>✓ Review certificate (PDF)<br>✓ Engineer's notes (if any comments were made)<br>[ Download certified drawings → ]<br>These certified drawings can be submitted to your municipality<br>for approval along with your AMC/AUDA approval package.<br>— The ArchAI Team |
| --- |


## N21 — Weekly Digest (idle project)

| 📧  EMAIL TEMPLATE<br>Subject: Your ArchAI project is waiting for you, [Name]<br>──────────────────────────────────────────────────────────────────────────────────────────<br>Hi [Name],<br>Your home design project has been paused for [N] days.<br>Here's where you left off:<br>Project:     [project summary]<br>Status:      [current status — e.g. V2 in progress, 65% complete]<br>Next step:   [e.g. 'Continue preferences — Blocks F, G, H remaining']<br>It only takes about [estimated remaining time] to complete the<br>remaining questions and get your drawings.<br>[ Continue where you left off → ]<br>─────────────────────────────────────────────────────────────────────<br>Don't want these reminders? Unsubscribe from weekly digests below.<br>— The ArchAI Team |
| --- |



# 18.4 SMS / WhatsApp Templates
SMS is 160 characters maximum. WhatsApp allows longer messages and can include a CTA button. All SMS messages are prefixed with 'ArchAI:' for identification.

## OTP (N01)

| 📱  SMS / WHATSAPP TEMPLATE  (160 chars max for SMS)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ArchAI: Your verification code is [OTP]. Valid for 10 minutes.<br>Do not share this code with anyone.<br>Character count: 85  ✓ |
| --- |


## Drawings Ready (N09)

| 📱  SMS / WHATSAPP TEMPLATE  (160 chars max for SMS)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ArchAI: Your home drawings are ready! View and download at<br>archai.in/p/[short_id]<br>Character count: 67  ✓ |
| --- |


## Payment Confirmed (N14)

| 📱  SMS / WHATSAPP TEMPLATE  (160 chars max for SMS)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ArchAI: Payment of Rs. [amount] received for [item].<br>Your revised drawings will be ready in ~5 minutes.<br>Ref: [order_id]<br>Character count: 105  ✓ |
| --- |


## Expert Review Complete (N19)

| 📱  SMS / WHATSAPP TEMPLATE  (160 chars max for SMS)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>ArchAI: Your expert review is complete. Certified drawings<br>ready at archai.in/p/[short_id]<br>Character count: 72  ✓ |
| --- |



# 18.5 In-App Notification Component Specification
In-app notifications appear in the dashboard as a bell icon with an unread badge count. Clicking the bell opens a notification panel showing all notifications with their status.


| Component | Specification |
| --- | --- |
| Bell icon | Top navigation bar. Shows unread count badge (red, max '99+'). Animates on new notification. |
| Notification panel | Dropdown panel, 360px wide, max 480px height with scroll. Shows last 50 notifications. |
| Notification row | Icon (type-specific emoji) + title (bold) + body (truncated to 2 lines) + timestamp. Unread = white background. Read = grey background. |
| Notification types and icons | ✓ green = complete, ⟳ blue = in progress, ⚠ orange = action needed, ✗ red = error, 📄 grey = informational |
| Timestamp | Relative: 'Just now', '5 min ago', '2 hours ago', 'Yesterday', then absolute date. |
| Click action | Clicking a notification marks it as read and navigates to the relevant section (e.g. drawings notification → drawings section). |
| Mark all read | 'Mark all as read' link at top of panel. |
| Toast notifications | For high-priority events (drawings ready, revision complete): a toast notification appears at the bottom-right of the screen for 5 seconds, with a link to the relevant section. |
| Persistence | Notifications stored in PostgreSQL. Survive page refresh and device switch. |



# 18.6 Multilingual Email Subject Lines

| Email | English subject | Hindi subject | Gujarati subject |
| --- | --- | --- | --- |
| N02 Welcome | Welcome to ArchAI — your home design journey starts here | ArchAI में आपका स्वागत है — आपकी घर डिज़ाइन यात्रा शुरू होती है | ArchAI માં આપનું સ્વાગત — ઘર ડિઝાઇન સફર શરૂ |
| N07 Confirmed | Your ArchAI project is confirmed — generating drawings now | आपका ArchAI प्रोजेक्ट कन्फर्म हो गया — अभी ड्रॉइंग बन रही हैं | તમારો ArchAI પ્રોજેક્ટ Confirm — ડ્રૉઇંગ બની રહ્યા છે |
| N09 Drawings ready | Your ArchAI drawings are ready — [N] drawings available | आपकी ArchAI ड्रॉइंग तैयार हैं — [N] ड्रॉइंग उपलब्ध | તમારા ArchAI ડ્રૉઇંગ તૈયાર — [N] ડ્રૉઇંગ ઉપલબ્ધ |
| N14 Payment | Payment confirmed — ArchAI receipt #[id] | भुगतान कन्फर्म — ArchAI रसीद #[id] | ચુકવણી Confirmed — ArchAI રસીદ #[id] |
| N16 Revision | Your revised drawings are ready | आपकी संशोधित ड्रॉइंग तैयार हैं | તમારા Revised ડ્રૉઇંગ તૈયાર |
| N19 Expert review | Your expert review is complete — certified drawings ready | आपकी विशेषज्ञ समीक्षा पूर्ण — प्रमाणित ड्रॉइंग तैयार | Expert Review Complete — Certified ડ્રૉઇંગ તૈયાર |
| N21 Digest | Your ArchAI project is waiting for you, [Name] | [Name], आपका ArchAI प्रोजेक्ट आपका इंतज़ार कर रहा है | [Name], તમારો ArchAI પ્રોજેક્ટ રાહ જોઈ રહ્યો છે |



# 18.7 SendGrid Technical Configuration

| Config item | Value / Decision |
| --- | --- |
| From address | noreply@archai.in — used for all transactional emails |
| Reply-to address | support@archai.in — user replies routed to support queue |
| SendGrid plan | Essentials or Pro depending on volume. F2 college demo: free tier (100 emails/day) is sufficient. |
| Template engine | SendGrid Dynamic Templates. All templates stored in SendGrid dashboard. Variables passed as JSON from FastAPI. |
| Template variables | {{name}}, {{project_summary}}, {{drawing_list}}, {{cta_url}}, {{order_id}}, {{amount}}, {{locked_fields}}, {{change_field}}, {{change_from}}, {{change_to}} |
| Unsubscribe | SendGrid group unsubscribe. Two groups: Transactional (cannot opt out) and Marketing/Digest (can opt out). OTP and payment emails are Transactional. |
| Email tracking | Open tracking and click tracking enabled. Used for product analytics — which emails drive return visits. |
| Bounce handling | Hard bounces: email address flagged, no further emails sent. Soft bounces: retry 3 times over 24 hours. |
| Language routing | FastAPI selects template ID based on user.preferred_language before calling SendGrid. Three template IDs per email type (EN, HI, GU). |
| Sending trigger | FastAPI background task (Celery or asyncio). Not blocking — email sends after API response is returned to user. |



# 18.8 MSG91 Technical Configuration

| Config item | Value / Decision |
| --- | --- |
| Provider | MSG91 — best SMS delivery rates in India, simple OTP API, WhatsApp Business API available |
| OTP route | MSG91 OTP API v5. 6-digit numeric OTP. Expiry 10 minutes. Max 3 attempts before 15-minute cooldown. |
| Transactional SMS route | MSG91 Transactional Route (DLT registered). Sender ID: ARCHAI. Template pre-registered with TRAI DLT. |
| DLT registration | All SMS templates must be registered with TRAI DLT before sending. Templates for N09, N14, N19 need DLT registration. F2 college demo: use OTP route only (no DLT registration needed). |
| WhatsApp (F4+) | MSG91 WhatsApp Business API. Template messages only (as per WhatsApp Business Policy). Drawing ready and payment receipt are eligible template types. |
| Opt-out handling | SMS: reply STOP to opt out. MSG91 handles DND list automatically. |
| F2 scope | OTP only via MSG91. No transactional SMS in F2 — use in-app + email only. |



# 18.9 Build Phase Implementation

| Phase | Notification scope | What is live | What is placeholder |
| --- | --- | --- | --- |
| F2 (college demo) | In-app + email only. OTP via MSG91. | In-app notifications (all). OTP SMS (MSG91). Welcome email and drawings ready email via SendGrid free tier. | No transactional SMS (no DLT). No WhatsApp. No weekly digest. No payment emails (no Razorpay in F2). |
| F3 | Full system | All 24 notification events live. SendGrid production account. MSG91 transactional SMS with DLT registration. Razorpay payment emails. | WhatsApp (F4). |
| F4 | WhatsApp | MSG91 WhatsApp Business API. Drawing ready and payment receipt via WhatsApp. | — |
| F5 | Push notifications | Native iOS and Android push notifications for mobile app. | — |


---

<!-- FILE 15: ArchAI_Ch19_Tech_Stack.docx -->

# ArchAI_Ch19_Tech_Stack.docx

**ArchAI**
**Chapter 19 — Technology Stack: FastAPI, Ollama & C++ Bridge**
*19A: FastAPI Architecture  |  19B: Ollama Integration Layer  |  19C: C++ Engine Bridge*

# Chapter 19A — FastAPI Architecture
FastAPI is the Python backend that sits between every client and every backend system. It handles authentication, request validation, database access, job orchestration, and file serving. It is the sole entry point for the React frontend, and the sole caller of Ollama and the C++ structural engine.

## 19A.1 Architecture Overview

| Component | Technology | Role |
| --- | --- | --- |
| Web framework | FastAPI 0.110+ | Async Python API. OpenAPI docs auto-generated. Pydantic validation on all inputs/outputs. |
| ASGI server | Uvicorn + Gunicorn | Uvicorn worker processes behind Gunicorn process manager. 4 workers on F3 production server. |
| Database ORM | SQLAlchemy 2.0 (async) | Async SQLAlchemy with PostgreSQL asyncpg driver. Connection pooling via SQLAlchemy pool. |
| Authentication | JWT (python-jose) + bcrypt | Access token (15 min TTL) + refresh token (30 days TTL). Stored in httpOnly cookies on web. |
| Background jobs | FastAPI BackgroundTasks + Celery (F3) | F2: FastAPI BackgroundTasks for Track A/B generation. F3+: Celery with Redis broker for robust job queuing. |
| File storage | Local filesystem (F2) / S3-compatible (F3) | F2: /app/outputs/ directory. F3: AWS S3 or DigitalOcean Spaces. Served via signed URLs. |
| Caching | Redis (F3) | CountryStandards data cached. Session data cached. Rate limit counters. |
| Environment | Python 3.11+ on Ubuntu 24.04 | Docker container in F3. Direct process in F2 for simplicity. |


## 19A.2 Route Organisation

| FastAPI route structure — all API endpoints<br>──────────────────────────────────────────────────────────────────────────────────────────<br>app/<br>main.py                  # FastAPI app init, middleware, router registration<br>routers/<br>auth.py                # POST /auth/otp/send, /auth/otp/verify, /auth/google, /auth/apple<br># POST /auth/refresh, POST /auth/logout<br>projects.py            # GET  /projects/{id}<br># POST /projects  (create new project)<br># PATCH /projects/{id}/upp  (update UPP fields)<br># POST /projects/{id}/confirm  (submit Confirmation Form)<br># POST /projects/{id}/archive<br># DELETE /projects/{id}<br>conversation.py        # POST /projects/{id}/messages  (send user message, trigger extraction)<br># GET  /projects/{id}/messages  (conversation history)<br>generation.py          # POST /projects/{id}/generate/track-a  (trigger Track A)<br># POST /projects/{id}/generate/track-b  (trigger Track B)<br># GET  /projects/{id}/generation-status  (poll status)<br>drawings.py            # GET  /projects/{id}/drawings  (list all drawings)<br># GET  /projects/{id}/drawings/{code}  (get drawing SVG/PDF)<br># GET  /projects/{id}/drawings/{code}/download  (download file)<br>changes.py             # POST /projects/{id}/changes  (initiate field change request)<br># GET  /projects/{id}/changes  (list change history)<br>payments.py            # POST /payments/create-order  (Razorpay order creation)<br># POST /payments/webhook  (Razorpay webhook handler)<br>addons.py              # GET  /addons  (list available add-ons)<br># POST /projects/{id}/addons/{addon_id}/purchase<br>users.py               # GET  /users/me  (current user profile)<br># PATCH /users/me  (update profile / language)<br>admin.py               # Admin-only routes (requires admin role JWT claim)<br># POST /admin/advisory-rules, GET /admin/projects, etc.<br>middleware/<br>auth.py                # JWT verification middleware — applies to all protected routes<br>rate_limit.py          # Rate limiting: 60 req/min per IP, 200 req/min per user<br>request_id.py          # Adds X-Request-ID header to every request and response<br>cors.py                # CORS config — allow archai.in and localhost:3000<br>services/<br>extraction.py          # NLP extraction pipeline (calls Ollama)<br>conflict.py            # Conflict detection engine<br>advisory.py            # Smart Advisory Layer trigger evaluation<br>track_a.py             # Track A orchestration (calls C++ engine)<br>track_b.py             # Track B orchestration (calls Ollama for report sections)<br>notifications.py       # SendGrid email + MSG91 SMS sending<br>payments.py            # Razorpay order creation and webhook processing<br>models/<br>project.py             # SQLAlchemy Project model<br>user.py                # SQLAlchemy User model<br>drawing.py             # SQLAlchemy Drawing model<br>schemas/<br>upp.py                 # Pydantic UPP schema (full validation model)<br>requests.py            # Pydantic request body schemas<br>responses.py           # Pydantic response schemas |
| --- |


## 19A.3 Authentication Flow

| Step | Endpoint | What happens |
| --- | --- | --- |
| 1. OTP send | POST /auth/otp/send  {phone: '+91XXXXXXXXXX'} | FastAPI calls MSG91 OTP API. Stores OTP hash + expiry in Redis (10 min TTL). Returns 200. |
| 2. OTP verify | POST /auth/otp/verify  {phone, otp} | FastAPI validates OTP against Redis hash. Creates user record if new. Issues access token (JWT, 15 min) + refresh token (JWT, 30 days) in httpOnly cookies. Returns user object. |
| 3. Google SSO | POST /auth/google  {id_token} | FastAPI verifies Google ID token via google-auth library. Creates/finds user. Issues tokens same as OTP flow. |
| 4. Apple SSO | POST /auth/apple  {identity_token} | FastAPI verifies Apple identity token. Same as Google flow. |
| 5. Token refresh | POST /auth/refresh | FastAPI reads refresh token from httpOnly cookie. Issues new access token. If refresh token expired: 401 — re-login required. |
| 6. Protected route | Any /projects/* route | JWT middleware extracts access token from Authorization header or httpOnly cookie. Validates signature + expiry. Injects user_id into request state. |
| 7. Guest session | POST /projects (no auth) | No JWT required. Creates project with user_id=null and is_guest_session=true. Guest session ID in response. Stored client-side in localStorage. |
| 8. Guest migration | POST /auth/otp/verify (after guest session) | After account creation: FastAPI looks for guest_session_id in request. Migrates all UPP data from guest project to new authenticated project. Deletes guest project. |


## 19A.4 Core Request — POST /projects/{id}/messages
This is the most critical endpoint in the system. It receives a user conversation message, runs the NLP extraction pipeline, applies conflict detection, updates the UPP, evaluates advisory triggers, and returns the next AI message. Everything in the conversation flows through this endpoint.


| POST /projects/{id}/messages — full handler logic<br>──────────────────────────────────────────────────────────────────────────────────────────<br># schemas/requests.py<br>class MessageRequest(BaseModel):<br>content: str                    # User's raw message text<br>language: str = 'english'       # Current session language<br># routers/conversation.py<br>@router.post('/{project_id}/messages')<br>async def send_message(<br>project_id: UUID,<br>body: MessageRequest,<br>db: AsyncSession = Depends(get_db),<br>current_user: Optional[User] = Depends(get_optional_user)<br>):<br># 1. Load project and verify access<br>project = await db.get(Project, project_id)<br>if not project:<br>raise HTTPException(404, 'Project not found')<br>if project.user_id and project.user_id != current_user.id:<br>raise HTTPException(403, 'Access denied')<br># 2. Load current conversation state<br>state = ConversationState.from_project(project)<br>upp = project.upp  # dict from JSONB<br># 3. Store user message<br>await store_message(db, project_id, 'user', body.content, body.language)<br># 4. Run NLP extraction (calls Ollama — async, up to 10 sec)<br>extraction = await extraction_service.extract(<br>user_message=body.content,<br>current_state=state,<br>upp=upp,<br>language=body.language<br>)<br># 5. Apply high/med confidence extractions to UPP<br>upp = apply_extractions(upp, extraction.results)<br># 6. Run conflict detection<br>conflicts = await conflict_service.check(<br>new_values=extraction.new_values,<br>upp=upp<br>)<br># 7. Evaluate Smart Advisory triggers<br>advisories = await advisory_service.evaluate(upp)<br>upp['advisory_queue'] = merge_advisories(upp.get('advisory_queue', []), advisories)<br># 8. Advance conversation state<br>state.advance(extraction, conflicts)<br># 9. Generate next AI message<br>next_message = state.get_next_message(<br>extraction=extraction,<br>conflicts=conflicts,<br>upp=upp,<br>language=body.language<br>)<br># 10. Save updated UPP to database<br>project.upp = upp<br>project.updated_at = datetime.utcnow()<br>await db.commit()<br># 11. Store UPP snapshot to history<br>await store_upp_history(db, project_id, upp, 'extraction')<br># 12. Store AI message<br>await store_message(db, project_id, 'assistant', next_message.content, body.language)<br>return {<br>'message': next_message,<br>'state': state.to_dict(),<br>'extraction_summary': extraction.summary,<br>'conflicts': [c.to_dict() for c in conflicts if c.severity in ['HIGH', 'MED']],<br>'advisories_triggered': len(advisories)<br>} |
| --- |


## 19A.5 Error Handling

| Error type | HTTP status | Response body | Recovery |
| --- | --- | --- | --- |
| Validation error (bad request body) | 422 Unprocessable Entity | Pydantic error details with field paths | Client fixes request |
| Project not found | 404 Not Found | {'detail': 'Project not found'} | Client redirects to project list |
| Unauthorized (no/invalid JWT) | 401 Unauthorized | {'detail': 'Not authenticated'} | Client triggers refresh token flow |
| Forbidden (wrong user) | 403 Forbidden | {'detail': 'Access denied'} | Client redirects |
| Ollama extraction timeout | 503 Service Unavailable | {'detail': 'AI extraction unavailable', 'fallback': 'keyword_mode'} | System falls back to spaCy keyword extraction. User sees slower but functional response. |
| C++ engine failure | 503 Service Unavailable | {'detail': 'Drawing generation failed', 'error_code': 'TRACK_A_ERROR', 'engine_log': '...'} | Track A status set to 'failed'. User notified via N11. Support ticket raised automatically. |
| Database error | 500 Internal Server Error | {'detail': 'Internal error', 'request_id': '...'} | Request ID logged. FastAPI returns 500. Frontend shows generic error with request ID for support. |
| Rate limit exceeded | 429 Too Many Requests | {'detail': 'Rate limit exceeded', 'retry_after': 60} | Client backs off for retry_after seconds. |
| Payment webhook validation failure | 400 Bad Request | {'detail': 'Invalid webhook signature'} | Webhook rejected. Razorpay retries automatically. |



# Chapter 19B — Ollama Integration Layer
The Ollama integration layer is the abstraction between FastAPI and the locally running Llama 3 8B model. It handles prompt construction, API calls, response parsing, timeout handling, mode switching (online/offline/light/fallback), and retry logic.

## 19B.1 Ollama Call Contexts

| Context | Temperature | Max tokens | Timeout | Called from |
| --- | --- | --- | --- | --- |
| NLP extraction (all types) | 0.05 | 300 | 10 sec | POST /projects/{id}/messages |
| Conflict detection | 0.05 | 250 | 8 sec | POST /projects/{id}/messages (after extraction) |
| Advisory personalisation | 0.3 | 200 | 8 sec | Advisory service — evaluate() |
| Track B — S1 Welcome | 0.4 | 400 | 30 sec | POST /projects/{id}/generate/track-b |
| Track B — S2 Plot | 0.4 | 600 | 30 sec | Same |
| Track B — S3 Home design | 0.4 | 1000 | 45 sec | Same |
| Track B — S4 Foundation | 0.4 | 800 | 45 sec | Same |
| Track B — S5 Budget | 0.4 | 700 | 45 sec | Same |
| Track B — S6 Advisory | 0.4 | 1000 | 45 sec | Same |
| Track B — S7 Next steps | 0.4 | 600 | 30 sec | Same |
| Track B — S8 Drawings guide | 0.4 | 400 | 30 sec | Same |
| Track C Tier 3 mood pipeline | 0.5 | 800 | 60 sec | POST /projects/{id}/generate/track-c-tier3 |


## 19B.2 Ollama Client Service

| services/ollama_client.py — full Ollama integration layer<br>──────────────────────────────────────────────────────────────────────────────────────────<br>import httpx<br>import asyncio<br>import json<br>from enum import Enum<br>from typing import Optional<br>class OllamaMode(Enum):<br>ONLINE   = 'online'    # Server-side Ollama (production — fast, GPU)<br>LOCAL    = 'local'     # Device-local Ollama (8GB+ RAM, llama3:8b)<br>LIGHT    = 'light'     # Device-local Ollama (4-8GB RAM, phi3:mini)<br>FALLBACK = 'fallback'  # spaCy keyword matching (< 4GB RAM, no Ollama)<br>OLLAMA_ENDPOINTS = {<br>OllamaMode.ONLINE: 'http://localhost:11434',  # Same server as FastAPI in F2<br>OllamaMode.LOCAL:  'http://localhost:11434',<br>OllamaMode.LIGHT:  'http://localhost:11434',<br>}<br>OLLAMA_MODELS = {<br>OllamaMode.ONLINE: 'llama3:8b',<br>OllamaMode.LOCAL:  'llama3:8b',<br>OllamaMode.LIGHT:  'phi3:mini',<br>OllamaMode.FALLBACK: None,<br>}<br>class OllamaClient:<br>def __init__(self, mode: OllamaMode = OllamaMode.ONLINE):<br>self.mode = mode<br>self.model = OLLAMA_MODELS[mode]<br>self.base_url = OLLAMA_ENDPOINTS.get(mode, '')<br>async def generate(<br>self,<br>system_prompt: str,<br>user_prompt: str,<br>temperature: float = 0.05,<br>max_tokens: int = 300,<br>timeout: float = 10.0,<br>retries: int = 2<br>) -> str:<br>if self.mode == OllamaMode.FALLBACK:<br>raise OllamaUnavailableError('Ollama not available — use keyword fallback')<br>payload = {<br>'model': self.model,<br>'prompt': user_prompt,<br>'system': system_prompt,<br>'options': {<br>'temperature': temperature,<br>'num_predict': max_tokens,<br>},<br>'format': 'json',    # Force JSON output mode<br>'stream': False<br>}<br>for attempt in range(retries + 1):<br>try:<br>async with httpx.AsyncClient(timeout=timeout) as client:<br>response = await client.post(<br>f'{self.base_url}/api/generate',<br>json=payload<br>)<br>response.raise_for_status()<br>result = response.json()<br>return result['response']<br>except httpx.TimeoutException:<br>if attempt == retries:<br>raise OllamaTimeoutError(f'Ollama timed out after {timeout}s')<br>await asyncio.sleep(0.5 * (attempt + 1))   # exponential backoff<br>except httpx.HTTPStatusError as e:<br>raise OllamaAPIError(f'Ollama HTTP {e.response.status_code}')<br>async def generate_json(<br>self, system_prompt: str, user_prompt: str, **kwargs<br>) -> dict:<br>raw = await self.generate(system_prompt, user_prompt, **kwargs)<br>try:<br># Strip markdown fences if model added them despite format:json<br>clean = raw.strip().lstrip('```json').rstrip('```').strip()<br>return json.loads(clean)<br>except json.JSONDecodeError as e:<br>raise OllamaParseError(f'Could not parse JSON from Ollama: {e}\nRaw: {raw[:200]}') |
| --- |


## 19B.3 Mode Detection and Switching

| services/ollama_mode.py — detect available Ollama mode on startup<br>──────────────────────────────────────────────────────────────────────────────────────────<br>async def detect_ollama_mode() -> OllamaMode:<br>'''<br>Called at FastAPI startup. Determines which Ollama mode to use.<br>Result stored in app.state.ollama_mode.<br>'''<br># 1. Check if server-side Ollama is running (port 11434)<br>try:<br>async with httpx.AsyncClient(timeout=2.0) as client:<br>r = await client.get('http://localhost:11434/api/tags')<br>models = [m['name'] for m in r.json().get('models', [])]<br>if 'llama3:8b' in models:<br>return OllamaMode.ONLINE<br>elif 'phi3:mini' in models:<br>return OllamaMode.LIGHT<br>else:<br># Ollama running but no suitable model pulled<br>return OllamaMode.FALLBACK<br>except (httpx.ConnectError, httpx.TimeoutException):<br># Ollama not running at all<br>return OllamaMode.FALLBACK<br># main.py — startup event<br>@app.on_event('startup')<br>async def startup():<br>app.state.ollama_mode = await detect_ollama_mode()<br>app.state.ollama_client = OllamaClient(mode=app.state.ollama_mode)<br>print(f'Ollama mode: {app.state.ollama_mode.value}')<br># Warn if running in fallback mode<br>if app.state.ollama_mode == OllamaMode.FALLBACK:<br>print('WARNING: Ollama not available. NLP extraction using keyword fallback.')<br>print('Quality of field extraction will be significantly reduced.') |
| --- |


## 19B.4 Extraction Service — Full Pipeline

| services/extraction.py — complete extraction service<br>──────────────────────────────────────────────────────────────────────────────────────────<br>from .ollama_client import OllamaClient, OllamaMode<br>from .fallback_extraction import keyword_extract  # spaCy-based fallback<br>from prompts.master import MASTER_SYSTEM_PROMPT<br>from prompts.extraction import get_extraction_prompt<br>from models.conversation import ConversationState<br>import logging<br>logger = logging.getLogger('archai.extraction')<br>class ExtractionService:<br>def __init__(self, ollama_client: OllamaClient):<br>self.ollama = ollama_client<br>async def extract(<br>self,<br>user_message: str,<br>current_state: ConversationState,<br>upp: dict,<br>language: str = 'english'<br>) -> ExtractionBundle:<br>results = []<br>active_questions = current_state.get_pending_questions()<br>for question in active_questions:<br># Build the appropriate extraction prompt<br>prompt = get_extraction_prompt(<br>question_type=question.type,<br>question_text=question.text,<br>options=getattr(question, 'options', None),<br>scale_context=getattr(question, 'scale_context', None),<br>user_message=user_message,<br>language=language<br>)<br>try:<br>if self.ollama.mode != OllamaMode.FALLBACK:<br>extracted = await self.ollama.generate_json(<br>system_prompt=MASTER_SYSTEM_PROMPT.format(language=language),<br>user_prompt=prompt,<br>temperature=0.05,<br>max_tokens=300,<br>timeout=10.0<br>)<br>else:<br># Keyword fallback — much simpler, less accurate<br>extracted = keyword_extract(user_message, question)<br>extracted['confidence'] = 'LOW'  # Always LOW in fallback mode<br>extracted['fallback_mode'] = True<br># Apply unit conversions<br>extracted = apply_unit_conversions(extracted, question.field_path)<br># Validate against field rules<br>validated = validate_field(extracted, question.field_path, upp)<br>if validated.sanity_violation:<br>extracted['confidence'] = 'LOW'<br>extracted['sanity_flag'] = validated.code<br>results.append(ExtractionResult(<br>field_path=question.field_path,<br>raw=extracted,<br>confidence=extracted.get('confidence', 'LOW'),<br>fallback=self.ollama.mode == OllamaMode.FALLBACK<br>))<br>except OllamaTimeoutError:<br>logger.warning(f'Extraction timeout for question {question.id}')<br># Add as LOW confidence with no value — trigger follow-up<br>results.append(ExtractionResult(<br>field_path=question.field_path,<br>raw={'confidence': 'LOW'},<br>confidence='LOW',<br>error='timeout'<br>))<br># Apply HIGH and MED confidence results to UPP immediately<br>updated_upp = apply_extractions_to_upp(upp, results)<br>return ExtractionBundle(<br>results=results,<br>updated_upp=updated_upp,<br>follow_ups_needed=[r for r in results if r.confidence == 'LOW'],<br>confirmations_needed=[r for r in results if r.confidence == 'MED'],<br>new_values={r.field_path: r.value for r in results if r.value is not None}<br>) |
| --- |



# Chapter 19C — C++ Structural Engine Bridge
The C++ bridge is the FastAPI service layer that orchestrates the Track A structural engine. The C++ engine is a standalone compiled binary that communicates with FastAPI exclusively via JSON files on the filesystem. It does not have a network interface. FastAPI writes an input file, invokes the binary as a subprocess, waits for completion, and reads the output files.

## 19C.1 Communication Model

| Property | Value |
| --- | --- |
| Communication method | JSON files on shared filesystem. FastAPI writes input, C++ writes output. |
| Engine invocation | Python subprocess.run() — async via asyncio.create_subprocess_exec() |
| Input file | upp_input.json — written by FastAPI to /tmp/archai/jobs/{job_id}/input/ |
| Output files | output_manifest.json + SVG files — written by C++ to /tmp/archai/jobs/{job_id}/output/ |
| Working directory | /tmp/archai/jobs/{job_id}/ — created per job, cleaned up after file upload |
| Timeout | 300 seconds (5 minutes) for standard G+1 home. 600 seconds for G+2+ |
| Parallelism | Multiple jobs run in separate subdirectories. No shared state between jobs. |
| Binary location | /app/bin/archai_engine — compiled C++17 binary deployed with Docker image |
| CountryStandards access | C++ engine reads from PostgreSQL at job start via libpqxx. Connection string passed as environment variable. |
| Error signalling | C++ writes engine_log.json with status=failed and error_code. FastAPI reads and surfaces. |


## 19C.2 Track A Orchestration Service

| services/track_a.py — full C++ bridge implementation<br>──────────────────────────────────────────────────────────────────────────────────────────<br>import asyncio<br>import json<br>import uuid<br>import shutil<br>from pathlib import Path<br>from datetime import datetime<br>ENGINE_BINARY = Path('/app/bin/archai_engine')<br>JOBS_DIR = Path('/tmp/archai/jobs')<br>class TrackAService:<br>async def run_track_a(<br>self,<br>project_id: uuid.UUID,<br>upp: dict,<br>plan_tier: str,<br>country_standards: dict<br>) -> TrackAResult:<br>job_id = str(uuid.uuid4())<br>job_dir = JOBS_DIR / job_id<br>input_dir = job_dir / 'input'<br>output_dir = job_dir / 'output'<br>try:<br># 1. Create job directories<br>input_dir.mkdir(parents=True)<br>output_dir.mkdir(parents=True)<br># 2. Write input JSON<br>input_payload = {<br>'project_id': str(project_id),<br>'confirmed_at': datetime.utcnow().isoformat(),<br>'plan_tier': plan_tier,<br>'upp': upp,<br>'country_standards': country_standards<br>}<br>input_file = input_dir / 'upp_input.json'<br>input_file.write_text(json.dumps(input_payload, indent=2))<br># 3. Invoke C++ engine as subprocess<br>process = await asyncio.create_subprocess_exec(<br>str(ENGINE_BINARY),<br>'--input', str(input_file),<br>'--output-dir', str(output_dir),<br>'--log-level', 'info',<br>stdout=asyncio.subprocess.PIPE,<br>stderr=asyncio.subprocess.PIPE<br>)<br># 4. Wait with timeout<br>timeout = 300 if upp.get('building', {}).get('floor_count', 2) <= 2 else 600<br>try:<br>stdout, stderr = await asyncio.wait_for(<br>process.communicate(), timeout=timeout<br>)<br>except asyncio.TimeoutError:<br>process.kill()<br>raise TrackATimeoutError(f'Engine timed out after {timeout}s')<br># 5. Read output manifest<br>manifest_file = output_dir / 'output_manifest.json'<br>if not manifest_file.exists():<br>raise TrackAError('Engine did not produce output manifest')<br>manifest = json.loads(manifest_file.read_text())<br># 6. Check for errors in manifest<br>if manifest.get('generation_status') == 'failed':<br>errors = manifest.get('errors', [])<br>raise TrackAEngineError(<br>f'Engine reported failure: {errors}',<br>error_codes=[e.get('code') for e in errors]<br>)<br># 7. Upload SVG files to file storage<br>drawing_urls = {}<br>for drawing in manifest['drawings']:<br>svg_path = output_dir / drawing['filename']<br>url = await file_storage.upload(<br>local_path=svg_path,<br>remote_path=f'projects/{project_id}/drawings/{drawing["code"]}.svg'<br>)<br>drawing_urls[drawing['code']] = url<br># 8. Upload BOQ JSON<br>boq_path = output_dir / manifest['boq']['filename']<br>boq_data = json.loads(boq_path.read_text())<br>return TrackAResult(<br>success=True,<br>manifest=manifest,<br>drawing_urls=drawing_urls,<br>boq=boq_data,<br>warnings=manifest.get('warnings', []),<br>is_code_flags=manifest.get('is_code_flags', [])<br>)<br>finally:<br># 9. Always clean up job directory<br>if job_dir.exists():<br>shutil.rmtree(job_dir)<br>async def store_track_a_results(<br>self, db: AsyncSession, project_id: UUID, result: TrackAResult<br>):<br># Store each drawing record in the drawings table<br>for code, url in result.drawing_urls.items():<br>drawing = Drawing(<br>project_id=project_id,<br>code=code,<br>version=1,<br>svg_url=url,<br>generated_at=datetime.utcnow()<br>)<br>db.add(drawing)<br># Update project status<br>await db.execute(<br>update(Project)<br>.where(Project.id == project_id)<br>.values(<br>track_a_status='complete',<br>track_a_completed_at=datetime.utcnow()<br>)<br>)<br>await db.commit() |
| --- |


## 19C.3 Track A Background Job Flow

| routers/generation.py — Track A generation endpoint<br>──────────────────────────────────────────────────────────────────────────────────────────<br>@router.post('/{project_id}/generate/track-a')<br>async def trigger_track_a(<br>project_id: UUID,<br>background_tasks: BackgroundTasks,<br>db: AsyncSession = Depends(get_db),<br>current_user: User = Depends(get_current_user)<br>):<br># Validate project state<br>project = await db.get(Project, project_id)<br>if not project:<br>raise HTTPException(404, 'Project not found')<br>if project.user_id != current_user.id:<br>raise HTTPException(403, 'Access denied')<br>if project.upp.get('project_status') != 'confirmed':<br>raise HTTPException(400, 'Project must be confirmed before generating drawings')<br>if project.track_a_status in ['running', 'complete']:<br>raise HTTPException(409, 'Track A is already running or complete')<br># Set status to running<br>project.track_a_status = 'running'<br>project.track_a_started_at = datetime.utcnow()<br>await db.commit()<br># Load country standards for this project<br>country_standards = await load_country_standards(<br>db, project.upp['plot']['city']['value']<br>)<br># Add background task<br>background_tasks.add_task(<br>run_track_a_background,<br>project_id=project_id,<br>upp=project.upp,<br>plan_tier=project.plan_tier,<br>country_standards=country_standards<br>)<br>return {'status': 'generating', 'estimated_minutes': 3}<br>async def run_track_a_background(<br>project_id: UUID, upp: dict, plan_tier: str, country_standards: dict<br>):<br>'''Background task — runs after response is sent to client.'''<br>async with AsyncSessionLocal() as db:<br>try:<br>result = await track_a_service.run_track_a(<br>project_id, upp, plan_tier, country_standards<br>)<br>await track_a_service.store_track_a_results(db, project_id, result)<br># Trigger notification N09 (drawings ready)<br>await notification_service.send(db, project_id, 'N09')<br># Auto-trigger Track B<br>background_tasks.add_task(run_track_b_background, project_id, upp, result)<br>except TrackAError as e:<br>await db.execute(<br>update(Project).where(Project.id == project_id)<br>.values(track_a_status='failed')<br>)<br>await db.commit()<br>await notification_service.send(db, project_id, 'N11')  # error notification<br>logger.error(f'Track A failed for {project_id}: {e}') |
| --- |


## 19C.4 Error Codes from C++ Engine

| Error code | Meaning | FastAPI action | User message |
| --- | --- | --- | --- |
| FSI_EXCEEDED | Total BUA exceeds FSI-permitted area | Halt. Surface to user. Require adjustment of room count or floor count. | Your planned rooms exceed the permitted floor space for your plot. Please reduce room count or floor count. |
| IS13920_REQUIRED | Seismic Zone III/IV/V detected but ductile detailing not applied | HALT — this should never happen (always applied automatically). Log and alert dev team. | Internal error — please contact support (code: IS13920_REQUIRED). |
| NBC_STAIR_VIOLATION | Staircase riser/tread/headroom outside NBC limits | HALT. Log violation. Try alternative step count. If still fails: halt and surface. | The staircase design has a safety constraint. Our team will review this project. |
| NBC_ROOM_MIN_VIOLATION | One or more rooms below NBC minimum area | WARN (not halt). Flag room(s) in manifest. Continue generation. | Note: [Room name] is slightly below the NBC recommended minimum area of [X] sqm. |
| SETBACK_VIOLATION | Building footprint exceeds permitted setbacks | HALT. Surface to user immediately. | Your home layout extends beyond the permitted setback boundaries. Please reduce the floor area. |
| COLUMN_SPAN_EXCEEDED | Column span exceeds IS 456 maximum of 6m | Auto-correct: add intermediate column. Log warning. Continue. | Advisory: an intermediate column was added to maintain structural safety (IS 456 span limit). |
| SOIL_CAPACITY_EXCEEDED | Column load exceeds soil SBC | Switch to raft foundation automatically. Log. WARN in manifest. | Advisory: the design has been upgraded to a raft foundation due to load requirements. |
| GENERATION_TIMEOUT | Engine ran longer than max allowed time | Abort. Set status to failed. Send N11. | Drawing generation took longer than expected. We are investigating. |



# 19D — File Generation Pipeline
All generated files (SVG drawings, PDF reports, BOQ JSON, DXF exports) are stored via the file storage service and served to clients via signed URLs. This section documents the file naming conventions, storage paths, format conversions, and signed URL generation.

## 19D.1 File Naming Convention

| File type | Naming pattern | Example |
| --- | --- | --- |
| SVG drawing | projects/{project_id}/drawings/v{version}/{code}.svg | projects/abc-123/drawings/v1/FP_GF.svg |
| PDF drawing | projects/{project_id}/drawings/v{version}/{code}.pdf | projects/abc-123/drawings/v1/FP_GF.pdf |
| DXF drawing | projects/{project_id}/drawings/v{version}/{code}.dxf | projects/abc-123/drawings/v1/FP_GF.dxf |
| BOQ JSON | projects/{project_id}/boq/v{version}/structural_boq.json | projects/abc-123/boq/v1/structural_boq.json |
| Track B report (PDF) | projects/{project_id}/reports/v{version}/design_report.pdf | projects/abc-123/reports/v1/design_report.pdf |
| Track B report (markdown) | projects/{project_id}/reports/v{version}/design_report.md | projects/abc-123/reports/v1/design_report.md |
| UPP input (temp) | jobs/{job_id}/input/upp_input.json | Deleted after Track A completes |
| Share link (view-only) | shares/{share_token}/{code}.svg | 7-day expiry. Token is signed JWT. |


## 19D.2 SVG to PDF Conversion

| services/file_pipeline.py — SVG to PDF via cairosvg<br>──────────────────────────────────────────────────────────────────────────────────────────<br>import cairosvg<br>import tempfile<br>from pathlib import Path<br>async def convert_svg_to_pdf(<br>svg_path: Path,<br>output_path: Path,<br>dpi: int = 300<br>) -> Path:<br>'''Convert a Track A SVG drawing to a print-ready PDF.'''<br>cairosvg.svg2pdf(<br>url=str(svg_path),<br>write_to=str(output_path),<br>dpi=dpi,<br>unsafe=False<br>)<br>return output_path<br>async def convert_svg_to_dxf(<br>svg_path: Path,<br>output_path: Path<br>) -> Path:<br>'''<br>Convert SVG to DXF for AutoCAD compatibility.<br>Uses ezdxf library for DXF generation.<br>Note: SVG to DXF conversion is lossy — text and complex fills<br>may not translate perfectly. DXF output is structural geometry only.<br>'''<br>import ezdxf<br>from svg_to_dxf import convert  # custom conversion utility<br>convert(str(svg_path), str(output_path))<br>return output_path<br>async def generate_signed_url(<br>file_path: str,<br>expiry_seconds: int = 604800  # 7 days<br>) -> str:<br>'''Generate a time-limited signed URL for file access.'''<br># F2: serve directly from local filesystem with a signed JWT in URL<br># F3: use S3 presigned URL<br>import jwt<br>token = jwt.encode(<br>{'path': file_path, 'exp': time.time() + expiry_seconds},<br>settings.FILE_SIGNING_SECRET,<br>algorithm='HS256'<br>)<br>return f'{settings.BASE_URL}/files/{token}' |
| --- |



# 19E — F2 Local Development Setup
This section documents exactly how to run ArchAI locally for the F2 college demo build. Everything runs on a single machine without Docker in F2 to keep setup simple.

## 19E.1 Prerequisites

| Component | Version | Install command |
| --- | --- | --- |
| Python | 3.11+ | pyenv install 3.11.9 or system package |
| PostgreSQL | 15+ | brew install postgresql@15 or apt install postgresql |
| Ollama | Latest | curl -fsSL https://ollama.ai/install.sh \| sh |
| Llama 3 8B model | Latest | ollama pull llama3:8b  (requires ~5GB download) |
| Node.js | 20+ | nvm install 20  (for React frontend) |
| C++ compiler | g++ 11+ or clang++ 14+ | apt install build-essential or xcode-select --install |
| libpqxx | 7.x | apt install libpqxx-dev or brew install libpqxx |


## 19E.2 Environment Setup

| F2 local setup — step by step<br>──────────────────────────────────────────────────────────────────────────────────────────<br># 1. Clone the repo<br>git clone https://github.com/archai/archai-app.git<br>cd archai-app<br># 2. Python virtual environment<br>python3.11 -m venv venv<br>source venv/bin/activate<br>pip install -r requirements.txt<br># 3. Environment variables (.env file)<br>cp .env.example .env<br># Edit .env:<br># DATABASE_URL=postgresql+asyncpg://archai:archai@localhost/archai_dev<br># JWT_SECRET=your-local-secret-key-change-in-production<br># FILE_SIGNING_SECRET=your-local-file-secret<br># OLLAMA_URL=http://localhost:11434<br># SENDGRID_API_KEY=  (leave blank for F2 — emails log to console)<br># MSG91_API_KEY=     (leave blank for F2 — OTP logged to console)<br># RAZORPAY_KEY_ID=   (leave blank for F2 — payments mocked)<br># 4. Database setup<br>createdb archai_dev<br>alembic upgrade head          # Run all migrations<br>python scripts/seed_db.py     # Seed CountryStandards, advisory rules<br># 5. Build C++ engine<br>cd engine/<br>make build<br># Binary will be at: engine/bin/archai_engine<br>cd ..<br># 6. Start Ollama (if not already running as a service)<br>ollama serve &<br># 7. Start FastAPI<br>uvicorn app.main:app --reload --port 8000<br># 8. Start React frontend (separate terminal)<br>cd frontend/<br>npm install<br>npm run dev<br># Frontend at: http://localhost:3000<br># API at:      http://localhost:8000<br># API docs at: http://localhost:8000/docs<br># Verify everything is working:<br>curl http://localhost:8000/health<br># Expected: {status: ok, ollama_mode: local, db: connected} |
| --- |


## 19E.3 F2 Simplifications vs F3 Production

| Component | F2 (local demo) | F3 (production) |
| --- | --- | --- |
| Database | PostgreSQL local — single connection, no pooling | PostgreSQL with async connection pool, 10-20 connections |
| Background jobs | FastAPI BackgroundTasks (in-process, synchronous) | Celery with Redis broker — separate worker processes |
| File storage | Local /tmp/ directory — no cloud storage | AWS S3 or DigitalOcean Spaces with CDN |
| Email | SendGrid calls skipped — email content logged to console | SendGrid production account — real emails sent |
| SMS/OTP | OTP printed to console — no MSG91 call | MSG91 production — real OTP sent |
| Payments | Razorpay calls mocked — payment immediately approved | Razorpay production — real payment processing |
| Secrets management | Plaintext .env file | Environment variables via Docker secrets or cloud KMS |
| Monitoring | Print statements and FastAPI /docs | Sentry for error tracking, Prometheus for metrics |
| HTTPS | HTTP only (localhost) | HTTPS via Let's Encrypt / Nginx reverse proxy |
| Ollama | Local llama3:8b on developer machine | Server-side Ollama with GPU (A10 or similar) for speed |


---

<!-- FILE 16: ArchAI_Ch20_Payments_Security_DevOps.docx -->

# ArchAI_Ch20_Payments_Security_DevOps.docx

**ArchAI**
**Chapter 20 — Payments, Security, CI/CD and Backup**
*20: Razorpay Integration  |  20A: API Security  |  16F: CI/CD  |  16G: Backup & Disaster Recovery*

# Chapter 20 — Razorpay Payment Integration
Razorpay handles all payment processing in ArchAI: plan purchases, add-on purchases, and Strike 2 change request fees. This chapter documents the complete payment flow, webhook handling, and refund policy.

## 20.1 Payment Trigger Points

| Trigger | Amount range | Flow |
| --- | --- | --- |
| Plan upgrade (Basic/Complete/Premium/Pro) | Rs. 2,999 - Rs. 14,999 | User clicks upgrade in dashboard Add-ons section → Razorpay checkout → webhook confirms → plan unlocked → Track A/B/C/D re-triggered for newly unlocked drawings |
| Track C add-on (Tier 1/2/3) | Rs. 1,499 - Rs. 7,999 | Same flow — purchase unlocks Track C generation |
| Track D add-on (MEP Basic/Complete) | Rs. 2,499 - Rs. 4,999 | Same flow — purchase unlocks Track D generation |
| Strike 2 field change fee | Rs. 499 - Rs. 1,999 (by impact tier) | User confirms Strike 2 change in Change Request flow (Ch 17.7.3) → Razorpay checkout → webhook confirms → drawing regeneration triggered |
| Individual add-ons (Vastu report, expert review etc.) | Rs. 499 - Rs. 2,999 | Same flow as plan upgrade |


## 20.2 Payment Flow — Order Creation

| routers/payments.py — order creation endpoint<br>──────────────────────────────────────────────────────────────────────────────────────────<br>@router.post('/payments/create-order')<br>async def create_order(<br>body: CreateOrderRequest,  # {item_type, item_id, project_id}<br>db: AsyncSession = Depends(get_db),<br>current_user: User = Depends(get_current_user)<br>):<br># 1. Resolve amount based on item type<br>amount_inr = await resolve_item_amount(db, body.item_type, body.item_id, body.project_id)<br># 2. Create Razorpay order<br>razorpay_client = razorpay.Client(<br>auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)<br>)<br>order = razorpay_client.order.create({<br>'amount': amount_inr * 100,  # Razorpay uses paise<br>'currency': 'INR',<br>'receipt': f'archai_{body.project_id}_{body.item_type}_{uuid4().hex[:8]}',<br>'notes': {<br>'project_id': str(body.project_id),<br>'item_type': body.item_type,<br>'item_id': str(body.item_id),<br>'user_id': str(current_user.id)<br>}<br>})<br># 3. Store pending order in DB<br>payment_record = Payment(<br>id=uuid4(),<br>razorpay_order_id=order['id'],<br>project_id=body.project_id,<br>user_id=current_user.id,<br>item_type=body.item_type,<br>item_id=body.item_id,<br>amount_inr=amount_inr,<br>status='pending',<br>created_at=datetime.utcnow()<br>)<br>db.add(payment_record)<br>await db.commit()<br>return {<br>'order_id': order['id'],<br>'amount': amount_inr,<br>'currency': 'INR',<br>'razorpay_key': settings.RAZORPAY_KEY_ID  # public key for client checkout<br>} |
| --- |


## 20.3 Webhook Handler

| routers/payments.py — webhook endpoint<br>──────────────────────────────────────────────────────────────────────────────────────────<br>@router.post('/payments/webhook')<br>async def razorpay_webhook(<br>request: Request,<br>db: AsyncSession = Depends(get_db)<br>):<br># 1. Verify webhook signature (critical — prevents spoofed payment confirmations)<br>payload = await request.body()<br>signature = request.headers.get('X-Razorpay-Signature')<br>try:<br>razorpay_client.utility.verify_webhook_signature(<br>payload.decode(), signature, settings.RAZORPAY_WEBHOOK_SECRET<br>)<br>except razorpay.errors.SignatureVerificationError:<br>raise HTTPException(400, 'Invalid webhook signature')<br>event = json.loads(payload)<br>if event['event'] == 'payment.captured':<br>order_id = event['payload']['payment']['entity']['order_id']<br># 2. Find pending payment record<br>payment = await db.execute(<br>select(Payment).where(Payment.razorpay_order_id == order_id)<br>)<br>payment = payment.scalar_one_or_none()<br>if not payment:<br>logger.error(f'Webhook for unknown order: {order_id}')<br>return {'status': 'ignored'}<br># 3. Idempotency check — webhook may be delivered more than once<br>if payment.status == 'completed':<br>return {'status': 'already_processed'}<br># 4. Mark payment complete<br>payment.status = 'completed'<br>payment.razorpay_payment_id = event['payload']['payment']['entity']['id']<br>payment.completed_at = datetime.utcnow()<br>await db.commit()<br># 5. Apply the purchase effect based on item type<br>if payment.item_type == 'plan_upgrade':<br>await apply_plan_upgrade(db, payment.project_id, payment.item_id)<br>elif payment.item_type == 'track_c_addon':<br>await unlock_track_c(db, payment.project_id, payment.item_id)<br>background_tasks.add_task(run_track_c_background, payment.project_id)<br>elif payment.item_type == 'track_d_addon':<br>await unlock_track_d(db, payment.project_id, payment.item_id)<br>background_tasks.add_task(run_track_d_background, payment.project_id)<br>elif payment.item_type == 'change_request_strike2':<br>await apply_change_request(db, payment.item_id)  # change_request_id<br>background_tasks.add_task(regenerate_drawings_background, payment.project_id)<br># 6. Send payment confirmation (N14)<br>await notification_service.send(db, payment.project_id, 'N14', payment=payment)<br>elif event['event'] == 'payment.failed':<br># Handle failed payment — N15 notification<br>order_id = event['payload']['payment']['entity']['order_id']<br>payment = await get_payment_by_order(db, order_id)<br>if payment:<br>payment.status = 'failed'<br>await db.commit()<br>await notification_service.send(db, payment.project_id, 'N15')<br>return {'status': 'ok'} |
| --- |


## 20.4 Payment Methods Supported

| Method | Razorpay support | Notes |
| --- | --- | --- |
| UPI | Yes — UPI intent and collect | Most popular method for Indian users. Instant confirmation. |
| Credit/Debit cards | Yes — Visa, Mastercard, RuPay, Amex | Standard card checkout. |
| Net banking | Yes — 50+ Indian banks | Slower confirmation (redirect flow) but widely trusted. |
| Wallets | Yes — Paytm, PhonePe, Amazon Pay, Mobikwik | Convenient for users with existing wallet balance. |
| EMI | Yes — for amounts above Rs. 3,000 via supporting banks | Relevant for Premium/Pro plan purchases. |
| International cards | Yes — for diaspora users or international expansion | Same checkout flow, currency conversion handled by Razorpay. |


## 20.5 Refund Policy

| Scenario | Refund eligibility | Process |
| --- | --- | --- |
| Track A generation fails permanently (engine error, not user data issue) | Full refund of plan purchase | Automatic — triggered by engine_log status='failed' with non-user-correctable error code. Refund processed via Razorpay refund API within 24 hours. |
| User changes mind within 24 hours of purchase, before drawings generated | Full refund on request | Manual — support ticket required. Refunded if Track A has not yet started. |
| User changes mind after drawings are generated | No refund — drawings already delivered as the product | Stated clearly in T&C before purchase. |
| Strike 2 change request — drawings fail to regenerate due to engine error | Full refund of change fee | Automatic, same as above. |
| Duplicate payment (double-click, webhook retry) | Automatic — duplicate detected and second payment refunded | Idempotency check in webhook handler prevents double-processing; if double charge somehow occurs, automatic refund triggered by reconciliation job. |
| Refund processing time | 5-7 business days (Razorpay standard) | Standard Razorpay refund timeline, communicated to user in refund confirmation email. |



# Chapter 20A — API Security and Rate Limiting

## 20A.1 Rate Limiting

| Endpoint group | Limit | Window | Enforcement |
| --- | --- | --- | --- |
| Authentication (OTP send) | 5 requests | Per phone number per hour | Redis counter, keyed by phone number. Prevents OTP spam/abuse. |
| Authentication (OTP verify) | 10 attempts | Per phone number per hour | Redis counter. Beyond limit: 15-minute lockout (Ch 6B.6). |
| Conversation messages | 60 requests | Per user per minute | Redis counter, keyed by user_id or guest session_id. Generous — supports fast typing/chatting. |
| Track A/B/C/D generation triggers | 3 requests | Per project per hour | Prevents accidental or malicious repeated generation triggering (expensive compute). |
| General API (all other endpoints) | 200 requests | Per user per minute | Generous default — catches abuse without affecting normal use. |
| Unauthenticated requests (landing page, guest start) | 100 requests | Per IP per minute | Prevents scraping/DoS from anonymous sources. |
| Admin panel endpoints | 500 requests | Per admin user per minute | Higher limit for legitimate bulk admin operations. |


## 20A.2 Data Protection

| Data category | Protection measure |
| --- | --- |
| Passwords | Not applicable — ArchAI uses OTP/SSO only, no passwords stored. |
| JWT secrets | Stored as environment variables (F2) or cloud KMS secrets (F3). Rotated quarterly in production. |
| Phone numbers | Stored in PostgreSQL with column-level consideration for future encryption-at-rest (F3+). Never logged in plaintext in application logs. |
| Payment data | Never stored by ArchAI — Razorpay handles all card/payment details. Only razorpay_order_id and razorpay_payment_id references stored. |
| Safe room / security UPP data (Ch 5 Block H) | Flagged as sensitive in UPP schema. Excluded from any data exports, excluded from Track B report and shared drawings. Masked in admin panel by default (Ch 17B.4). |
| UPP data in transit | HTTPS/TLS 1.2+ enforced for all API traffic (F3 production). HTTP allowed only on localhost for F2 development. |
| UPP data at rest | PostgreSQL with standard disk encryption (cloud provider default). Application-level field encryption considered for F4 if handling higher-sensitivity data. |
| Session tokens | httpOnly, Secure, SameSite=Strict cookies for refresh tokens. Access tokens short-lived (15 min) to limit exposure window. |
| GDPR-adjacent rights | Data export (UPP JSON download, Ch 17.9) and account deletion (30-day soft delete then hard delete, Ch 17.9) implemented as baseline good practice even though ArchAI primarily serves India. |


## 20A.3 Input Validation and Injection Prevention

| Risk | Mitigation |
| --- | --- |
| SQL injection | SQLAlchemy ORM with parameterised queries throughout. No raw SQL string concatenation. JSONB queries use SQLAlchemy's native JSONB operators. |
| Prompt injection (via conversation messages into Ollama) | User messages are always passed as the 'user content' to extract, never concatenated into the system prompt. Extraction prompts use clear delimiters. Ollama output is always parsed as JSON and validated against expected schema — unexpected fields ignored. |
| XSS (cross-site scripting) | React's default JSX escaping protects against most XSS. Any dangerouslySetInnerHTML usage (for SVG rendering) sanitised via DOMPurify before render. |
| File upload validation (supplier catalogues) | File type whitelist (CSV, XLSX, PDF only). File size limit (10MB). Virus scanning via ClamAV before processing (F3+). |
| CSRF | SameSite=Strict cookies provide baseline protection. State-changing endpoints require valid JWT in Authorization header, not solely cookie-based auth. |
| Mass assignment | Pydantic schemas explicitly define allowed fields for every request body — UPP updates cannot inject arbitrary fields outside the defined schema. |



# Chapter 16F — CI/CD Pipeline

## 16F.1 GitHub Actions Workflow

| .github/workflows/main.yml — CI/CD pipeline<br>──────────────────────────────────────────────────────────────────────────────────────────<br>name: ArchAI CI/CD<br>on:<br>push:<br>branches: [main, develop]<br>pull_request:<br>branches: [main]<br>jobs:<br>backend-test:<br>runs-on: ubuntu-latest<br>services:<br>postgres:<br>image: postgres:15<br>env: { POSTGRES_PASSWORD: test }<br>steps:<br>- uses: actions/checkout@v4<br>- uses: actions/setup-python@v5<br>with: { python-version: '3.11' }<br>- run: pip install -r requirements.txt -r requirements-dev.txt<br>- run: alembic upgrade head<br>- run: pytest tests/ --cov=app --cov-report=xml<br>- run: ruff check app/    # Linting<br>- run: mypy app/          # Type checking<br>cpp-engine-test:<br>runs-on: ubuntu-latest<br>steps:<br>- uses: actions/checkout@v4<br>- run: sudo apt-get install -y libpqxx-dev<br>- run: cd engine && make build<br>- run: cd engine && make test     # Unit tests for structural algorithms<br>- run: cd engine && ./bin/archai_engine --self-test  # Sample project regression test<br>frontend-test:<br>runs-on: ubuntu-latest<br>steps:<br>- uses: actions/checkout@v4<br>- uses: actions/setup-node@v4<br>with: { node-version: '20' }<br>- run: cd frontend && npm ci<br>- run: cd frontend && npm run lint<br>- run: cd frontend && npm run type-check<br>- run: cd frontend && npm run test<br>- run: cd frontend && npm run build   # Verify production build succeeds<br>deploy-staging:<br>needs: [backend-test, cpp-engine-test, frontend-test]<br>if: github.ref == 'refs/heads/develop'<br>runs-on: ubuntu-latest<br>steps:<br>- name: Deploy backend to staging<br>run: railway up --service archai-backend-staging<br>- name: Deploy frontend to Vercel preview<br>run: vercel deploy --token=${{ secrets.VERCEL_TOKEN }}<br>deploy-production:<br>needs: [backend-test, cpp-engine-test, frontend-test]<br>if: github.ref == 'refs/heads/main'<br>runs-on: ubuntu-latest<br>environment: production   # Requires manual approval gate<br>steps:<br>- name: Run DB migrations<br>run: alembic upgrade head<br>- name: Deploy backend<br>run: railway up --service archai-backend-prod<br>- name: Deploy frontend to Vercel production<br>run: vercel deploy --prod --token=${{ secrets.VERCEL_TOKEN }}<br>- name: Smoke test<br>run: curl -f https://api.archai.in/health \|\| exit 1 |
| --- |


## 16F.2 Branch Strategy

| Branch | Purpose | Deploy target | Merge requirement |
| --- | --- | --- | --- |
| main | Production-ready code | Production (archai.in) | PR approval required + all CI checks pass + manual deployment approval |
| develop | Integration branch — latest working features | Staging environment | PR approval required + all CI checks pass |
| feature/* | Individual feature development | None — local/PR preview only | Tests pass before merge to develop |
| college-demo | F2 college demo snapshot — frozen for submission | Local demo only, not auto-deployed | Manually maintained — cherry-picked stable commits from develop |



# Chapter 16G — Backup and Disaster Recovery

## 16G.1 Backup Strategy

| Data type | Backup method | Frequency | Retention |
| --- | --- | --- | --- |
| PostgreSQL database (production) | Automated provider snapshots (e.g. Railway/Supabase managed backups) + nightly pg_dump to S3 | Continuous (provider) + nightly (pg_dump) | 30 days rolling for nightly dumps. Provider snapshots per their policy (typically 7-30 days). |
| UPP history (upp_history table) | Included in standard DB backup — never separately purged | Same as DB | Indefinite — UPP history is the audit trail and is never deleted |
| Generated drawings (SVG/PDF files) | S3 versioning enabled + cross-region replication (F3+) | Continuous (S3 versioning on every write) | Indefinite for paid projects. 90 days for free-tier abandoned projects. |
| Uploaded supplier catalogues | S3 with versioning | Continuous | Indefinite — needed for historical pricing audit |
| Admin audit log | Included in standard DB backup | Same as DB | 2 years minimum (compliance consideration) |
| Application code | Git (GitHub) — distributed by nature | Every commit | Indefinite — full git history |


## 16G.2 Disaster Recovery — Recovery Time and Point Objectives

| Scenario | RTO (Recovery Time Objective) | RPO (Recovery Point Objective) | Procedure |
| --- | --- | --- | --- |
| Database corruption or accidental deletion | < 1 hour | < 24 hours (last nightly dump) or near-zero with provider point-in-time recovery | Restore from most recent provider snapshot or pg_dump. Point-in-time recovery if provider supports it (preferred — near-zero data loss). |
| File storage (S3) outage | < 30 minutes (provider-dependent, generally high availability) | Near-zero — S3 has 99.999999999% durability | Wait for provider recovery (S3-class storage rarely has extended outages). Cross-region replica as failover if using multi-region setup. |
| FastAPI application server crash | < 5 minutes | Zero — stateless application, no data loss | Auto-restart via process manager (systemd/supervisor in F2, container orchestration in F3). Health check triggers restart. |
| C++ engine binary crash mid-generation | < 1 minute for next request | Zero — job is atomic, failed job simply retried | FastAPI catches subprocess failure, marks Track A as failed, user can retry. No partial/corrupted state persists. |
| Complete server/infrastructure loss (worst case) | < 4 hours | < 24 hours | Full redeploy from Git + restore DB from latest backup + restore files from S3 (already redundant/multi-region). Infrastructure-as-code (F3+) makes redeployment fast. |
| College demo day — local machine failure | Immediate — have backup laptop ready | N/A — local SQLite demo data, low stakes | Maintain a synced backup laptop with identical local setup as contingency for demo day. |


## 16G.3 F2 vs F3 Backup Simplifications

| Aspect | F2 (college demo) | F3 (production) |
| --- | --- | --- |
| Database backup | Manual pg_dump before demo day, no automated schedule | Automated nightly + provider continuous snapshots |
| File backup | Local filesystem only — no redundancy | S3 with versioning and cross-region replication |
| Monitoring/alerting on backup failure | None — manual verification | Automated alert (Sentry/email) if nightly backup job fails |
| DR testing | Not performed — out of scope for demo | Quarterly DR drill — restore from backup to verify procedure works |


---

<!-- FILE 17: ArchAI_Ch22_35_Track_C_Interior.docx -->

# ArchAI_Ch22_35_Track_C_Interior.docx

**ArchAI**
**Chapter 22-35 — Track C: Interior Design Engine**
*10-step pipeline · Style DB · Furniture algo · Material library · Paint intelligence · Lighting · Kitchen · Bathroom · Dining · Tier 3 mood pipeline*

# Chapter 22 — Track C Overview and 10-Step Pipeline
Track C is the interior design engine. It takes the confirmed UPP and the Track A structural model as inputs and produces a complete interior design package: furniture layouts, colour palettes, material specifications, lighting plans, kitchen and bathroom drawings, and a BOQ for all interior works.
Track C is an add-on — not included in the Free or Basic plans. It unlocks at the Premium plan (Tier 1 and Tier 2) and PRO plan (Tier 3 with full Tier 3 Mood Pipeline). Track C runs after Track A is complete and does not block Track B.


| Property | Value |
| --- | --- |
| Input | Confirmed UPP + Track A room layout (RoomLayout struct) + Track A column grid |
| Output | Interior BOQ JSON + 6-12 interior drawings (SVG) + Track B report S6 advisory integration |
| Tiers | Tier 1 (Rs.1,499): furniture placement + basic material BOQ. Tier 2 (Rs.4,999): full professional design package. Tier 3 (Rs.7,999): adds Ollama mood-to-design concept board. |
| Execution time | Tier 1: 1-2 min. Tier 2: 3-5 min. Tier 3: adds 2-4 min for Ollama mood pipeline. |
| Engine | Python service (not C++). Uses Ollama for Tier 3 only. Steps 1-9 are deterministic algorithms. |
| Parallelism | Steps 1-5 are sequential. Steps 6-9 (room-specific designs) can run in parallel. |


## 22.1 10-Step Pipeline

| Step | Name | Input | Output | Tier |
| --- | --- | --- | --- | --- |
| C1 | Style profile extraction | UPP.interior (archetype, colour_temp, finish_quality, reference_description) | StyleProfile struct — 12 design parameters resolved from UPP inputs | All tiers |
| C2 | Colour palette generation | StyleProfile + UPP.plot.road_facing_direction + UPP.plot.city climate | ColourPalette struct — base colour, accent colours, LRV values per room | All tiers |
| C3 | Material selection | StyleProfile + ColourPalette + UPP.interior.finish_quality_tier + UPP.preferences.material_exclusions | MaterialSpec struct — flooring, wall finish, ceiling finish per room | All tiers |
| C4 | Furniture placement | RoomLayout + StyleProfile + UPP.rooms + UPP.lifestyle | FurniturePlan struct — furniture items with position, size, style per room | Tier 1+ |
| C5 | Lighting design | RoomLayout + FurniturePlan + StyleProfile + UPP.interior.false_ceiling_rooms | LightingPlan struct — fixture type, position, lux target per room | Tier 2+ |
| C6 | Kitchen detailed design | UPP.rooms.kitchen + RoomLayout.kitchen + MaterialSpec + StyleProfile | KitchenDesign struct — layout type, cabinet spec, countertop, appliance positions, 5 drawings | Tier 2+ |
| C7 | Bathroom detailed design | UPP.rooms.bathroom_count + RoomLayout.bathrooms + MaterialSpec | BathroomDesign struct per bathroom — fixture layout, tile spec, waterproofing spec | Tier 2+ |
| C8 | Dining area design | UPP.rooms + RoomLayout.dining + FurniturePlan | DiningDesign struct — table type, seating count, pendant light, table dimensions | Tier 1+ |
| C9 | Interior BOQ generation | All design structs + CountryStandards.interior_rates | interior_boq.json — item-wise quantities and rates for all interior works | All tiers |
| C10 | Drawing and output generation | All design structs | SVG drawings (room-wise) + material spec sheet PDF + interior BOQ PDF | Tier 1+ |



# Chapter 23 — Interior Style Database (Step C1)
The style database maps the user's free-text style description and extracted style signals to a concrete design direction. It drives every downstream decision in Track C — colour palette, material selection, furniture style, lighting mood, and kitchen/bathroom finish.

## 23.1 The 12 Style Archetypes

| Archetype code | Display name | Key characteristics | Typical Indian context |
| --- | --- | --- | --- |
| warm_contemporary | Warm Contemporary | Warm neutrals, wood accents, soft lighting, comfortable upholstery, natural textures | Most popular in Gujarat and Maharashtra — modern structure with traditional warmth |
| modern_minimal | Modern Minimal | White or light grey, clean lines, concealed storage, no ornamentation, industrial materials | Popular in urban apartments, young professionals, Bangalore/Mumbai aesthetic |
| indian_traditional | Indian Traditional | Rich jewel tones, carved wood, marble, brass, heavy drapes, ornate patterns | Traditional joint family homes, heritage-conscious families, Rajasthan/South India influence |
| scandinavian | Scandinavian | Light woods, white walls, functional minimalism, hygge comfort, natural light maximised | Growing preference in tier-1 cities, IKEA influence, eco-conscious buyers |
| indo_contemporary | Indo-Contemporary | Contemporary structure + ethnic accents: brass fixtures, hand-block print cushions, terracotta pots | The most common 'fusion' preference in Indian homes — modern layout with traditional decorative touches |
| rustic_modern | Rustic Modern | Exposed brick or stone, raw wood, industrial metal, earthy tones | Second homes, farmhouses, cafe-style apartments |
| colonial | Colonial | Teak furniture, rattan, ceiling fans as design elements, deep verandahs, botanical prints | Kerala, Goa, older bungalows, heritage revival |
| eclectic | Eclectic | Mix of styles, curated personal items, travel references, no single dominant style | Highly personal — difficult to design algorithmically. Tier 3 Ollama pipeline needed. |
| luxury_modern | Luxury Modern | Marble, gold accents, lacquered surfaces, high ceilings, dramatic lighting | Premium segment, 5-star hotel aesthetic, high-budget urban projects |
| budget_neutral | Budget Neutral | Clean, practical, no strong style direction. Maximise quality per rupee. | Default when user has no strong preference or tight budget |
| coastal | Coastal | Blues, whites, natural fibres, driftwood, sea glass tones | Goa, coastal Kerala, Mumbai sea-facing apartments |
| maximalist | Maximalist | Bold patterns, rich colours, layered textiles, full walls of art, collected objects | Niche — user must explicitly request. Tier 3 handles. |


## 23.2 Style Profile Extraction (Step C1 — algorithm)

| Step C1 — StyleProfile extraction from UPP.interior<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function extract_style_profile(upp_interior, climate_type) -> StyleProfile:<br>archetype = upp_interior.style_archetype or 'budget_neutral'<br>colour_temp = upp_interior.colour_temperature_preference or 'warm'<br>finish_tier = upp_interior.finish_quality_tier or 'mid_range'<br>nat_light = upp_interior.natural_light_priority or 3<br># Load archetype definition from style_archetypes DB table<br>arch_def = db.query(StyleArchetype).filter_by(code=archetype).one()<br># Climate adjustment — hot-dry (Ahmedabad) prefers higher LRV base<br>lrv_bonus = 5 if climate_type == 'hot_dry' else 0<br># Natural light priority adjusts LRV target<br>lrv_from_light = {1:40, 2:50, 3:55, 4:65, 5:72}[nat_light]<br># Merge: archetype base LRV + natural light LRV + climate bonus<br>base_lrv = max(arch_def.lrv_min, min(arch_def.lrv_max, lrv_from_light + lrv_bonus))<br>return StyleProfile(<br>archetype=archetype,<br>colour_temperature=colour_temp,<br>finish_tier=finish_tier,<br>base_lrv=base_lrv,<br>ornamentation=arch_def.ornamentation_level,<br>material_mood=arch_def.material_mood,<br>preferred_wood_tone=arch_def.wood_tone,<br>preferred_metal_finish=arch_def.metal_finish,<br>ceiling_treatment=arch_def.ceiling_treatment,<br>floor_pattern=arch_def.floor_pattern,<br>reference_raw=upp_interior.reference_description<br>) |
| --- |


## 23.3 Style Archetypes DB Table

| Field | Type | Description |
| --- | --- | --- |
| id | uuid PK |  |
| code | string UNIQUE | e.g. warm_contemporary |
| display_name | string | e.g. Warm Contemporary |
| lrv_min | integer | Minimum base LRV for this style (40-60 range) |
| lrv_max | integer | Maximum base LRV for this style (50-80 range) |
| ornamentation_level | enum | minimal \| moderate \| heavy \| eclectic |
| material_mood | enum | natural \| synthetic \| mixed \| premium \| rustic |
| wood_tone | enum | light \| medium \| dark \| none |
| metal_finish | enum | brass \| chrome \| matte_black \| bronze \| none |
| ceiling_treatment | enum | plain \| cove_lighting \| false_ceiling \| exposed \| ornate |
| floor_pattern | enum | large_format \| small_tile \| herringbone \| plain \| patterned |
| colour_keywords | text[] | Array of colour words associated with this style |
| material_keywords | text[] | Array of material words associated with this style |
| is_tier3_only | boolean | True for eclectic and maximalist — require Ollama mood pipeline |



# Chapter 26 — Paint Colour Intelligence (Step C2)
The colour palette generation algorithm produces a complete room-by-room colour specification based on the style profile, climate type, plot orientation, and natural light priority. It uses the LRV (Light Reflectance Value) system to ensure colours work in the actual light conditions of the specific home.

## 26.1 LRV — Light Reflectance Value
LRV is a measure of how much light a paint colour reflects, on a scale from 0 (pure black, reflects nothing) to 100 (pure white, reflects everything). LRV is the most reliable way to ensure a colour will feel right in a specific room — more reliable than shade names or RAL codes.


| LRV range | Perception | Best use in Indian homes | Ahmedabad climate note |
| --- | --- | --- | --- |
| 85-100 | Very bright, almost white | North-facing rooms that need to feel bright. Children's rooms. | Good for north/east rooms. Avoid south/west — too glaring with direct sun. |
| 70-85 | Bright and airy | Living rooms wanting an open feel. Bedrooms wanting brightness. | Works well throughout Ahmedabad. Add warm undertone to avoid clinical coldness. |
| 55-70 | Medium — comfortable and balanced | Most bedrooms, dining rooms, kitchens. The safe zone for most rooms. | The most versatile range for Ahmedabad. Warm medium tones look beautiful in golden evening light. |
| 40-55 | Warm and enveloping | Cosy bedrooms, pooja rooms, study rooms wanting focus. Feature walls. | Works well in south/west facing rooms where you want to embrace the warmth rather than fight it. |
| 20-40 | Deep and dramatic | Feature wall only. Master bedroom accent. TV wall. | Use sparingly. Ahmedabad's strong light can make deep colours look muddy in daytime. |
| 0-20 | Very dark | Avoid as wall colour in Indian residential. | Too dark for any room in Ahmedabad's bright climate. |


## 26.2 Colour Palette Generation Algorithm

| Step C2 — ColourPalette generation<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function generate_colour_palette(<br>style_profile: StyleProfile,<br>road_facing: str,<br>climate: str,<br>room_layout: RoomLayout<br>) -> ColourPalette:<br># Base LRV from style profile (already climate-adjusted in C1)<br>base_lrv = style_profile.base_lrv<br># Orientation warmth adjustment<br># South and west facing rooms get warmer undertone (fights harsh light)<br># North and east facing rooms can be cooler (gentle light, no adjustment needed)<br>warmth_adjust = {<br>'north': +0,   # Neutral — whatever the style calls for<br>'east':  +2,   # Slight warmth — morning sun is golden<br>'south': +5,   # Warmer undertone to balance bright harsh south light<br>'west':  +8    # Most warmth — afternoon sun is intense<br>}[road_facing]<br>palette = ColourPalette()<br># Room-by-room LRV and undertone assignment<br>for room in room_layout.all_rooms:<br>room_lrv = base_lrv<br># Bedroom: slightly lower LRV than living for cosiness<br>if room.type in ['master_bedroom', 'bedroom']:<br>room_lrv = max(base_lrv - 5, 50)<br># Pooja room: warmer and slightly deeper<br>elif room.type == 'pooja_room':<br>room_lrv = max(base_lrv - 10, 45)<br># Kitchen: higher LRV for practical brightness<br>elif room.type == 'kitchen':<br>room_lrv = min(base_lrv + 5, 80)<br># Bathroom: high LRV — practical, clean look<br>elif room.type == 'bathroom':<br>room_lrv = 75<br># Utility: functional — LRV 65+<br>elif room.type in ['utility', 'store']:<br>room_lrv = 70<br># Select base colour from archetype palette at target LRV<br>base_colour = select_colour(<br>colour_temperature=style_profile.colour_temperature,<br>target_lrv=room_lrv,<br>warmth_adjust=warmth_adjust,<br>archetype=style_profile.archetype<br>)<br># Select accent colour (feature wall) for key rooms<br>accent_colour = None<br>if room.type in ['living_room', 'master_bedroom', 'study']:<br>accent_colour = select_accent(<br>base=base_colour,<br>style=style_profile.archetype,<br>rule='complementary'  # or 'analogous' or 'triadic'<br>)<br>palette.add_room(<br>room_id=room.id,<br>base_colour=base_colour,<br>accent_colour=accent_colour,<br>base_lrv=room_lrv,<br>paint_finish=get_finish_for_room(room.type)<br>)<br>return palette |
| --- |


## 26.3 Paint Finish Selection by Room

| Room type | Recommended finish | IS/paint standard | Reason |
| --- | --- | --- | --- |
| Living room / dining | Sheen or soft gloss (OBD) | IS 15489 | Wipeable, reflects light well, looks rich |
| Bedrooms | Matte or eggshell | IS 15489 | No glare, cosy feel, hides minor wall imperfections |
| Kitchen | Semi-gloss or gloss | IS 15489 | Grease-wipeable, moisture resistant |
| Bathrooms | Semi-gloss (exterior grade inside) | IS 15489 | Full moisture resistance |
| Pooja room | Matte or satin | IS 15489 | Soft, sacred feel. Avoid high gloss in pooja rooms. |
| Children's room | Washable matte | IS 15489 | Scrubbable for crayon marks etc. |
| Study | Matte or eggshell | IS 15489 | Non-reflective — reduces screen glare |
| Utility / store | Acrylic emulsion standard | IS 15489 | No special finish needed — practical |
| Exterior walls | Weathershield / elastomeric | IS 15489 | Waterproof, anti-algae, UV resistant |
| Ceiling (all rooms) | Flat white ceiling paint, LRV 90+ | IS 15489 | Maximum light bounce. Always high-LRV. |


## 26.4 Delta-E Cross-Brand Colour Matching
ArchAI stores its colour palette as LRV values and approximate RGB coordinates. When recommending a specific paint brand and shade, the system uses Delta-E (colour difference) matching to find the closest available shade in the CountryStandards.paint_catalogue table.


| Step | Process |
| --- | --- |
| 1. Palette generated | Algorithm produces target RGB for each room. e.g. Base colour: warm off-white, target RGB (245, 238, 225), LRV 82. |
| 2. Catalogue lookup | Query paint_catalogue WHERE brand IN (user preferred brands or all) AND delta_e(target_rgb, shade_rgb) < 12 |
| 3. Delta-E threshold | Delta-E < 8 = visually identical. Delta-E 8-12 = acceptable match. Delta-E > 12 = too different — skip. |
| 4. Best match selected | Lowest Delta-E match per brand returned. Multiple brand options shown to user. |
| 5. Recommendation output | e.g. Asian Paints — Cashmere (code: 7721) or Dulux — Natural White (code: NW01). With LRV shown. |
| 6. Update cadence | Paint catalogue updated quarterly from supplier catalogues. Delta-E recalculated on new shade additions. |



# Chapter 24 — Furniture Placement Algorithm (Step C4)
The furniture placement algorithm assigns furniture items to each room, determines their positions within the column grid, and validates traffic flow and clearance rules. It produces a furniture plan that is both aesthetically pleasing and functionally correct.

## 24.1 8-Step Furniture Placement Process

| Step | Action | Rules applied |
| --- | --- | --- |
| F1 | Determine furniture set for each room | From UPP.rooms, lifestyle, and style archetype: select which pieces belong in each room (sofa, coffee table, TV unit, dining table, wardrobe, bed etc.) |
| F2 | Establish focal point | Each room has one focal point: TV wall in living room, window in bedroom, hob in kitchen. All furniture orients toward or away from focal point. |
| F3 | Place primary furniture first | Largest piece in each room placed first — sofa in living, bed in bedroom, dining table in dining. Must clear 750mm minimum on all sides. |
| F4 | Place secondary furniture | Supporting pieces placed relative to primary — coffee table, side tables, armchairs, bedside tables. Must clear 450mm minimum between pieces. |
| F5 | Traffic flow validation | Main circulation paths (entry to seating, entry to kitchen) must be 900mm+ clear. Secondary paths 750mm+ clear. |
| F6 | Door and window clearance | No furniture within 300mm of a door swing arc. No furniture blocking windows (600mm clearance from window to furniture face). |
| F7 | Appliance and outlet alignment | Furniture positions adjusted so TV unit is at outlet cluster, bed headboard is at bedside light point, sofa is within reach of AC remote direction. |
| F8 | Style alignment scoring | Each arrangement scored for style alignment (symmetrical = more formal/traditional, asymmetrical = more contemporary). Highest-scoring valid arrangement selected. |


## 24.2 Furniture Sets by Room and Style

| Room | Minimal style furniture set | Mid-range style furniture set | Traditional style furniture set |
| --- | --- | --- | --- |
| Living room | 3-seater sofa, coffee table, TV unit | 3-seater + 2 armchairs, coffee table, TV unit, side table, floor lamp | 3+2+1 sofa set, centre table, TV cabinet with display shelves, console, carpet |
| Master bedroom | King bed, 2 bedside tables, wardrobe (2-door) | King bed, 2 bedside tables, 4-door wardrobe, dressing table/mirror, bench | King bed, 2 bedside tables, 6-door wardrobe, dressing table, armchair, carpet |
| Bedroom 2/3 | Queen/double bed, 1-2 bedside tables, wardrobe | Same + study table and chair (if children's room) | Same + study table, bookshelf |
| Dining area | 4-seater dining table | 6-seater dining table, buffet/sideboard | 8-seater dining table, china cabinet, buffet, bar unit if lifestyle.entertaining_frequency = regularly |
| Study | Study desk, ergonomic chair, bookshelf | Same + additional storage, guest daybed if room allows | Same + executive desk, leather chair, full bookwall |
| Kitchen | Essential appliances only (fridge, microwave positions) | Same + dishwasher position, island if open plan | Same + wine cooler, coffee station |


## 24.3 Clearance Rules

| Clearance type | Minimum | Preferred | IS / NBC reference |
| --- | --- | --- | --- |
| Main traffic path (room entry to seating) | 900mm | 1,200mm | NBC Part 4 corridor width adapted for interior |
| Between sofa and coffee table | 350mm | 400-450mm | Standard ergonomic guideline |
| Between coffee table and TV unit | 2,000mm | 2,400-3,600mm | Optimal TV viewing distance: 1.5-3× screen diagonal |
| Bed to wardrobe (access side) | 750mm | 900mm | Wardrobe door swing + standing clearance |
| Bed to bedroom door | 750mm | 900mm | Emergency egress clearance |
| Dining chair pulled out clearance | 750mm from table edge | 900mm | Seated + standing from table |
| Kitchen work aisle (one person) | 900mm | 1,050mm | IS 7538 kitchen planning standard |
| Kitchen work aisle (two people) | 1,200mm | 1,350mm | IS 7538 |
| Door swing clearance zone | Full swing arc + 300mm | Full swing arc + 450mm | NBC Part 4 |
| Window clearance (furniture face) | 600mm from window face | 750-900mm | Light and ventilation access |



# Chapter 25 — Material Library Database Schema
The material library is the product catalogue that drives all material recommendations in Track C. It contains every material that ArchAI can specify — flooring, wall finishes, ceiling finishes, kitchen materials, bathroom materials, door and window materials, and exterior finishes — with pricing, availability, compatibility, and sustainability metadata.

## 25.1 Material Categories and Table Map

| Category | Table name | Key fields | Row count (seed data) |
| --- | --- | --- | --- |
| Flooring | materials_flooring | type, sub_type, brand, colour_family, lrv_approx, price_sqft_min, price_sqft_max, climate_suitability, maintenance_level | 200+ tiles, 50+ marble types, 30+ wood options |
| Wall paint | materials_paint | brand, shade_name, shade_code, rgb_r, rgb_g, rgb_b, lrv, finish_type, price_litre, coverage_sqm_per_litre | 5,000+ shades across Asian Paints, Dulux, Berger, Nerolac |
| Wall texture | materials_texture | type, finish_name, style_suitability[], application_method, price_sqft | 25 texture types |
| Kitchen countertop | materials_countertop | type, sub_type, brand, colour_family, heat_resistance, stain_resistance, price_sqft, maintenance_level | 50+ options |
| Kitchen cabinet | materials_cabinet | finish_type, brand, colour_family, price_sqft_installed, durability_years | 30+ finish options |
| Bathroom fitting | materials_bathroom | type, brand, model, material, price_inr, water_rating, style_suitability[] | 200+ fittings across Jaquar, Hindware, Grohe, American Standard |
| Door material | materials_door | type, species_or_material, finish, fire_rated, price_range_inr, maintenance_level | 40+ door types |
| Window frame | materials_window | type, brand, colour_options, u_value, price_sqft, climate_suitability | 20+ window frame options |
| Exterior cladding | materials_exterior | type, brand, colour_family, durability_years, price_sqft, maintenance_level | 30+ exterior options |
| Supplier | suppliers | name, city, category[], contact, catalogue_last_updated, catalogue_file_path | 50+ suppliers in seed data |
| Supplier pricing | supplier_pricing | supplier_id, material_id, price_sqft_or_unit, valid_from, valid_to | Updated quarterly via supplier email system |
| Material compatibility | material_compatibility | material_a_id, material_b_id, compatibility_score, notes | Compatibility matrix for style + room combinations |


## 25.2 Material Selection Algorithm

| Step C3 — MaterialSpec selection from style profile and finish tier<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function select_materials(<br>style_profile: StyleProfile,<br>colour_palette: ColourPalette,<br>finish_tier: str,  # basic \| mid_range \| premium \| luxury<br>material_exclusions: list,<br>climate_type: str,<br>room_type: str<br>) -> RoomMaterialSpec:<br># 1. Get price range for finish tier<br>price_ranges = {<br>'basic':     {'floor_sqft': (30, 80),   'paint_litre': (200, 350)},<br>'mid_range': {'floor_sqft': (80, 200),  'paint_litre': (350, 600)},<br>'premium':   {'floor_sqft': (200, 500), 'paint_litre': (600, 1200)},<br>'luxury':    {'floor_sqft': (500, 2000),'paint_litre': (1200, 5000)},<br>}[finish_tier]<br># 2. Filter flooring by price range, climate suitability, and exclusions<br>flooring_options = db.query(MaterialsFlooring).filter(<br>MaterialsFlooring.price_sqft_min >= price_ranges['floor_sqft'][0],<br>MaterialsFlooring.price_sqft_max <= price_ranges['floor_sqft'][1],<br>MaterialsFlooring.climate_suitability.contains(climate_type),<br>~MaterialsFlooring.material_type.in_(material_exclusions)<br>).all()<br># 3. Score each option against style archetype<br>scored = []<br>for option in flooring_options:<br>score = compute_style_compatibility(<br>material=option,<br>archetype=style_profile.archetype,<br>colour_temp=style_profile.colour_temperature,<br>room_type=room_type<br>)<br>scored.append((score, option))<br># 4. Select top-scoring option<br>scored.sort(key=lambda x: x[0], reverse=True)<br>best_flooring = scored[0][1] if scored else get_default_flooring(finish_tier)<br># 5. Get wall paint from colour palette<br>room_colour = colour_palette.get_room(room_type)<br>wall_paint = match_paint_to_colour(<br>target_rgb=room_colour.base_rgb,<br>target_lrv=room_colour.base_lrv,<br>finish=room_colour.paint_finish<br>)<br>return RoomMaterialSpec(<br>room_type=room_type,<br>flooring=best_flooring,<br>wall_paint=wall_paint,<br>ceiling_paint=get_ceiling_white(),  # Always high-LRV white<br>skirting=get_skirting(best_flooring, style_profile),<br>) |
| --- |



# Chapters 29-30 — Lighting Design (Step C5)
The lighting design algorithm produces a complete room-by-room lighting specification — fixture types, positions, lux targets, and circuit groupings. It follows IS 3646 (Code of practice for interior illumination) and uses the Zonal Cavity Method for lux calculations.

## 29.1 IS 3646 Lux Targets

| Space | IS 3646 minimum lux | ArchAI target lux | Fixture recommendation |
| --- | --- | --- | --- |
| Living room — general | 100 lux | 150-200 lux | Ceiling fan light + 2 floor/table lamps + cove LED strip if false ceiling |
| Living room — task (reading) | 300 lux | 400 lux | Adjustable floor lamp or reading wall light near seating |
| Dining room | 200 lux | 300 lux | Pendant light centred over table. 300mm below ceiling minimum. |
| Bedroom — general | 100 lux | 120-150 lux | Ceiling fan light + bedside reading lights (each side) |
| Bedroom — reading | 300 lux | 400 lux | Bedside wall sconce or adjustable table lamp |
| Kitchen — general | 200 lux | 300 lux | Ceiling LED panel or downlights |
| Kitchen — counter (task) | 500 lux | 600 lux | Under-cabinet LED strip lights over all work counters |
| Bathroom — general | 150 lux | 200 lux | Ceiling downlight or panel light |
| Bathroom — mirror (task) | 300 lux | 400 lux | Mirror light or side vanity lights at face height (1.5m) |
| Study / home office | 300 lux | 500 lux | Ceiling panel + desk lamp. Avoid shadows on work surface. |
| Staircase | 100 lux | 150 lux | Wall lights at every 3rd step or LED strip under handrail |
| Pooja room | 100 lux | 150 lux + accent | Warm white general + small spotlights on idol/mandir |
| Corridor | 50 lux | 80 lux | Wall lights or ceiling downlights at 2m intervals |


## 29.2 Zonal Cavity Method — Lux Calculation

| Zonal Cavity Method — simplified for residential (IS 3646)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function calculate_required_lumens(<br>room_length_m: float,<br>room_width_m: float,<br>ceiling_height_m: float,<br>target_lux: int,<br>room_reflectance: str  # 'high' \| 'medium' \| 'low'<br>) -> int:<br># Room area<br>area_sqm = room_length_m * room_width_m<br># Room Index (RI) = L*W / (Hm * (L+W))<br># Hm = mounting height = ceiling height - 0.85m (work plane height)<br>hm = ceiling_height_m - 0.85<br>room_index = (room_length_m * room_width_m) / (hm * (room_length_m + room_width_m))<br># Coefficient of Utilisation (CU) from lookup table (IS 3646 Table 1)<br># Simplified: CU = 0.4 to 0.6 for residential with medium reflectance<br>cu_table = {<br>'high': min(0.6, 0.35 + room_index * 0.1),<br>'medium': min(0.5, 0.28 + room_index * 0.08),<br>'low': min(0.4, 0.22 + room_index * 0.06),<br>}<br>cu = cu_table[room_reflectance]<br># Maintenance Factor (MF) = 0.8 for residential (clean environment)<br>mf = 0.8<br># Required lumens total = (Target lux × Area) / (CU × MF)<br>required_lumens = (target_lux * area_sqm) / (cu * mf)<br>return int(required_lumens)<br># Example: 4.5m × 4.5m living room, 3m ceiling, target 200 lux<br># required_lumens = (200 × 20.25) / (0.45 × 0.8) = 11,250 lumens<br># At 2,000 lumens per ceiling fan light unit + 2 floor lamps at 800 each:<br># 2000 + 1600 = 3600 from main lights + cove LED strip ~2000 = 5600 lux<br># Supplemented by table lamps when reading (add 400 lux at task point) |
| --- |


## 29.3 Fixture Type Catalogue (18 types)

| Fixture code | Type | Typical wattage | Colour temp | Best use |
| --- | --- | --- | --- | --- |
| FX01 | Ceiling fan light (batten) | 15-20W LED | 3000K warm | Default general light for all rooms |
| FX02 | Recessed downlight | 7-12W LED | 3000K or 4000K | False ceiling rooms — general light |
| FX03 | Cove/strip LED | 8-12W per metre | 3000K warm | False ceiling cove — accent and mood |
| FX04 | Pendant light — single | 40-60W equiv | 2700-3000K | Dining table centrepiece |
| FX05 | Pendant light — cluster | 3×15W LED | 2700K | Living room focal point, over island |
| FX06 | Track light | 10-15W per head | 3000K or 4000K | Artwork, accent, kitchen counter from above |
| FX07 | Wall sconce | 8-12W LED | 2700K warm | Bedside reading, staircase, entrance |
| FX08 | Under-cabinet LED strip | 5-8W per metre | 4000K cool white | Kitchen counter task lighting |
| FX09 | Vanity mirror light | 10-20W LED | 4000K neutral | Bathroom mirror. Side mounting preferred. |
| FX10 | Desk lamp (provision) | 10-15W LED | 4000K cool | Study — not specified, outlet provision only |
| FX11 | Floor lamp (provision) | 40-60W equiv | 2700K | Living room reading — not specified |
| FX12 | Spotlights — directional | 10-15W LED | 3000K | Pooja room idol, display shelves |
| FX13 | Staircase step light | 2-3W LED | 3000K | LED in riser or wall-mounted at step |
| FX14 | Outdoor wall light | 10-15W LED | 3000K or 4000K | Entrance gate, porch, compound wall |
| FX15 | Garden path light | 5-8W LED solar | 3000K | Garden path, driveway (solar preferred) |
| FX16 | Sensor light — motion | 10-15W LED | 4000K | Parking area, utility entrance, back yard |
| FX17 | Emergency light | 8W LED + battery | Cool white | Required above every exit door per NBC |
| FX18 | Night light / plug-in | 1-2W LED | 2700K | Child's bedroom, elderly bedroom, corridor |



# Chapter 31 — Kitchen Design Algorithm (Step C6)

## 31.1 Kitchen Layout Types

| Layout | Shape | Min kitchen area | Best for | Limitation |
| --- | --- | --- | --- | --- |
| Straight (single wall) | I | 4.5 sqm | Small kitchens, studio homes, open plan | Limited counter and storage. Work triangle impossible. |
| L-shaped | L | 6.0 sqm | Most Indian homes — practical and efficient | Corner cabinet is awkward without a carousel/magic corner unit. |
| U-shaped | U | 8.0 sqm | Serious cooking households, 2 cooks | Needs minimum 1.2m between parallel counters. |
| Parallel (galley) | II | 7.0 sqm | Narrow long kitchens, efficient workflow | Needs 1.2m+ between counter faces. Difficult for 2 people. |
| Island | L or U + island | 14.0 sqm minimum | Open plan homes, large kitchens, social cooking | Island needs 900mm circulation on all 4 sides. |
| Peninsula | L + peninsula | 11.0 sqm minimum | Semi-open kitchens, breakfast bar integration | Peninsula joins the L — 3 sides accessible, 1 side fixed. |


## 31.2 Kitchen Work Triangle
The kitchen work triangle (Herd-Sink-Refrigerator triangle) is the fundamental ergonomic principle of kitchen design. The total distance of the three sides of the triangle should be between 4.0m and 7.9m for optimal efficiency.


| Rule | Value | Notes |
| --- | --- | --- |
| Herd to Sink distance | 1.2m minimum, 2.7m maximum | Most common Indian setup: hob and sink on adjacent counter legs |
| Sink to Refrigerator distance | 1.2m minimum, 2.7m maximum | Refrigerator should be accessible from both prep and cooking areas |
| Refrigerator to Herd distance | 1.2m minimum, 2.7m maximum | Keeps heat source away from refrigerator compressor (efficiency) |
| Total triangle perimeter | 4.0m minimum, 7.9m maximum | IS 7538 — Code of practice for kitchen planning |
| No major traffic path through triangle | — | Main circulation path should not cut through the triangle |
| Hob not under window | — | Curtains and cross-ventilation create fire risk near open flame |
| Hob not in corner | 300mm minimum from corner | Prevents pot handle hitting side wall |
| Sink near window | Preferred — not mandatory | Natural light at sink is practical and pleasant |


## 31.3 Kitchen Drawings (5 types)

| Drawing code | Drawing name | Scale | Contents |
| --- | --- | --- | --- |
| KIT_PLAN | Kitchen Floor Plan | 1:20 | All cabinets in plan view, appliance positions, work triangle, dimensions, counter depths |
| KIT_ELEV_A | Kitchen Elevation A (hob wall) | 1:20 | Cabinet heights, hob position, chimney, overhead cabinets, tile area |
| KIT_ELEV_B | Kitchen Elevation B (sink wall) | 1:20 | Sink position, overhead cabinets, window if any, tile area |
| KIT_SECT | Kitchen Section | 1:20 | Counter heights (standard 850mm), cabinet depths (600mm base, 300mm wall), ceiling height |
| KIT_SCHED | Kitchen Schedule | NTS | Cabinet schedule — type, size, hardware, finish for every cabinet unit |


## 31.4 Standard Kitchen Dimensions

| Element | Standard dimension | Indian context note |
| --- | --- | --- |
| Base cabinet height | 850mm from floor to counter | Standard for users 160-175cm tall. Adjustable if specifically requested. |
| Base cabinet depth | 600mm | Standard — deep enough for most appliances under counter. |
| Wall cabinet height | 600-720mm | Standard wall cabinet. Goes to ceiling where possible to maximise storage. |
| Wall cabinet bottom | 450mm above counter (1,300mm from floor) | Standard clearance for working between counter and overhead cabinet. |
| Chimney height above hob | 650-750mm | Chimney manufacturer recommendation for most Indian chimneys. |
| Slab thickness | 20-25mm for granite/quartz | Standard. 40mm for double waterfall edge in premium kitchens. |
| Kitchen ceiling height | 2,400-2,700mm minimum | Standard room height. False ceiling to 2,400mm where applicable. |
| Plinth / kick board | 100-150mm | Reduces visible dirt under cabinets. Standard in all Indian modular kitchens. |



# Chapter 32 — Bathroom Design Rules (Step C7)

## 32.1 Bathroom Types

| Type | Minimum area | Fixtures included | Notes |
| --- | --- | --- | --- |
| Full bathroom (attached master) | 3.5 sqm | WC + washbasin + shower enclosure + mirror | Optimal 4.5-5.0 sqm. Privacy — directly off master bedroom. |
| Full bathroom (common) | 3.0 sqm | WC + washbasin + shower enclosure or bathtub + mirror | Shared by 2+ bedrooms. Position between bedroom cluster. |
| Guest WC (powder room) | 1.5 sqm | WC + washbasin + mirror | Near main entrance. No shower. Guests only. |
| Utility bathroom | 2.0 sqm | WC + washbasin (no shower) | For domestic help access near utility room. |
| Half bathroom (limited space) | 2.4 sqm | WC + small washbasin + no shower | Used when space is very constrained. |
| Premium bathroom with bathtub | 6.0 sqm minimum | WC + washbasin + shower enclosure + freestanding bathtub | Budget: Rs. 2-5L for fitting. Only if space and budget allow. |
| Children's bathroom | 3.0 sqm | WC + washbasin + shower. Anti-slip mandatory. | Non-slip floor tile (R10 minimum). Grab bar if children < 5 years. |
| Elderly-accessible bathroom | 3.5 sqm minimum | WC + washbasin + shower with fold-down seat. Grab bars mandatory. | Grab bar at WC, shower, and entry. No raised threshold. 900mm clear approach to WC. |


## 32.2 Bathroom Planning Rules

| Rule | Dimension | Standard / basis |
| --- | --- | --- |
| WC minimum clearance (front) | 600mm from front of bowl to facing wall | IS 2065 sanitary fitting clearances |
| WC side clearance | 200mm each side to wall or obstruction | IS 2065 |
| Washbasin front clearance | 600mm | IS 2065 — room to stand and use basin |
| Shower enclosure minimum | 900mm × 900mm internal clear | IS 2065 — smaller feels claustrophobic |
| Shower enclosure preferred | 1,200mm × 900mm or 900mm × 900mm | More comfortable for Indian users |
| Bathtub standard | 1,700mm × 750mm | Standard drop-in or freestanding bathtub |
| Mirror height | Bottom at 1,000mm from floor, top at 1,900mm | Usable for users 150-190cm tall |
| Towel bar height | 1,400mm from floor (standard), 900mm (children) | Ergonomic standard |
| Soap niche | In shower wall. 300mm × 200mm × 100mm deep. | Built into tile work — no adhesive-mounted soap dishes |
| Exhaust fan | Mandatory in all enclosed bathrooms. Min 10 air changes per hour. | NBC Part 8 — ventilation requirements |
| Waterproofing height | Floor + walls to 300mm above shower tray. Shower wall to ceiling. | IS 3414 — waterproofing specification |
| Anti-slip floor tile | R10 minimum. R11 for wet shower floor. | DIN 51130 wet room standard. Mandatory in bathrooms. |



# Chapter 33 — Dining Table Design (Step C8)


| Type | Dimensions | Seating | Space needed | IS / standard |
| --- | --- | --- | --- | --- |
| Fixed 4-seater | 1,200mm × 750mm | 4 | 3,600mm × 3,300mm minimum room zone | Standard for 2BHK families |
| Fixed 6-seater | 1,800mm × 900mm | 6 | 4,200mm × 3,600mm minimum | Most common in 3BHK homes |
| Fixed 8-seater | 2,400mm × 1,000mm | 8 | 4,800mm × 3,800mm minimum | For regularly entertaining families |
| Extendable (4-to-6) | 1,200mm extended to 1,800mm × 750mm | 4 to 6 | As per 6-seater when extended | Best for families that host occasionally |
| Extendable (6-to-8) | 1,800mm extended to 2,400mm × 900mm | 6 to 8 | As per 8-seater when extended | For larger families |
| Murphy table (fold-down) | 600mm depth when folded, 900-1,200mm when open | 2 to 4 | Minimal — wall-mounted | Small apartments, dining niche, second home |
| Round table (4-seater) | 1,050mm diameter | 4 | 3,300mm × 3,300mm minimum | Better for small square dining areas |
| Round table (6-seater) | 1,350mm diameter | 6 | 4,000mm × 4,000mm minimum | Good conversation table for social families |


**Murphy table bolt specification (IS 7742):**

| Murphy table wall mounting: M8 Grade 8.8 chemical anchor bolts into RCC wall.<br>Spacing: 4 anchors per table bracket, 200mm centre-to-centre.<br>Embedment depth: 80mm minimum into RCC slab or beam.<br>Safe working load per anchor: 2.5 kN (IS 7742 calculation verified).<br>For brick/AAC block walls: through-bolt with plate washer on opposite side.<br>Do NOT use standard plastic rawl plugs for Murphy table mounting — insufficient shear capacity. |
| --- |



# Chapter 35 — Tier 3 Mood-to-Design Pipeline
The Tier 3 pipeline is ArchAI's highest-touch interior design output. It uses three sequential Ollama calls to transform the user's free-text mood description and reference images (described in text) into a full interior concept — a detailed design narrative, a visual concept description, and a curated material palette — all personalised to the specific home and family.

## 35.1 Three-Call Pipeline

| Call | Name | Input | Output | Temperature |
| --- | --- | --- | --- | --- |
| T3-1 | Mood signal extraction | UPP.interior.style_description_raw + reference_description + all Block D answers | MoodSignals struct: 8 design dimensions extracted (scale 1-10 each): warmth, openness, ornamentation, natural_materials, colour_saturation, light_drama, cultural_references, modernity | 0.1 — near-deterministic extraction |
| T3-2 | Concept narrative | MoodSignals + StyleProfile + RoomLayout + family details + city | A 400-600 word interior design concept narrative in the user's language. Describes the overall vision, key design moves, material direction, and how the home will feel. | 0.5 — creative prose |
| T3-3 | Room-by-room mood direction | MoodSignals + Concept narrative + each room's dimensions and orientation | A 100-150 word description for each key room (living, master bedroom, kitchen): specific colour, texture, light, and furniture direction for that room. | 0.4 — specific and practical |


## 35.2 Tier 3 Ollama Prompts

| T3-1 — Mood signal extraction prompt<br>──────────────────────────────────────────────────────────────────────────────────────────<br>SYSTEM: You are an interior design analyst. Extract design dimension scores from<br>the user's mood description. Return only JSON. No prose.<br>TASK: Analyse the following mood description and reference notes.<br>Score each dimension on a scale of 1-10:<br>warmth: 1=very cool/clinical, 10=very warm/cosy<br>openness: 1=intimate/enclosed, 10=open/airy<br>ornamentation: 1=pure minimal, 10=maximally ornate<br>natural_materials: 1=all synthetic, 10=all natural<br>colour_saturation: 1=all neutrals/greys, 10=bold saturated colours<br>light_drama: 1=even/flat lighting, 10=dramatic/moody lighting<br>cultural_references: 1=no Indian references, 10=strongly Indian traditional<br>modernity: 1=traditional/heritage, 10=cutting-edge contemporary<br>OUTPUT FORMAT:<br>{<br>'warmth': int,<br>'openness': int,<br>'ornamentation': int,<br>'natural_materials': int,<br>'colour_saturation': int,<br>'light_drama': int,<br>'cultural_references': int,<br>'modernity': int,<br>'key_words_extracted': ['word1', 'word2', ...],<br>'confidence': 'HIGH' \| 'MED' \| 'LOW'<br>}<br>MOOD DESCRIPTION: {upp.interior.style_description_raw}<br>REFERENCE NOTES: {upp.interior.reference_description} |
| --- |



| T3-2 — Interior concept narrative prompt<br>──────────────────────────────────────────────────────────────────────────────────────────<br>SYSTEM: You are a senior interior designer writing a design concept for a client.<br>Write in {language}. Plain paragraphs only — no bullet points, no headers.<br>Be specific to this family and home — never generic.<br>CLIENT: {name}, family of {total_occupants} in {city}<br>HOME: {bhk_label} {floor_count_label}, {plot_area} sqm plot, {road_facing}-facing<br>DESIGN DIMENSIONS: {mood_signals_json}<br>STYLE ARCHETYPE: {style_archetype}<br>FINISH TIER: {finish_quality_tier}<br>Write a 400-600 word interior design concept narrative that:<br>- Opens by naming the design direction (give it a poetic concept name — e.g. 'Warm Earth Modern')<br>- Describes the overall vision in sensory language (what you see, feel, smell when you enter)<br>- Explains the key design moves for this specific family<br>- Names the material palette direction (wood tones, stone types, fabric mood)<br>- Describes the colour journey through the home<br>- Describes the lighting approach<br>- Closes with how this design will serve this family's specific lifestyle<br>This is a professional design document — not a chatbot response.<br>Write with confidence. No hedging. No 'you might want to consider'. |
| --- |



| T3-3 — Room-by-room mood direction prompt<br>──────────────────────────────────────────────────────────────────────────────────────────<br>SYSTEM: You are a senior interior designer writing room directions for a project.<br>Each room direction is 100-150 words. Be specific — name actual materials and colours.<br>CONCEPT: {concept_narrative_summary}  (first 100 words of T3-2 output)<br>MOOD SIGNALS: {mood_signals_json}<br>STYLE: {style_archetype}<br>FINISH TIER: {finish_quality_tier}<br>Write design directions for: {room_list}<br>For EACH room, write 100-150 words covering:<br>- One opening sentence naming the mood for this room<br>- Wall colour: specific shade direction (not a paint code — describe the colour)<br>- Flooring: material and pattern direction<br>- Key furniture: 2-3 key pieces and their character<br>- Lighting: quality of light and key fixture type<br>- One detail element that makes this room feel special<br>OUTPUT: JSON object with room_type as key and direction text as value. |
| --- |


## 35.3 Online/Offline/Light/Fallback Mode Handling

| Mode | Condition | Tier 3 behaviour |
| --- | --- | --- |
| Online (server GPU) | Server-side Ollama with GPU — production | All 3 calls run at full quality. T3-2 and T3-3 use Llama 3 70B if available for better prose quality. |
| Local (8B model) | User device or server with llama3:8b | All 3 calls run but may be slower (2-5 min per call without GPU). Quality slightly lower than 70B. |
| Light (Phi-3 Mini) | 4-8GB RAM device with phi3:mini | T3-1 runs (extraction — small model handles well). T3-2 and T3-3 fall back to templated narrative with style archetype description. Not full Tier 3 — flagged in output. |
| Fallback (no Ollama) | No Ollama available | Tier 3 is unavailable. User shown: 'The mood-to-design feature requires an internet connection. Your interior design is being generated from your stated preferences instead.' Tier 2 output used. |



# Chapter 22-35 Build Phase Summary

| Phase | Track C scope | What is live | What is mocked |
| --- | --- | --- | --- |
| F2 (college demo) | Style profile + basic colour + material spec + furniture plan (Tier 1 only) | C1 style extraction (algorithm, no Ollama). C2 colour palette (algorithm). C3 material selection (algorithm). C4 furniture placement (algorithm). C9 interior BOQ (basic). PDF output. | C5 lighting (static defaults). C6 kitchen (no detailed drawing). C7 bathroom (no detailed drawing). C8 dining (algorithm). Tier 3 (not in F2). Interior DB tables seeded with minimal data for demo. |
| F3 | Full Tier 1 and Tier 2 | All 10 steps live. Kitchen and bathroom detailed drawings. Full material library (200+ flooring options, 5,000+ paint shades). Full lighting design algorithm. | Tier 3 (F4). |
| F4 | Tier 3 Mood Pipeline | T3-1, T3-2, T3-3 Ollama calls live. Upgrade to Llama 3 70B on server for better prose. Streaming response for concept narrative. | — |
| F5 | Personalisation v2 | Real-time material pricing from supplier email system. Local supplier recommendations by city. | — |


---

<!-- FILE 18: ArchAI_Ch36_Track_D_Complete.docx -->

# ArchAI_Ch36_Track_D_Complete.docx

**ArchAI**
**Chapter 36 — Track D: MEP Engineering Engine (Complete)**
*Pipeline overview · Drainage · Fire safety · MEP drawing generation · MEP BOQ engine*

# 36.1 Track D Pipeline Overview
Track D is the MEP (Mechanical, Electrical, Plumbing) engineering engine. It produces every services drawing and specification a contractor needs to wire, plumb, and equip the home correctly. It runs as an add-on after Track A completes, using the structural model (room layout, wall positions) as its spatial foundation.


| Property | Value |
| --- | --- |
| Input | Confirmed UPP.mep + Track A RoomLayout + Track A ColumnGrid (for conduit routing around structure) |
| Output | 12 MEP drawings (SVG) + mep_boq.json + material_spec_sheet.pdf |
| Sub-systems | 8: Electrical, Plumbing (water supply), Drainage, AC/HVAC, Fire Safety, Security, Solar, Smart Home |
| Engine | Python service. Deterministic algorithms — no Ollama. Same execution model as Track C. |
| Execution time | 2-4 minutes for standard G+1 home |
| Plan availability | MEP Basic (Rs. 2,499): Electrical + Water Supply + Drainage. MEP Complete (Rs. 4,999): adds AC, Fire Safety, Security. |


## 36.1.1 8 Sub-Systems and Execution Order

| Order | Sub-system | Depends on | Output drawings |
| --- | --- | --- | --- |
| 1 | Electrical | RoomLayout, UPP.mep.ac_rooms, UPP.mep.smart_home_level | ELEC_GF, ELEC_FF, DB_SCHEDULE |
| 2 | Water supply (plumbing) | RoomLayout (bathroom/kitchen positions), UPP.mep.water_source, water_tank_capacity | PLMB_WS |
| 3 | Drainage | RoomLayout, Water supply output (fixture positions), plot.slope_type | PLMB_DR |
| 4 | AC / HVAC | UPP.mep.ac_rooms, RoomLayout, plot.city (climate for BTU calc) | AC_LAYOUT |
| 5 | Fire safety | RoomLayout, UPP.mep.fire_safety_level | FIRE_LAYOUT |
| 6 | Security (CCTV, VDP, gate) | UPP.mep.cctv_positions, UPP.mep.has_video_door_phone, site plan | SEC_LAYOUT |
| 7 | Solar / EV / backup power | UPP.mep.solar_provision, has_ev_charging, backup_power_type | Integrated into ELEC_GF/FF as conduit notes |
| 8 | Smart home | UPP.mep.smart_home_level, Electrical output (switch box positions) | Integrated into ELEC_GF/FF as wiring notes |



# 36.2 Drainage Design Rules (Step D3)
Drainage design covers soil pipe sizing, vent pipe specification, slope calculations, and inspection chamber placement for all wastewater from the home — sullage (sink/wash) and soil (WC) waste — to the municipal sewer or septic system.

## 36.2.1 Pipe Sizing — IS 1742

| Fixture/drain type | Minimum pipe diameter | Slope (fall) | IS reference |
| --- | --- | --- | --- |
| WC waste pipe (soil pipe) | 100mm (4 inch) | 1:40 to 1:60 | IS 1742, NBC Part 9 |
| Washbasin/sink waste (sullage) | 32mm (1.25 inch) trap, 50-75mm branch | 1:40 | IS 1742 |
| Shower floor drain | 50mm minimum, 75mm preferred | 1:60 to floor drain | IS 1742 |
| Kitchen sink waste | 50mm trap, 75mm branch | 1:40 | IS 1742 — grease trap recommended for serious cooking households |
| Floor trap (bathroom) | 50mm minimum | 1:60 to nearest stack | IS 1742 |
| Main soil stack (vertical) | 100mm minimum for single WC, 150mm for 2+ WCs on same stack | Vertical — no slope needed | IS 1742 |
| Horizontal branch drain (multiple fixtures) | 100-150mm depending on fixture unit load | 1:40 minimum, 1:100 maximum | IS 1742, Hunter's method fixture units |
| Rainwater downpipe | 75-100mm depending on roof area | Vertical | IS 1742, roof area × rainfall intensity calculation |


## 36.2.2 Drainage Slope Calculation

| Drainage pipe slope and sizing algorithm<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function size_drainage_branch(fixture_units: int, available_fall_mm: float, run_length_m: float):<br># Fixture Unit method (adapted Hunter's method for Indian context)<br># WC = 6 FU, Washbasin = 1 FU, Shower = 2 FU, Kitchen sink = 2 FU, Floor trap = 1 FU<br>FU_TABLE = {<br>'wc': 6, 'washbasin': 1, 'shower': 2,<br>'kitchen_sink': 2, 'floor_trap': 1, 'bathtub': 3<br>}<br># Pipe diameter from total fixture units (IS 1742 derived table)<br>if fixture_units <= 1:<br>diameter_mm = 32<br>elif fixture_units <= 3:<br>diameter_mm = 50<br>elif fixture_units <= 6:<br>diameter_mm = 75<br>elif fixture_units <= 20:<br>diameter_mm = 100<br>else:<br>diameter_mm = 150<br># If any WC present on this branch: minimum 100mm regardless of FU count<br>if 'wc' in fixtures_on_branch:<br>diameter_mm = max(diameter_mm, 100)<br># Required slope: 1:40 minimum for 100mm pipe (residential standard)<br>required_slope_ratio = 40  # 1 in 40<br>required_fall_mm = run_length_m * 1000 / required_slope_ratio<br># Check available fall is sufficient<br>if available_fall_mm < required_fall_mm:<br>flag_warning('Insufficient fall for gravity drainage — may need a sump pump')<br>return DrainageSpec(<br>diameter_mm=diameter_mm,<br>slope_ratio=required_slope_ratio,<br>fall_required_mm=required_fall_mm<br>) |
| --- |


## 36.2.3 Inspection Chamber and Vent Pipe Rules

| Element | Rule | Basis |
| --- | --- | --- |
| Inspection chamber spacing | Every 30m of straight run, every change of direction >45°, every junction of 3+ branches | IS 1742 — access for cleaning/clearing |
| Inspection chamber size | 600mm × 450mm minimum for residential | IS 1742 |
| Vent pipe (soil stack extension) | Soil stack extended 600mm above roof level, minimum 50mm diameter (100mm if same as soil pipe) | IS 1742 — prevents trap seal loss, releases sewer gas safely |
| Vent pipe position | Away from windows, ventilators, and AC outdoor units (min 3m) | Odour and gas safety |
| Trap seal depth | All fixture traps minimum 50mm water seal | IS 1742 — prevents sewer gas entering home |
| Floor trap grating | Removable grating, max 10mm gaps | Prevents debris entry, allows cleaning access |
| Septic tank (if no municipal sewer) | Sized per IS 2470 — capacity based on occupancy and retention period (minimum 1 day for residential) | IS 2470 Part 1 |



# 36.3 Fire Safety Design Rules (Step D5)
Fire safety design follows IS 2189 and NBC Part 4 fire safety provisions, scaled appropriately for residential construction. ArchAI applies the level the user selected in Q93 (minimum, standard, or enhanced).

## 36.3.1 Smoke Detector Placement

| Rule | Specification | Basis |
| --- | --- | --- |
| Detector type (minimum/standard tier) | Battery-operated photoelectric smoke detector | IS 2189 — no wiring needed, simple installation |
| Detector type (enhanced tier) | Hard-wired interconnected smoke detectors with central panel | IS 2189 — all units sound together |
| Placement — bedrooms | One detector per bedroom, ceiling-mounted, minimum 300mm from any wall | IS 2189 |
| Placement — kitchen | Heat detector (not smoke — avoids false alarms from cooking) near but not directly above hob | IS 2189 — heat detectors are correct for kitchens |
| Placement — corridor/hallway | One detector per 9m of corridor length, ceiling-mounted | NBC Part 4 |
| Placement — staircase | One detector at each floor landing | NBC Part 4 — staircases are primary escape routes |
| Maximum spacing | 9m between detectors on same level (interconnected system) | IS 2189 |
| Detector mounting height | Ceiling-mounted preferred. If wall-mounted: 100-300mm from ceiling. | IS 2189 |


## 36.3.2 Fire Extinguisher Specification

| Tier | Extinguisher type and count | Placement |
| --- | --- | --- |
| Minimum | No extinguisher (smoke detectors only) | — |
| Standard | 1× 1kg ABC dry powder extinguisher | Near kitchen exit (not inside kitchen) |
| Enhanced | 2× 2kg ABC dry powder extinguishers + 1× CO2 extinguisher (electrical fires) | Kitchen exit, near electrical DB, and near garage/parking (if vehicle present) |


## 36.3.3 Fire Door and Emergency Lighting (Enhanced tier / multi-floor)

| Element | Rule | Applies when |
| --- | --- | --- |
| Fire-rated door | 30-minute or 60-minute fire rated door (IS 3614) at staircase enclosure if staircase is enclosed | Multi-floor homes with enclosed staircase (rare in residential, common if ground floor has commercial use) |
| Emergency lighting | Battery-backed LED light above every external exit door, activates on power failure | NBC Part 4, mandatory if any commercial use on ground floor |
| Escape route signage | Not typically required for residential single-family homes | Required only if mixed-use with public access (shop, office) |
| Refuge area (G+4 and above) | Not applicable to typical ArchAI residential scope — flagged for projects above G+3 | NBC Part 4 — high-rise provisions |



# 36.4 MEP Drawing Generation (Step D-Output)
Each MEP drawing follows the same SVG generation approach as Track A, but with MEP-specific symbol libraries and annotation conventions per IS 962 (extended for services drawings) and standard electrical/plumbing symbol conventions.

## 36.4.1 The 12 MEP Drawings

| Drawing code | Drawing name | Scale | Contents |
| --- | --- | --- | --- |
| ELEC_GF | Electrical Layout — Ground Floor | 1:100 | Light points, fan points, switch positions, socket positions (5A/15A/16A/32A), AC points, DB location, circuit colour coding |
| ELEC_FF | Electrical Layout — First Floor | 1:100 | Same as GF for upper floor |
| DB_SCHEDULE | Distribution Board Schedule | NTS | Circuit list with MCB ratings, wire gauge, connected load per circuit, total load summary |
| PLMB_WS | Plumbing — Water Supply Layout | 1:100 | Water supply risers, pipe routing, OHT position, fixture connection points, isolation valves |
| PLMB_DR | Plumbing — Drainage Layout | 1:100 | Soil and waste pipe routing, slope direction arrows, inspection chambers, vent pipe positions |
| AC_LAYOUT | AC / HVAC Layout | 1:100 | Indoor unit positions, outdoor unit positions, refrigerant pipe routing, condensate drain routing, BTU per room labelled |
| FIRE_LAYOUT | Fire Safety Layout | 1:100 | Smoke/heat detector positions, extinguisher positions, emergency lighting (if applicable) |
| SEC_LAYOUT | Security Layout | 1:100 (overlaid on site plan) | CCTV camera positions and coverage cones, video door phone position, gate motor position, alarm sensor positions |
| SOLAR_LAYOUT | Solar Provision Layout | 1:100 (roof plan overlay) | Conduit routing from roof to meter room, panel layout area (if full system), inverter room position |
| MEP_LEGEND | MEP Symbol Legend | NTS | Standard symbol key for all electrical, plumbing, and fire safety symbols used across MEP drawings |
| MEP_BOQ_DWG | MEP Bill of Quantities | NTS | Item-wise MEP quantities and costs in drawing format for printing alongside other drawings |
| MEP_NOTES | MEP General Notes | NTS | Standard notes: wire gauge specifications, pipe material specifications, code compliance notes, contractor instructions |


## 36.4.2 Electrical Symbol Convention

| Symbol | Meaning | Standard |
| --- | --- | --- |
| Circle with cross | Ceiling light point | IS 732 / common Indian electrical drawing convention |
| Circle with 'F' | Ceiling fan point | Common convention |
| Rectangle with diagonal lines | Switch board / switch point | Common convention |
| Circle with '5A' | 5A socket (light load — lamps, chargers) | Common convention |
| Circle with '15A' | 15A socket (medium load — fridge, TV, iron) | Common convention |
| Circle with '16A/32A' | Dedicated high-load point (AC, geyser, EV charger) | Common convention |
| Square with 'DB' | Distribution board location | Common convention |
| Triangle | Exhaust fan point | Common convention |
| Dashed line with arrow | Conduit routing direction | Common convention |
| Solid line, colour-coded | Circuit wiring — colour matches DB schedule circuit colour | ArchAI convention for clarity |



# 36.5 MEP BOQ Engine (Step D9)
The MEP BOQ aggregates quantities and costs for all electrical, plumbing, drainage, AC, fire safety, and security materials specified across the MEP design. Rates sourced from CountryStandards.standards_boq_rates, same pattern as the structural BOQ.


| BOQ category | Items included | Quantity basis | Unit |
| --- | --- | --- | --- |
| Electrical wiring | 2.5 sq mm (light circuit), 4 sq mm (socket circuit), 6 sq mm (AC/geyser circuit) copper wire | Total circuit length per gauge, calculated from conduit routing | RMt (running metre) |
| Electrical conduit | 20mm, 25mm, 32mm PVC conduit | Total conduit length from routing, by diameter | RMt |
| Switches and sockets | Modular switch plates, 5A/15A/16A/32A sockets, fan regulators | Count from electrical layout | Each (Nos) |
| Distribution board | MCB DB — 8-way, 12-way, 16-way depending on circuit count | One per floor or as designed | Each (Nos) |
| MCBs and ELCB | Single pole, double pole MCBs by amperage; ELCB main switch | Count from DB schedule | Each (Nos) |
| Water supply pipe | CPVC or UPVC pipe — 15mm, 20mm, 25mm, 32mm by section | Total pipe length per diameter from PLMB_WS routing | RMt |
| Drainage pipe | PVC SWR pipe — 50mm, 75mm, 100mm, 150mm | Total pipe length per diameter from PLMB_DR routing | RMt |
| Sanitary fixtures | WC, washbasin, shower set, bathtub (if applicable) per UPP.rooms.bathroom selections | Count from bathroom design (Track C) cross-referenced | Each (Set) |
| AC provisions | Copper pipe sleeve, condensate drain pipe, outdoor unit bracket per AC point | Count from UPP.mep.ac_rooms | Each (Set) |
| Fire safety items | Smoke detectors, fire extinguishers per fire_safety_level | Count from FIRE_LAYOUT | Each (Nos) |
| Security items | CCTV conduit, camera brackets, VDP wiring per UPP.mep selections | Count from SEC_LAYOUT | RMt + Nos |
| RWH system | Filter, first-flush diverter, recharge pit components (if has_rwh=true) | Sized from roof area calculation | Lump sum (LS) |


## 36.5.1 MEP BOQ Generation Algorithm

| Step D9 — MEP BOQ aggregation<br>──────────────────────────────────────────────────────────────────────────────────────────<br>function generate_mep_boq(<br>electrical_layout, plumbing_ws, plumbing_dr,<br>ac_layout, fire_layout, security_layout, solar_layout,<br>country_standards<br>) -> MepBoq:<br>boq = MepBoq()<br># Electrical: aggregate wire length by gauge from all circuits<br>for circuit in electrical_layout.circuits:<br>boq.add_item(<br>category='electrical_wiring',<br>description=f'{circuit.gauge}mm copper wire',<br>quantity=circuit.total_length_m,<br>unit='RMt',<br>rate=country_standards.get_rate(f'wire_{circuit.gauge}mm_rmt')<br>)<br># Conduit: aggregate by diameter<br>for conduit_run in electrical_layout.conduit_runs:<br>boq.add_item(<br>category='electrical_conduit',<br>description=f'{conduit_run.diameter}mm PVC conduit',<br>quantity=conduit_run.length_m,<br>unit='RMt',<br>rate=country_standards.get_rate(f'conduit_{conduit_run.diameter}mm_rmt')<br>)<br># Switches/sockets: count by type<br>for point in electrical_layout.all_points:<br>boq.add_item(<br>category='switches_sockets',<br>description=point.type_label,<br>quantity=1,<br>unit='Nos',<br>rate=country_standards.get_rate(f'point_{point.type}')<br>)<br>boq.consolidate_by_description()  # merge duplicate line items, sum quantities<br># Plumbing: aggregate pipe length by diameter and type (WS vs DR)<br>for pipe_run in plumbing_ws.pipe_runs + plumbing_dr.pipe_runs:<br>boq.add_item(<br>category='plumbing',<br>description=f'{pipe_run.material} {pipe_run.diameter}mm pipe',<br>quantity=pipe_run.length_m,<br>unit='RMt',<br>rate=country_standards.get_rate(f'pipe_{pipe_run.material}_{pipe_run.diameter}mm')<br>)<br># Sanitary fixtures, AC provisions, fire safety, security: count-based items<br>boq.add_fixture_items(plumbing_ws.fixtures)<br>boq.add_ac_items(ac_layout.points)<br>boq.add_fire_items(fire_layout.devices)<br>boq.add_security_items(security_layout.devices)<br>boq.calculate_totals()<br>return boq |
| --- |



# 36.6 Build Phase Implementation

| Phase | Track D scope | What is live | What is mocked |
| --- | --- | --- | --- |
| F2 (college demo) | Electrical + Water Supply only (MEP Basic preview) | D1 Electrical layout (algorithm). D2 Water supply layout (algorithm). Basic MEP BOQ for these 2 categories. | Drainage (static note only). AC layout (UPP captured but no drawing). Fire safety (static checklist). Security (static checklist). Solar (static note). Smart home (static note). |
| F3 | MEP Basic + MEP Complete fully live | All 8 sub-systems live. All 12 drawings generated. Full MEP BOQ across all categories. | — |
| F4 | MEP optimisation | Conduit routing optimisation (shortest path avoiding structural conflicts). Multi-circuit load balancing. | — |


---

<!-- FILE 19: ArchAI_Ch41_College_Demo.docx -->

# ArchAI_Ch41_College_Demo.docx

**ArchAI**
**Chapter 41 — College Demo Scope, Demo Script & Project Report**
*41: F2 Build Scope  |  41A: Demo Script  |  41B: Project Report Structure  |  41C: Technical Documentation*

# Chapter 41 — F2 College Demo Scope
The F2 build is the version of ArchAI submitted for the final-year B.Tech IT project evaluation. It is a fully working demonstration of the core system on a single developer machine — not a production deployment. This chapter documents exactly what is live, what is mocked, and what is a placeholder in the F2 build.

## 41.1 F2 Build Philosophy
The F2 demo must demonstrate the full end-to-end intelligence of ArchAI in a controlled environment. The goal is to show evaluators that ArchAI can take a real conversation about a real project and produce real structural drawings and a real AI report — all in one sitting.
Everything that demonstrates ArchAI's core value proposition is live. Everything that is purely operational (emails, payments, cloud infrastructure) is mocked or simplified. The evaluator should never see a placeholder where the intelligence should be.

## 41.2 F2 Feature Status — Complete List

| Feature / Component | F2 Status | Notes |
| --- | --- | --- |
| Landing page (HTML/CSS) | LIVE | Static page. Explainer video is a narrated screen recording of the actual demo. |
| Guest start — no account needed for V1 | LIVE | localStorage guest session. |
| V1 conversation (Q1-Q18: Who You Are + Plot basics) | LIVE | Full Ollama NLP extraction. Real conversation. |
| V2 conversation (Q19-Q107: preferences, materials, MEP) | LIVE | All blocks live. Full extraction pipeline. |
| Hindi and Gujarati language switching | LIVE | Language detection and switching works. |
| NLP extraction — numeric, MCQ, YES/NO | LIVE | Ollama llama3:8b. Full extraction pipeline. |
| NLP extraction — style/mood free text | LIVE | Style archetype extraction from free text. |
| Conflict detection (numerical and budget conflicts) | LIVE | 3 core conflict types active in F2 (Ch 5D.6). |
| Smart Advisory Layer — trigger evaluation | LIVE | All 40+ advisory rules evaluated per extraction. |
| Project Confirmation Form | LIVE | Field lock display. Sanity check alerts. Confirm button. |
| Account creation (OTP) | MOCKED | OTP printed to console — no MSG91 call. Any 6-digit code accepted. |
| Account creation (Google SSO) | PLACEHOLDER | Button shown but non-functional. User uses OTP mock. |
| Track A — C++ structural engine | LIVE | Full C++ pipeline. Real structural drawings generated. |
| Track A — 5 Basic plan drawings | LIVE | SITE, FP_GF, FP_FF, BOQ_STRUCT, RPT all generated as SVGs. |
| Track B — AI Design Summary Report | LIVE | Sections S1-S4 generated by Ollama. S5-S8 templated. |
| Track B — PDF generation | LIVE | WeasyPrint. Noto Sans. Cover page with thumbnails. |
| Track C — Interior design (Tier 1) | LIVE | Style extraction, colour palette, material selection, furniture plan, basic BOQ. |
| Track C — Interior design (Tier 2/3) | PLACEHOLDER | Tier 2 button shown. Tier 3 shown as coming soon. |
| Track D — Electrical layout | LIVE | Basic electrical layout drawing generated. |
| Track D — Water supply | LIVE | Basic plumbing layout drawing generated. |
| Track D — Other MEP systems | PLACEHOLDER | Drainage, fire, security shown as add-on tiles but not generated. |
| User dashboard | LIVE | Project status, drawing list, view/download, change request flow (Strike 1 only). |
| In-browser SVG drawing viewer | LIVE | Zoom, pan, drawing navigation. Layer toggle basic. |
| PDF download | LIVE | Drawings downloadable as PDF. |
| Notifications — in-app | LIVE | Bell icon with badge. Drawing ready notification. |
| Email notifications | MOCKED | Email content logged to console. No SendGrid call. |
| SMS notifications | MOCKED | OTP only (see above). No transactional SMS. |
| Razorpay payments | MOCKED | Payment UI shown. Any click approves the payment and applies the effect (plan upgrade etc). No real charge. |
| Admin panel | PLACEHOLDER | Basic project list view only. Advisory rules management not in F2. |
| PostgreSQL database | LIVE | Real PostgreSQL with all migrations. Seed data for Ahmedabad standards. |
| Ollama (llama3:8b) | LIVE | Running locally on demo machine. |
| IS code enforcement in Track A | LIVE | All 15 IS code checks active. HALT/WARN/NOTE working. |
| Vastu layout compliance | LIVE | General and strict Vastu applied in room layout. |
| Country-specific standards (India/Ahmedabad) | LIVE | Ahmedabad CountryStandards seeded. IS codes, FSI, setbacks, climate all from DB. |
| Global city support | PLACEHOLDER | Other cities shown as coming soon. Ahmedabad only for F2. |



# Chapter 41A — Demo Walkthrough Script
This is the complete step-by-step presentation script for the college evaluation. Total demo time: 20-25 minutes. Designed for a panel of 2-4 evaluators. One person presents and operates the laptop. No internet connection needed — fully offline demo.

## 41A.1 Pre-Demo Setup Checklist
- Start Ollama: ollama serve (verify model loaded: ollama ps)
- Start FastAPI: uvicorn app.main:app --reload --port 8000
- Start React dev server: npm run dev (frontend at localhost:3000)
- Open browser to localhost:3000 — clear any previous session from localStorage
- Open a second browser tab to localhost:8000/docs (FastAPI Swagger — in case evaluator wants to see API)
- Have the explainer video ready (same tab or separate window — can play at start)
- Pre-run the C++ engine build: cd engine && make build — verify binary is at engine/bin/archai_engine
- Seed the demo project if doing a time-constrained demo (import pre-answered V1+V2 UPP to skip to Track A) — optional
- Backup laptop with identical setup ready in bag — do not rely on single machine for demo day

## 41A.2 Full Demo Script — 25 Minutes

| # | Time | Who | Action / what to say | What the evaluator sees |
| --- | --- | --- | --- | --- |
| 1 | 0:00 | Present | Open ArchAI landing page at localhost:3000. Say: 'ArchAI is an AI-powered home design system. A homeowner has a conversation with it, and gets a complete set of architectural drawings. Let me show you from the beginning.' | Landing page with hero headline, explainer video thumbnail, trust strip. |
| 2 | 0:30 | Present | Play the 60-second explainer video or narrate the value proposition live if time is tight. Say: 'The core idea: instead of paying Rs. 50,000-3 lakh for an architect, a family can tell ArchAI about their home and get drawings for Rs. 2,999.' | Explainer video or narration with landing page visible. |
| 3 | 1:30 | Demo | Click 'Start designing your home'. Say: 'No sign-up required to start. The user begins immediately.' | Guest start screen with language selector. |
| 4 | 1:45 | Demo | Switch language to Gujarati, show the screen changes. Switch back to English. Say: 'ArchAI supports English, Hindi, and Gujarati — the AI converses naturally in all three.' | Screen copy switches language instantly. |
| 5 | 2:00 | Demo | Click 'Let's start'. V1 begins. Type: 'Raju'. Say: 'The AI asks for the name first — it personalises every message from this point.' | AI responds: 'Nice to meet you, Raju! Tell me about your project.' (personalised with name) |
| 6 | 2:30 | Demo | Answer the next 5-7 questions naturally, covering: city (Ahmedabad), floor count (G+1), BHK (3BHK), bathrooms (2), budget (Rs. 45 lakhs). Pause after each to show the AI responding naturally. Say: 'This is not a form — it is a real conversation. The AI understands natural language.' | AI conversation progressing naturally, MCQ buttons appearing for multiple-choice questions. |
| 7 | 5:30 | Demo | Show an MCQ question (e.g. plot orientation) — let evaluator see the option buttons appear. Click 'North'. Say: 'When the AI asks a structured question, the input adapts — here it shows buttons.' | MCQ button options rendered below AI message. |
| 8 | 6:30 | Demo | Say: 'ArchAI also catches contradictions. Watch this.' Type an answer that creates a conflict — say 3 bedrooms then say 4BHK. Say: 'ArchAI caught the contradiction and flags it immediately.' | Conflict card appears inline in chat: 'You mentioned 3 bedrooms earlier but 4BHK now — which is correct?' |
| 9 | 7:30 | Demo | Resolve the conflict by clicking 3 bedrooms. Show conversation continuing. Say: 'This prevents errors from propagating into the structural design.' | Conflict resolved, conversation continues. |
| 10 | 8:00 | Demo | Fast-forward through V2 (preferences blocks D-G) using a pre-seeded session, or summarise. Say: 'V2 covers lifestyle preferences, materials, services. We can skip ahead to show the output.' | Dashboard showing V2 complete and project confirmed. |
| 11 | 9:00 | Demo | Show the Confirmation Form. Point out LOCKED vs EDITABLE columns. Click Confirm. Say: 'Locked fields drive the structural design. Editable fields drive the aesthetic design. Once confirmed, ArchAI starts generating.' | Confirmation form with LOCKED/EDITABLE columns. Sanity check advisory (if any). |
| 12 | 9:30 | Demo | Track A starts generating (or use pre-generated output). Say: 'The C++ structural engine is running right now. It applies IS 456, IS 13920, NBC staircase rules, and FSI rules to this specific plot automatically.' | Generation progress indicator. Pipeline showing Track A running. |
| 13 | 11:00 | Demo | Track A complete. Navigate to Drawings section. Say: 'Five drawings generated. Let me open the floor plan.' | Dashboard showing 5 drawings ready. |
| 14 | 11:30 | Demo | Click on FP_GF — floor plan opens in SVG viewer. Zoom in on a room. Show the column grid, room labels, dimensions. Say: 'This is a real structural floor plan — same standard as what a licensed architect would produce, per IS 962 drawing standards.' | Floor plan SVG rendered in browser. Zoom and pan working. |
| 15 | 12:30 | Demo | Navigate to the Foundation Plan (FOUND). Say: 'ArchAI sized the foundation based on the plot's medium soil (SBC 150 kPa) and the G+1 load. Isolated column footings at 1.5m×1.5m×0.7m deep.' | Foundation plan SVG with footing sizes. |
| 16 | 13:30 | Demo | Navigate to BOQ. Say: 'The structural bill of quantities — item-wise calculated from the actual structural model. Not an estimate — actual quantities from the design.' | BOQ drawing with item-wise quantities. |
| 17 | 14:00 | Demo | Open the AI Design Summary Report PDF. Read 2 sentences from Section S3. Say: 'ArchAI explains the design in plain English. Every paragraph is personalised to Raju's specific project — city, plot size, family, budget.' | PDF report rendered in browser or opened as PDF. S3 visible with personalised text. |
| 18 | 15:30 | Demo | Say: 'Let me show the advisory section.' Navigate to S6. Point out the EV conduit advisory with Rs. 800 vs Rs. 6,000 cost comparison. Say: 'These advisories are triggered by Raju's specific choices — he has a car and is near the EV adoption curve. The system connected these dots automatically.' | Section S6 with specific cost-saving advisories. |
| 19 | 17:00 | Demo | Show the Ollama extraction working in real-time. Open a new V1 session. Type in Hindi: 'haan, ek bungalow banana hai, teen bedroom chahiye.' Show the extraction result. Say: 'This is Llama 3 8B running locally on this machine — no internet, no API call to any external service.' | Hindi message understood, AI responds naturally, UPP fields updated. |
| 20 | 18:30 | Demo | Open the FastAPI docs at localhost:8000/docs. Show the POST /projects/{id}/messages endpoint. Say: 'All the intelligence is accessible via a standard REST API. This makes it possible to integrate ArchAI into any architecture firm's workflow.' | FastAPI Swagger UI with all endpoints documented. |
| 21 | 20:00 | Present | Close the demo. Say: 'To summarise: ArchAI is a full-stack AI-powered architectural design system. A conversational AI that collects project data, a C++ structural engine that generates IS-code-compliant drawings, and an AI report that explains the design in plain language. Built by one developer in four months as a final-year project with a clear commercial roadmap.' | Evaluators watching presenter. |
| 22 | 21:00 | Q&A | Open floor to evaluator questions. (See 41A.3 for Q&A guidance) | Evaluator questions. |



## 41A.3 Evaluator Questions — Prepared Answers

| Evaluator question | Prepared answer |
| --- | --- |
| How is this different from AutoCAD or Revit? | AutoCAD and Revit are drafting tools — an engineer has to know what to draw and do the drawing manually. ArchAI takes a conversation as input and generates the drawings automatically. It is the difference between a word processor and a copywriter. |
| Is the C++ engine certified by any authority? | The engine enforces IS 456, IS 13920, NBC 2016, IS 1904, and other Indian standards as hard constraints. It does not replace a licensed structural engineer — it assists one. The Expert Review add-on in the commercial product provides a licensed engineer's stamp before municipal submission. |
| What happens if the Ollama model gives a wrong answer? | The extraction pipeline uses temperature 0.05 — near-deterministic. Every extraction result has a confidence score (HIGH/MED/LOW). LOW-confidence extractions trigger a follow-up question rather than updating the UPP. For structural calculations, there is no Ollama — the C++ engine is purely deterministic. Ollama is only used for conversation and the natural-language report. |
| How do you handle different plot sizes or cities? | The CountryStandards database stores FSI rules, seismic zones, wind speeds, climate types, and BOQ rates per city. Adding a new city requires adding a row to this table. The engine automatically applies the right standards for the project city. |
| What is the commercial plan after college? | ArchAI is designed from day one as a commercial product. The immediate next steps are: (1) launch in Ahmedabad targeting 100 paid projects in the first year, (2) expand to 5 major Gujarat cities, (3) raise seed funding. The pricing is Rs. 2,999-14,999 per project versus Rs. 50,000-3,00,000 for a traditional architect. |
| How long does it take to generate drawings? | Track A (structural drawings) takes 2-5 minutes for a standard G+1 home. On this demo machine without a GPU, it may take up to 8-10 minutes. On a production server with appropriate CPU, it is consistently under 3 minutes. |
| Can it design multi-storey apartments or only individual homes? | The current scope is individual homes up to G+3 (ground plus 3 upper floors). Multi-storey residential apartment buildings (G+4 and above) require additional structural complexity (shear walls, lift compliance, fire escape compliance) and are planned for the V4 roadmap. |
| Why Python and C++ — why not a single language? | Python (FastAPI) for the API and AI pipeline because the ML ecosystem is Python-native and development velocity is high. C++ for the structural engine because structural calculations need to be fast, precise, and deterministic — and the team had C++ skills. This is the same split used by most professional engineering software (Python front end, C++ computation core). |



# Chapter 41B — Project Report Structure
This chapter defines the structure and content of the formal college project report submitted alongside the demo. The report should be 60-80 pages, well-illustrated, and readable by a technical evaluator without prior knowledge of ArchAI.

## 41B.1 Report Outline

| Section | Title | Pages | Content summary |
| --- | --- | --- | --- |
| Cover page | — | 1 | Project title, student name, roll number, guide name, department, university, submission date, academic year. ArchAI logo. |
| Declaration | Student Declaration | 1 | Standard university declaration that the work is original and not plagiarised. |
| Certificate | Guide Certificate | 1 | Signed certificate from the project guide verifying the work. |
| Acknowledgements | Acknowledgements | 1 | Brief thanks to guide, department, and any external contributors. |
| Abstract | Abstract | 1 | 150-200 word summary: problem, approach, key technology, and key results. Must mention the core stack (FastAPI, C++, Ollama, PostgreSQL). |
| Table of contents | — | 2 | All sections, figures, and tables with page numbers. |
| Chapter 1 | Introduction | 5-6 | 1.1 Problem statement. 1.2 Motivation. 1.3 Objectives. 1.4 Scope of work. 1.5 Organisation of the report. |
| Chapter 2 | Literature Review | 6-8 | 2.1 Existing architectural software (AutoCAD, Revit, SketchUp). 2.2 AI in construction (BIM, generative design). 2.3 NLP-driven design tools. 2.4 IS codes and regulatory compliance in software. 2.5 Gap analysis — what ArchAI addresses that existing tools do not. |
| Chapter 3 | System Architecture | 8-10 | 3.1 System overview diagram. 3.2 4-track model. 3.3 Technology stack selection rationale. 3.4 UPP data model overview. 3.5 Data flow from conversation to drawing. |
| Chapter 4 | Conversation Engine | 6-8 | 4.1 V1/V2 question bank design. 4.2 NLP extraction pipeline. 4.3 Ollama integration. 4.4 Conflict detection. 4.5 UPP schema design. |
| Chapter 5 | Structural Engine (Track A) | 8-10 | 5.1 C++ engine design. 5.2 Column grid algorithm (with pseudocode). 5.3 Room layout algorithm. 5.4 Foundation design (IS 1904). 5.5 IS code enforcement. 5.6 SVG drawing generation. 5.7 BOQ engine. |
| Chapter 6 | AI Report Engine (Track B) | 4-5 | 6.1 Track B pipeline. 6.2 Ollama prompt design for narrative generation. 6.3 Personalisation engine. 6.4 PDF generation. |
| Chapter 7 | Interior Design Engine (Track C) | 5-6 | 7.1 Track C 10-step pipeline overview. 7.2 Style profile extraction. 7.3 Colour palette algorithm (LRV). 7.4 Furniture placement algorithm. 7.5 Tier 3 mood pipeline. |
| Chapter 8 | MEP Engine (Track D) | 4-5 | 8.1 Track D pipeline. 8.2 Electrical load calculation (IS 732). 8.3 Drainage design (IS 1742). 8.4 MEP BOQ. |
| Chapter 9 | Implementation | 6-8 | 9.1 FastAPI backend implementation. 9.2 React frontend. 9.3 Database design (PostgreSQL + JSONB). 9.4 C++ build system. 9.5 Local development setup (F2 build). |
| Chapter 10 | Testing and Results | 6-8 | 10.1 Test cases for NLP extraction accuracy. 10.2 IS code compliance validation. 10.3 Sample project end-to-end results (show the demo project — Raju's 3BHK). 10.4 Performance measurements (generation time, Ollama response time). 10.5 Known limitations. |
| Chapter 11 | Conclusion and Future Work | 3-4 | 11.1 Summary of achievements. 11.2 Limitations of current implementation. 11.3 Future work — F3/F4 roadmap, commercial launch, mobile app. |
| References | References | 2-3 | 20-30 references: IS codes, NBC 2016, FastAPI docs, Ollama/Llama 3 paper, React docs, SQLAlchemy docs, relevant academic papers on AI in construction. |
| Appendix A | API Endpoint Reference | 3-4 | Complete list of all FastAPI endpoints with request/response schemas. |
| Appendix B | UPP Schema Reference | 3-4 | Complete UPP JSON schema (from Ch. 7). |
| Appendix C | Sample Project Output | 3-4 | Screenshots of Raju's 3BHK project: confirmation form, 5 drawings, AI report cover and S3 excerpt. |



# Chapter 41C — Technical Documentation for Submission
The technical documentation package accompanies the project report and demo. It contains the architecture diagrams, ER diagram, algorithm pseudocode summaries, and API documentation needed for a complete technical evaluation.

## 41C.1 Architecture Diagram — Component Overview

| Diagram | Description | Tool to produce | Included where |
| --- | --- | --- | --- |
| System context diagram | ArchAI system + external services (Ollama, PostgreSQL, SendGrid, MSG91, Razorpay, Razorpay) + user types (homeowner, admin) | Draw.io or Lucidchart | Report Chapter 3, Appendix or poster |
| 4-track pipeline diagram | V1/V2 conversation → UPP → Track A → Track B → Track C → Track D flow with parallel paths and dependencies | Draw.io | Report Chapter 3 |
| Track A internal pipeline | 12-step C++ engine flow (Ch. 8.2) as a flowchart | Draw.io | Report Chapter 5 |
| UPP data model | Top-level UPP sub-objects as a conceptual ERD (not PostgreSQL table ERD) | Draw.io | Report Chapter 4 |
| PostgreSQL ER diagram | Key tables: projects, users, conversations, drawings, payments, advisory_rules with relationships | pgAdmin auto-generate or draw.io | Report Chapter 9, Appendix |
| API endpoint map | All routes grouped by router (auth, projects, generation, drawings, payments) as a tree diagram | Draw.io | Appendix A supplement |
| Deployment diagram | F2: single machine. F3: cloud with separate FastAPI server, PostgreSQL, Ollama server | Draw.io | Report Chapter 9 |


## 41C.2 Algorithm Pseudocode Summary — For Report

| Algorithm | Location in report | Key pseudocode to include | Lines estimate |
| --- | --- | --- | --- |
| NLP extraction pipeline | Chapter 4 | extract_from_message() — detection of question type, Ollama call, JSON parse, confidence score, unit conversion | 25-30 lines |
| Column grid generation | Chapter 5 | generate_column_grid() — buildable zone, bay count, span check, Vastu adjustment | 30-35 lines |
| Room layout placement | Chapter 5 | place_rooms() — priority order, minimum area checks, adjacency rules, traffic flow validation | 35-40 lines |
| Foundation sizing | Chapter 5 | size_isolated_footing() — tributary area, IS 875 loads, IS 1904 area formula | 20-25 lines |
| Staircase design | Chapter 5 | design_staircase() — floor height, NBC riser/tread rules, Vastu preference | 20-25 lines |
| Colour palette generation | Chapter 7 | generate_colour_palette() — base LRV, orientation warmth adjust, room-by-room assignment | 25-30 lines |
| MEP BOQ aggregation | Chapter 8 | generate_mep_boq() — circuit length aggregation, fixture count, rate lookup | 20-25 lines |


## 41C.3 Technology Stack Summary Table

| Layer | Technology | Version | Purpose |
| --- | --- | --- | --- |
| API Framework | FastAPI | 0.110+ | REST API, async request handling, OpenAPI docs auto-generation |
| ASGI Server | Uvicorn | Latest | Production-grade async Python server |
| Language | Python | 3.11 | Backend and AI pipeline language |
| Structural Engine | C++17 | GCC 11+ | Deterministic structural calculations and SVG drawing generation |
| AI/NLP Model | Llama 3 8B via Ollama | Latest | Conversation NLP extraction, Track B narrative, Track C Tier 3 |
| AI Runtime | Ollama | Latest | Local LLM inference server |
| Database | PostgreSQL | 15+ | Primary database with JSONB for UPP storage |
| ORM | SQLAlchemy | 2.0 | Async database access with connection pooling |
| Frontend Framework | React + Next.js | 18 + 14 | Server-side rendered frontend with interactive client components |
| Frontend Language | TypeScript | 5.0+ | Type-safe frontend development |
| Frontend Styling | Tailwind CSS | 3.x | Utility-first CSS framework |
| State Management | Zustand + React Query | Latest | Client state and server state management |
| PDF Generation | WeasyPrint | 60+ | HTML to PDF conversion with Unicode support |
| SVG to PDF | cairosvg | Latest | Track A/C/D SVG drawing to PDF conversion |
| Email | SendGrid | Latest API | Transactional email delivery (mocked in F2) |
| SMS/OTP | MSG91 | Latest API | Phone OTP verification (mocked in F2) |
| Payments | Razorpay | Latest API | Payment processing (mocked in F2) |
| Version Control | Git + GitHub | — | Source code management and CI/CD trigger |
| CI/CD | GitHub Actions | — | Automated testing and deployment pipeline |


## 41C.4 Sample Input and Output — For Report Appendix C
The report should include the complete Raju 3BHK sample project as Appendix C. This demonstrates the system end-to-end with real output.


| Appendix C item | Description |
| --- | --- |
| C1 — Sample UPP (extract) | The confirmed UPP for Raju's 3BHK project — plot, building, rooms, preferences sub-objects shown as formatted JSON. Full schema shows 200+ fields. |
| C2 — Site Plan screenshot | SITE.svg rendered in browser — shows 12×18m plot, setbacks, building footprint, north arrow. |
| C3 — Ground Floor Plan screenshot | FP_GF.svg — all rooms labelled with dimensions, doors, windows, column grid. |
| C4 — Foundation Plan screenshot | FOUND.svg — isolated column footings at calculated sizes. |
| C5 — Structural BOQ extract | BOQ_STRUCT showing 5-6 key line items with quantities and rates. |
| C6 — Track B Report cover page | PDF cover page with project name, drawings summary, ArchAI branding. |
| C7 — Track B Section S3 excerpt | 2 paragraphs from S3 (home design) showing personalisation — Raju's name, city, specific room placements. |
| C8 — Conflict detection screenshot | Screen capture showing a conflict card appearing in the chat for the bedroom count vs BHK contradiction. |


---

<!-- FILE 20: ArchAI_Ch42_GTM_Legal.docx -->

# ArchAI_Ch42_GTM_Legal.docx

**ArchAI**
**Chapter 42-43 — Commercial GTM Strategy & Legal**
*Customer segments · GTM strategy · Competitive analysis · Pitch deck · Partnerships · Legal & compliance*

# Chapter 42 — Target Customer Segments
ArchAI serves five distinct customer segments, each with different pain points, budgets, and willingness-to-pay. The segments are ordered by priority for the initial launch — starting with individual homeowners in Ahmedabad and expanding to professionals in subsequent phases.

## 42.1 Segment 1 — Individual Homeowners (Primary)

| Attribute | Detail |
| --- | --- |
| Who | Families planning to build a home for the first time. Typically 28-50 years old. Salaried professionals or self-employed. Plot already purchased or in planning. |
| Geography (F3 launch) | Ahmedabad, Surat, Vadodara, Rajkot, Gandhinagar — Gujarat tier-1 and tier-2 cities. Then pan-India. |
| Budget | Home budget Rs. 20L-2 crore. ArchAI fee is 0.1-0.5% of total project cost — not a meaningful line item. |
| Pain point | Do not know where to start. Architects are intimidating, expensive, and feel inaccessible. Contractors quote without drawings. Municipal approval is confusing. |
| What ArchAI gives them | A professional drawing set and plain-English design brief they can hand to any contractor with confidence. |
| Willingness to pay | Rs. 2,999-9,999. Low sensitivity relative to total project cost. |
| Acquisition channel | Google search ('home design Ahmedabad', 'house drawing free'), WhatsApp referral from satisfied user, Instagram/Facebook targeted ads to plot-purchase audience. |
| Market size (TAM) | ~1 million individual homes built per year in India. Gujarat alone: ~80,000-1,00,000 homes/year. At Rs. 3,000 average revenue per project: Rs. 240-300 crore addressable in Gujarat alone. |


## 42.2 Segment 2 — Contractors and Builders (High value)

| Attribute | Detail |
| --- | --- |
| Who | Small to medium contractors (5-50 projects/year). Real estate developers building rows of individual homes. Typically not licensed architects but manage construction. |
| Pain point | Spend Rs. 10,000-50,000 per project on drawings from freelance drafters. Drawings are slow (2-4 weeks), not IS-code-compliant, and hard to revise. Clients are unhappy with the process. |
| What ArchAI gives them | On-demand drawings in 5 minutes. IS-code compliant. Client can be involved in the design conversation. Consistent output quality across all their projects. |
| Willingness to pay | Rs. 5,000-15,000 per project. Or a subscription: Rs. 2,999-4,999/month for unlimited projects. |
| Business model variant | White-label option: contractor uses ArchAI to generate drawings branded with their firm name. Sells ArchAI as their own 'AI design service'. Rs. 9,999-14,999/month subscription. |
| Acquisition channel | Direct outreach to contractor associations (CIDC, local builder guilds). WhatsApp group targeting via members. Demo to 10 contractors → word of mouth. |
| Priority | Phase 2 (after homeowner traction established). One contractor customer = 20-50× the revenue of one homeowner. |


## 42.3 Segment 3 — Architects and Architecture Firms

| Attribute | Detail |
| --- | --- |
| Who | Licensed architects who want to use ArchAI as a tool — not replace them. Especially solo practitioners and small firms (1-5 staff) who are bottlenecked on drafting time. |
| Pain point | 90% of an architect's time on a small residential project is drafting — not design. An experienced architect can do the creative work in 2 days; the drafting takes 3-4 weeks. ArchAI compresses the drafting phase to hours. |
| What ArchAI gives them | Pre-generated IS-code-compliant base drawings to review, modify, and stamp. Time savings of 70-80% on the drafting phase. |
| Willingness to pay | Rs. 5,000-20,000/month (subscription). Or per-project: Rs. 2,999-9,999 per project, same as homeowner. |
| Tension | COA (Council of Architecture) regulations require a licensed architect to certify drawings. ArchAI is a tool that assists the architect — it is the Expert Review add-on workflow (Ch. 20) that makes this professional use case legal. |
| Acquisition channel | LinkedIn outreach to COA-registered architects. Architecture school partnerships. ArchAI booth at IIA (Indian Institute of Architects) events. |
| Priority | Phase 3. This segment validates ArchAI's professional credibility. |


## 42.4 Segment 4 — Interior Designers

| Attribute | Detail |
| --- | --- |
| Who | Interior designers who work on residential projects after the structural work is done. Want the as-built drawings and a basis for their interior design. |
| Pain point | Clients show them photos of finished homes without drawings. Interior designer has to re-measure everything. No design brief from the architect. |
| What ArchAI gives them | Track C (interior design) output as a starting point for their own professional design. The UPP lifestyle and preference data as a structured client brief. Track B report as a client-communication tool. |
| Willingness to pay | Rs. 999-2,999/month for access to Track C outputs on client projects. |
| Priority | Phase 3-4. Natural adjacency to architect segment. |


## 42.5 Segment 5 — MEP Firms and Plumbing Contractors

| Attribute | Detail |
| --- | --- |
| Who | Small MEP firms and plumbing/electrical contractors who work on residential projects. Often quote without drawings. |
| Pain point | No MEP drawings for most residential projects below a certain scale. Contractors quote from memory and experience, not calculation. Disputes with clients are common. |
| What ArchAI gives them | Track D (MEP) drawings as a professional basis for their work and quotes. IS-code-compliant electrical, plumbing, drainage drawings. |
| Willingness to pay | Rs. 1,499-4,999 per project for MEP drawings. |
| Priority | Phase 4. MEP segment validates Track D's commercial value. |



# Chapter 42A — Go-To-Market Strategy

## 42A.1 Launch Sequence

| Phase | Timeline | Target | Goal | Key action |
| --- | --- | --- | --- | --- |
| GTM Phase 0: College demo | Now – submission | 5 evaluators | Proof of concept. Validation from academic panel. | Polish demo. Document everything. Submit. |
| GTM Phase 1: Alpha launch | Month 1-3 post-submission | 50 homeowners in Ahmedabad | First 50 paying projects. Gather real user data. Fix real bugs. | Personal outreach to family, friends, community. Rs. 999 introductory price. Get 50 complete project flows. |
| GTM Phase 2: Ahmedabad scaling | Month 4-9 | 500 paying projects | Prove unit economics. Validate pricing. First contractor customer. | Google Ads (low budget). WhatsApp marketing. First contractor demo day with 10 builders. |
| GTM Phase 3: Gujarat expansion | Month 10-18 | 2,000 projects across Gujarat | 5-city presence. Subscription product live for contractors. | City-specific CountryStandards for Surat, Vadodara, Rajkot. Contractor subscription product launch. |
| GTM Phase 4: Pan-India | Month 19-30 | 10,000+ projects, 20 cities | Raise seed round. Architect and MEP firm partnerships live. | Series A pitch. IIA partnership announcement. PR via architecture publications. |


## 42A.2 Acquisition Channels by Segment

| Channel | Segment | Cost | Expected CAC | Notes |
| --- | --- | --- | --- | --- |
| Google Search Ads (India) | Homeowners | Rs. 20-60/click for 'house design' keywords | Rs. 800-2,500 (estimated) | Highest intent channel — user is actively searching. Start small, optimise. |
| Instagram/Facebook Ads | Homeowners | Rs. 5-20/click targeting plot-buyer audience | Rs. 1,500-4,000 | Target: property purchase life event, Ahmedabad + Gujarat location, 28-50 age, middle income. |
| WhatsApp Business | Homeowners + contractors | Near-zero (organic referral) | < Rs. 200 (referral) | Most powerful in India for word-of-mouth. Satisfied user shares PDF drawing with friends — ArchAI watermark on every drawing is free marketing. |
| Content marketing (YouTube) | Homeowners | Content creation cost only | < Rs. 500 per organic user | 'How to design your home' tutorial videos featuring ArchAI. Indian real estate YouTube is large and underserved by quality content. |
| Contractor direct outreach | Contractors | Sales time only | Rs. 5,000-15,000 (higher-value customer) | One sales meeting per contractor. Demo ArchAI on their current project to make it personal. |
| Architecture college partnerships | Architects | Partnership cost (nil to low) | < Rs. 1,000 | Architecture students become architects in 3-5 years. Early familiarity with ArchAI creates future professional customers. |
| NoBroker / Housing.com listing | Homeowners | Platform fee or partnership | Rs. 1,000-3,000 | Appear as an add-on service to users who have recently listed a plot for sale — high-intent audience. |


## 42A.3 Pricing Strategy

| Plan | Price | Target segment | Key differentiator |
| --- | --- | --- | --- |
| Free tier | Rs. 0 | All — exploration only | Complete V1+V2 conversation. No drawings. Creates a pipeline of users who have invested time in the product. |
| Basic | Rs. 2,999 one-time | Individual homeowners — first-time buyers | 5 structural drawings + BOQ. The core product at an accessible price. First commercial drawing set the user has ever owned. |
| Complete | Rs. 5,999 one-time | Homeowners who need the full structural set for contractor use | 11 structural drawings including RCC details, elevations, sections. Needed for most actual constructions. |
| Premium | Rs. 9,999 one-time | Homeowners + contractors — with interior and MEP | Complete + Interior Tier 1 + MEP Basic. Full package for a serious build. |
| Pro / Architect | Rs. 14,999 one-time | Architects, contractors, developers | All drawings + DXF export + unlimited revisions + Expert Review Certificate (engineer stamp). |
| Contractor subscription | Rs. 2,999-4,999/month | Contractors and developers | Unlimited projects per month. API access. White-label option at Rs. 9,999/month. |
| Enterprise / Firm | Custom | Architecture firms, MEP firms, large developers | Custom pricing based on project volume. Dedicated account manager. SLA. |



# Chapter 42B — Competitive Analysis

## 42B.1 Competitor Landscape

| Competitor | Type | Price | What they do | What ArchAI does better |
| --- | --- | --- | --- | --- |
| AutoCAD (Autodesk) | Professional drafting tool | Rs. 60,000-80,000/year | Manual drafting and documentation tool. No AI. No structural calculations. Steep learning curve. | ArchAI requires zero technical knowledge. Conversation input, not drafting skills. |
| Revit (Autodesk) | BIM software | Rs. 1,20,000+/year | Building information modelling. Professional-grade. 6-12 months to learn. | ArchAI is for non-professionals and small firms. Generates IS-code-compliant drawings without BIM expertise. |
| Planner 5D | Consumer 3D home design | Free to Rs. 10,000 | 3D room layout and visualization. No structural engineering. No IS codes. No drawings for construction. | ArchAI produces drawings a contractor can actually build from. Not just a visualisation. |
| Foyr Neo | Interior design tool | Rs. 5,000-15,000/month | Professional interior design software. No structural engine. India-focused. | ArchAI covers full structural + interior + MEP. One product, not just interior. |
| HomeLane | Interior design service | Rs. 5,00,000+ | High-end interior design service for completed homes. Human designers. | ArchAI is 100× cheaper and covers the structural phase too. Different price point. |
| Local drafting freelancers | Human service | Rs. 5,000-30,000 per project | Manual drawings, variable quality, slow (2-4 weeks), no IS code compliance checks. | ArchAI is faster (5 minutes), IS-code-compliant, and revisable instantly. |
| Traditional architect (residential) | Human professional | Rs. 50,000-5,00,000 | Full service — site visits, structural calculations, municipal approval, supervision. | ArchAI is for the segment that cannot afford a full architect. Expert Review add-on bridges the gap for approvals. |


## 42B.2 ArchAI Positioning

| ArchAI is NOT: an AutoCAD replacement for professionals.<br>ArchAI is NOT: an interior design visualisation tool.<br>ArchAI IS: the only product that takes a homeowner's conversation and produces<br>IS-code-compliant structural drawings, a plain-English AI design report,<br>interior design specifications, and MEP drawings — automatically, in minutes, for under Rs. 10,000.<br>Positioning statement: 'Professional drawings for every Indian family building a home.' |
| --- |



# Chapter 42C — Investor Pitch Deck Outline
This chapter documents the structure and key messages for the ArchAI investor pitch deck. The deck should be 12-15 slides, visually strong, and communicable in 10 minutes.


| Slide | Title | Key message | Supporting data / visual |
| --- | --- | --- | --- |
| 1 | Cover | ArchAI — Professional architectural drawings for every Indian family building a home. | ArchAI logo. High-quality render of a home. Simple tagline. |
| 2 | The Problem | Millions of Indian families build homes every year with no professional drawings — and pay for it in rework, disputes, and regulatory rejection. | Stat: 1 million+ individual homes built in India per year. 85% without licensed architect. Average rework cost: Rs. 2-8 lakh. |
| 3 | The Status Quo is Broken | An architect costs Rs. 50,000-5,00,000. Takes months. Inaccessible to most families. Contractors quote without drawings. Municipal approval fails without proper documentation. | Side-by-side: what a contractor gets today (WhatsApp sketch) vs what they need (professional drawing set). |
| 4 | The Solution | ArchAI converts a 30-minute conversation into a complete set of IS-code-compliant architectural drawings, automatically. | Screen recording GIF of the conversation and drawings appearing. |
| 5 | The Product | 4 tracks: structural drawings (C++), AI report (Llama 3), interior design, MEP drawings. All generated from a conversation. | Product screenshot gallery: chat UI, floor plan, report cover, colour palette. |
| 6 | The Technology | The only product combining a conversational AI front-end with a deterministic IS-code-compliant structural engine. Built on Llama 3, C++17, FastAPI, and PostgreSQL. | Architecture diagram. Key tech logos. |
| 7 | Market Size | TAM: 1 million+ Indian homes/year × Rs. 3,000 average = Rs. 3,000 crore/year. SAM (Gujarat, reachable in 3 years): Rs. 240 crore. SOM (target Year 1): Rs. 1.5 crore. | Market size circles (TAM/SAM/SOM). India construction market growth rate. |
| 8 | Business Model | Rs. 2,999-14,999 per project (homeowners). Rs. 2,999-9,999/month subscription (contractors). White-label and enterprise for firms. | Revenue breakdown by segment. Contractor subscription LTV vs CAC. |
| 9 | Traction | Completed F2 build — full working product. 50 alpha users planned (Month 1-3). First commercial contracts pipeline. | Demo video still / product screenshot. Alpha user sign-up count. |
| 10 | Competitive Moat | The combination of: (1) IS-code-enforcing C++ structural engine (18 months to build, hard to replicate), (2) Conversational AI data moat (every conversation trains better extraction), (3) CountryStandards database (building continuously). | Moat diagram. Time-to-build estimates for key components. |
| 11 | Go-To-Market | Phase 1: 50 homeowners, Ahmedabad. Phase 2: 500 projects, Gujarat. Phase 3: 2,000 projects, 5 cities. Phase 4: pan-India, seed round. | GTM timeline. CAC and LTV estimates. |
| 12 | Team | Founder: B.Tech IT (Final year). Built ArchAI solo over 4 months. Background in [relevant experience]. Advisor: [if any]. | Founder photo. Brief bio. GitHub contributions. |
| 13 | The Ask | Raising Rs. [X] lakh seed round for: (1) 2 engineers (backend + C++), (2) 12 months runway, (3) marketing budget for GTM Phase 1-2. | Use of funds breakdown. 18-month roadmap to Series A milestones. |
| 14 | The Vision | Every Indian family building a home gets a professional design and drawings — regardless of budget. ArchAI makes quality architectural design accessible to all. | Vision statement. Long-term market opportunity. |



# Chapter 42D — Partnership Strategy

## 42D.1 Tier 1 Partnerships — Strategic (pursue in Year 1)

| Partner type | Specific targets | What they get | What ArchAI gets | Deal structure |
| --- | --- | --- | --- | --- |
| Council of Architecture (COA) | COA Gujarat chapter | Exposure to members. Modern tool to recommend to residential clients. | Endorsement and access to licensed architect members for Expert Review network. | MOU. ArchAI mentions COA on website. COA mentions ArchAI in newsletter. |
| Real estate plot portals | NoBroker, Housing.com, 99acres | Differentiated service offering for plot buyers — helps convert plot listings to design enquiries. | Direct access to highest-intent homeowner audience (just purchased or browsing plots). | Revenue share: 20-30% of first purchase from referred user. Or flat Rs. 500/referral. |
| Architecture colleges | CEPT Ahmedabad, LD Engineering, SVIT | Student access to a live AI design tool. Guest lecture by founder. | Access to architecture student talent for alpha testing. Future professional users when they graduate. | Free access for students. Founder speaks at college. Logo on college partner page. |
| Material suppliers (cement, tile, steel) | Ultratech, Asian Paints, Kajaria | Exposure to project-stage homeowners who are about to buy materials. ArchAI BOQ mentions brands. | Affiliate commission on material purchases referred from ArchAI BOQ (Rs. 500-5,000 per project conversion). Or: supplier pays to be included in material library recommendations. | Affiliate agreement. 15-20% commission. Material library listing at no cost initially — paid placement in Year 2. |


## 42D.2 Tier 2 Partnerships — Revenue-generating (Year 2+)

| Partner | Model | Revenue impact |
| --- | --- | --- |
| Contractor networks (CIDC, local guilds) | Group licensing deal: guild offers ArchAI to members at discounted rate. ArchAI pays referral fee to guild. | 10-50 contractor subscribers per guild deal. Rs. 20,000-2,00,000 MRR per guild partnership. |
| MEP firms | ArchAI provides MEP drawings to their clients; MEP firm uses ArchAI as part of their quote-to-work workflow. | Track D add-on revenue. MEP firm licenses ArchAI at contractor subscription rate. |
| Bank home loan divisions | ArchAI integrated as a value-add for home loan applicants — 'design your home before your loan is approved'. Bank refers customers. | High-volume referral channel. Home loan customers are high-intent. Rs. 200-500 per referred converted project. |
| Municipality tie-up (AUDA/AMC) | ArchAI approval drawings accepted as base drawings for AUDA online submission. Reduces human workload at AUDA. | Credibility and referral. AUDA mentions ArchAI as a compliant tool for residential applications. |



# Chapter 43 — Legal & Compliance

## 43.1 Professional Liability Disclaimer

| ArchAI generates drawings and specifications based on the information provided by the user.<br>ArchAI is not a licensed architectural firm and the drawings it generates are not<br>substitutes for drawings prepared, reviewed, and stamped by a licensed architect<br>or structural engineer.<br>The Expert Review add-on (Rs. 2,999) provides review and certification by a licensed<br>structural engineer. Only certified drawings may be submitted for municipal approval.<br>ArchAI shall not be liable for any structural defects, construction failures, or<br>regulatory rejections arising from the use of uncertified ArchAI drawings.<br>Users accept these terms before submitting the Confirmation Form. |
| --- |


## 43.2 IS Code Responsibility Disclaimer

| ArchAI applies IS 456, IS 13920, IS 1904, IS 875, IS 1893, NBC 2016, and other<br>referenced standards as implemented in its structural engine as of the software version<br>in use at the time of generation.<br>ArchAI makes no warranty that the drawings comply with any amendments to these<br>standards published after the software version date.<br>It is the responsibility of the licensed professional reviewing the drawings to verify<br>compliance with current applicable standards before certification. |
| --- |


## 43.3 Key Legal Considerations

| Area | Issue | ArchAI's approach |
| --- | --- | --- |
| Council of Architecture Act (1972) | Only licensed architects may prepare and certify drawings for building permission. ArchAI itself is not an architect. | ArchAI positions itself as a design assistance tool — the Expert Review add-on provides licensed certification. Terms of service clearly state drawings require professional certification before municipal submission. |
| Data privacy (IT Act 2000 + DPDP Act 2023) | User project data (UPP) contains sensitive personal and financial information. Must be protected and not misused. | Privacy policy specifies data use (design assistance only, not sold to third parties). Sensitive UPP fields (safe room, security system) excluded from all exports and external systems. User can delete all data (Ch 17.9). |
| Consumer protection (COPRA 2019) | If a user pays for drawings and the product fails to generate them, ArchAI may be liable. | Refund policy (Ch 20.5) provides automatic refund for permanent generation failures. T&C limits liability to the amount paid for the specific transaction. |
| GST compliance | ArchAI provides a digital service — GST applicable on all Indian transactions. | 18% GST applied to all plan purchases. GST invoice generated automatically by Razorpay integration. GSTIN registration required before commercial launch. |
| Terms of Service and Privacy Policy | Must be clear, enforceable, and accepted before use. | ToS and Privacy Policy shown at account creation (linked in OTP verification flow). Confirmation Form requires explicit acknowledgement of change policy terms. |
| Copyright in generated drawings | Who owns the drawings ArchAI generates — ArchAI or the user? | Terms of service state: the user owns the drawings generated for their specific project. ArchAI retains the right to use anonymised, non-personally-identifiable project data (room counts, city, floor count) for product improvement. |
| Employment law | If engaging licensed engineers for Expert Review — employee vs contractor classification. | Expert reviewers engaged as independent contractors with a clear consultancy agreement specifying the scope (review and certification only) and per-project fee. |


## 43.4 Pre-Launch Legal Checklist

| Item | Responsible | Timeline |
| --- | --- | --- |
| Company registration (Private Limited — recommended for funding) | Founder + CA | Before first paying customer |
| GST registration | CA | Before first paying customer |
| Trademark application for 'ArchAI' (wordmark + logo) | IP attorney | Before public launch |
| Terms of Service and Privacy Policy — drafted and reviewed by lawyer | Legal counsel | Before public launch |
| Expert Review contractor agreement template | Legal counsel | Before Expert Review add-on goes live |
| Data processing agreement with SendGrid, MSG91, Razorpay | Legal counsel review of vendor terms | Before production launch |
| Professional indemnity insurance (recommended) | Insurance broker | Before architect/professional segment launch |


---

<!-- FILE 21: ArchAI_Ch44_Platform_Integration.docx -->

# ArchAI_Ch44_Platform_Integration.docx

**ArchAI**
**Chapter 44 — Furniture & Material Platform Integration**
*Pepperfry · Urban Ladder · IKEA India · Asian Paints  |  4 usage modes · Affiliate revenue · Scraping strategy · DB integration*

# 44.1 Overview — Four Ways Platforms Connect to ArchAI
Pepperfry, Urban Ladder, IKEA, Asian Paints, Kajaria and similar platforms serve ArchAI in four distinct ways. The key insight is that the affiliate revenue mode turns ArchAI's Track C output into a passive revenue stream that can exceed plan subscription revenue on active projects.


| Mode | What it does | Revenue to ArchAI | Implementation effort |
| --- | --- | --- | --- |
| 1. Data source | Scrape or pull product data to seed ArchAI material library DB — furniture dimensions, style tags, paint shades, tile specs | None (cost savings — no manual data entry) | Medium — scraper scripts (provided in this package) |
| 2. Affiliate revenue | Every product ArchAI recommends in the furniture plan or material spec links to the platform with an affiliate URL. User buys — ArchAI earns commission. | 4-8% of purchase value. Typical 3BHK project: Rs. 5,000-25,000 in commissions | Low — sign up for affiliate programme, embed tracking URL in Track C output |
| 3. Deep-link integration | Each furniture item in the ArchAI furniture plan has a direct 'Buy this' link to the exact product on the platform. One-click purchasing for users. | Same as affiliate — deep links are trackable affiliate links | Low — add product_url + affiliate_url fields to materials_furniture table |
| 4. UX study | Study competitor room planners, furniture catalogues, and style filters to improve ArchAI's own Track C conversation and output quality | None — learning only | Low — manual research using each platform's free tools |



# 44.2 Platform-by-Platform Breakdown

## 44.2.1 Pepperfry — Primary Furniture Affiliate Partner

| Attribute | Detail |
| --- | --- |
| What they sell | Furniture (sofas, beds, dining sets, wardrobes, coffee tables, TV units, study desks), home decor, lighting, kitchen accessories |
| India coverage | Pan-India delivery. Very strong in Gujarat — Ahmedabad, Surat, Vadodara all have next-day/2-day delivery. |
| Price range | Mid to premium — Rs. 3,000 (small decor) to Rs. 80,000+ (premium sofas, beds). Sweet spot for ArchAI users. |
| Affiliate programme | Available via CueLinks (cuelinks.com) and Admitad. Commission 3-6.3% on delivered orders. Cookie: 30 days. Deep-linking: supported. |
| Signup | cuelinks.com — free, instant approval for websites. Join Pepperfry campaign from CueLinks dashboard. |
| Data access | No official product data API. Must scrape product catalogue (Selenium — JS-heavy site). Or: affiliate product feed may be available via CueLinks dashboard (check after signup). |
| Style alignment | Pepperfry tags products by style (Scandinavian, Modern, Traditional, Industrial) — maps directly to ArchAI style archetypes. |
| ArchAI integration point | Track C Step C4 (furniture placement) selects furniture by style and size. Each selected item gets a Pepperfry affiliate deep-link in the output. |



| Revenue calculation example — 3BHK project, Track C Tier 2:<br>Living room sofa (3-seater): Rs. 28,000  x  6% commission  =  Rs. 1,680<br>Dining table (6-seater set): Rs. 22,000  x  6%             =  Rs. 1,320<br>Master bedroom bed (king):   Rs. 18,000  x  6%             =  Rs. 1,080<br>2 wardrobes:                 Rs. 30,000  x  6%             =  Rs. 1,800<br>Coffee table + side tables:  Rs. 8,000   x  6%             =  Rs.   480<br>─────────────────────────────────────────────────────────<br>Total if user buys everything:                               Rs. 6,360 commission<br>Even if user buys 30% of recommended items:                  Rs. 1,900 commission<br>Track C Tier 2 plan price: Rs. 4,999<br>Affiliate supplements plan revenue significantly on active buyers. |
| --- |


## 44.2.2 Urban Ladder — Premium Furniture Alternative

| Attribute | Detail |
| --- | --- |
| What they sell | Premium furniture — design-forward sofas, beds, dining sets, shelving, workspace furniture. Higher quality than Pepperfry on average. |
| India coverage | Pan-India. Ahmedabad, Mumbai, Bengaluru, Chennai, Delhi. Studio stores in major cities for touch-and-feel. |
| Price range | Premium — Rs. 8,000 (small pieces) to Rs. 1,50,000+ (premium sofa sets, beds). Targets upper-middle and premium segment. |
| Affiliate programme | Available via VCommission or check affiliate.urbanladder.com. Commission approx 4-6%. Deep-linking supported. |
| ArchAI integration | Use Urban Ladder for premium and luxury finish_quality_tier users. When UPP.interior.finish_quality_tier = premium or luxury, Track C shows Urban Ladder links. Pepperfry for mid-range. |
| UX study value | Urban Ladder has a room visualiser — study how they present a 'complete the room' collection based on one anchor piece. Good UX reference for Track C output. |


## 44.2.3 IKEA India — Cleanest Data, Growing Availability

| Attribute | Detail |
| --- | --- |
| What they sell | Furniture, storage, lighting, textiles, kitchen — full home range. Flat-pack self-assembly focus. |
| India stores | Hyderabad (2018), Mumbai (2020), Bengaluru (2021), Navi Mumbai (2023), Noida (2024). Ahmedabad: planned but not yet open as of 2025. |
| Online delivery | IKEA.com/in/en delivers pan-India to most cities including Ahmedabad — check current service areas. |
| Price range | Budget to mid-range — very competitive pricing. Rs. 500 (small items) to Rs. 50,000 (bed frames). Mass-market pricing. |
| Data quality | IKEA has the most structured furniture data: exact article numbers, precise dimensions (L x W x H), weight, material composition. Internal product API used by their website returns clean JSON. |
| Affiliate programme | IKEA India does not have a traditional affiliate programme. Revenue from IKEA is via direct deep-link traffic (brand equity referral) or use Amazon Associates for IKEA products sold on Amazon.in. |
| Python library | ikea_api Python package (pip install ikea_api) — wraps IKEA internal APIs for India locale. Use for data collection only. |
| ArchAI integration | IKEA data is ideal for seeding materials_furniture with precise dimensions. Show IKEA links in Track C output for budget_neutral and scandinavian style archetypes. |


## 44.2.4 Asian Paints Beautiful Homes — The Most Strategic Integration

| Attribute | Detail |
| --- | --- |
| What they offer beyond paint | Asian Paints runs a home interior design service called 'Beautiful Homes' — they provide interior design, colour consultation, and furniture sourcing. This is direct competition to ArchAI's Track C. |
| Data we need from them | 2,200+ shade names, shade codes, and RGB values from their colour catalogue. This seeds the materials_paint table. |
| Affiliate/revenue opportunity | Asian Paints does not have a public affiliate programme for individuals. However, for B2B (contractor subscription customers), ArchAI can negotiate a referral arrangement where ArchAI specifies Asian Paints in BOQ outputs by default in exchange for a per-project referral fee or volume discount for ArchAI users. |
| Competitive note | Asian Paints Beautiful Homes targets the same homeowner segment as ArchAI. Their service costs Rs. 60,000-3,00,000 for a 3BHK interior — ArchAI at Rs. 4,999 for Track C is 12-60x cheaper. |
| Paint specification in Track C | Track C generates a colour palette and paint specification. The default recommendation is Asian Paints (largest brand, widest distribution) with shade code and product range. Dulux second. User can switch brand from a dropdown. |
| Data scraping approach | Selenium on asianpaints.com/colour-palette.html to extract swatch RGB values. Script provided: archai_scraper_asian_paints.py |


## 44.2.5 Kajaria / Somany — Tiles and Flooring

| Attribute | Detail |
| --- | --- |
| What they provide | India's largest tile brands. 3,000-5,000 tile designs each across ceramic, vitrified, polished, glazed, and outdoor tiles. |
| Affiliate opportunity | No direct affiliate programme. Revenue via: (1) ArchAI specifying Kajaria/Somany by default in Track C material spec, (2) negotiating a B2B referral arrangement as ArchAI scales, (3) listing ArchAI as an approved specification tool on their contractor portal. |
| Data collection | Kajaria publishes annual product catalogues as downloadable PDFs from kajariaceramics.com/catalogues. Use tabula-py to extract product tables. Also check Network tab for JSON API on product grid pages. |
| ArchAI integration | Track C Step C3 (material selection) specifies tile product code, size, finish, and indicative price per sqft from the materials_flooring table. Links to Kajaria dealer locator or IBO.com for purchase. |


## 44.2.6 Jaquar / Hindware / Cera — Sanitary Fittings

| Attribute | Detail |
| --- | --- |
| What they provide | Bathroom fittings — WC, washbasin, shower sets, faucets, bathtubs. Indian market leaders. |
| Affiliate opportunity | Jaquar has a dealer network app — potential B2B integration. Hindware has online sales via Hindwarehomes.com. Amazon Associates covers most of their products sold online. |
| Data collection | Hindware website is simpler HTML — BeautifulSoup works. Jaquar is JS-heavy — Selenium needed. Amazon.in product search for both brands gives price data efficiently. |
| ArchAI integration | Track C Step C7 (bathroom design) specifies fixture brand, model, and approximate price. Amazon affiliate links for purchase. For contractor customers: Jaquar dealer near project city shown. |



# 44.3 Affiliate Programme Setup — Step by Step

- Sign up at cuelinks.com — free, takes 5 minutes. Enter your website URL (archai.in — can use a placeholder during development). Account approved instantly or within 24 hours.
- In CueLinks dashboard: go to Campaigns → search 'Pepperfry' → Join campaign. Also join: Urban Ladder, Amazon, Nykaa Home, FabIndia Home if listed.
- Get your CUID (CueLinks publisher ID) from the dashboard. Add to your .env file as CUELINKS_CUID.
- Test a deep-link: use the archai_affiliate_links.py script with any Pepperfry product URL to generate a tracked affiliate URL. Click it yourself and verify it redirects correctly.
- For Amazon Associates: register at affiliate-program.amazon.in. Takes 1-2 days for approval. Your tracking tag will be something like 'archai-21'. Add as AMAZON_AFFILIATE_TAG to .env.
- For Urban Ladder: check urbanladder.com/affiliate or search VCommission.com for Urban Ladder campaign. Commission structure and programme terms visible after joining.
- Integrate into Track C output: when furniture plan is generated, each furniture item in the output JSON gets an affiliate_url field populated by the affiliate link generator. Frontend renders this as a 'Buy this' button.
- Monthly: check CueLinks and Amazon Associates dashboards for conversions and earnings. Optimise by tracking which items users click most.


# 44.4 materials_furniture DB Table — Complete Schema

| SQL — materials_furniture table (new table for furniture platform data)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>CREATE TABLE materials_furniture (<br>id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),<br>-- Identity<br>brand               TEXT NOT NULL,          -- 'IKEA', 'Pepperfry', 'Urban Ladder', 'Godrej Interio'<br>product_id          TEXT NOT NULL,          -- Brand's own SKU or article number<br>name                TEXT NOT NULL,          -- Product display name<br>category            TEXT NOT NULL,          -- 'Sofas' \| 'Beds' \| 'Dining Tables' \| 'Wardrobes' \| ...<br>sub_category        TEXT,                   -- 'L-shaped Sofa' \| 'King Bed' \| '6-Seater Dining' \| ...<br>-- Physical dimensions (in cm)<br>length_cm           NUMERIC,<br>width_cm            NUMERIC,<br>height_cm           NUMERIC,<br>depth_cm            NUMERIC,               -- for wardrobes, shelving<br>seat_height_cm      NUMERIC,               -- for chairs, sofas<br>dimensions_raw      TEXT,                  -- raw dimension string as scraped<br>-- Style and appearance<br>style_tag           TEXT,                  -- 'Scandinavian' \| 'Modern' \| 'Traditional' \| 'Industrial'<br>colour_description  TEXT,                  -- 'Walnut Brown' \| 'Grey' \| 'Off-White'<br>material_primary    TEXT,                  -- 'Solid Wood' \| 'Engineered Wood' \| 'Fabric' \| 'Metal'<br>finish_type         TEXT,                  -- 'Matte' \| 'Gloss' \| 'Natural' \| 'Lacquered'<br>-- Pricing<br>price_inr           INTEGER,               -- current selling price<br>mrp_inr             INTEGER,               -- MRP before discount<br>price_scraped_date  DATE,                  -- when price was last verified<br>-- ArchAI style archetype mapping<br>-- Which ArchAI style archetypes is this product suitable for?<br>suitable_archetypes TEXT[],                -- ['scandinavian','modern_minimal','budget_neutral']<br>finish_tier         TEXT,                  -- 'basic' \| 'mid_range' \| 'premium' \| 'luxury'<br>-- Room suitability<br>suitable_rooms      TEXT[],                -- ['living_room','master_bedroom','study']<br>-- Platform links<br>product_url         TEXT,                  -- Direct product URL on platform<br>affiliate_url       TEXT,                  -- Affiliate-tracked URL (CueLinks/Admitad)<br>affiliate_network   TEXT,                  -- 'cuelinks_pepperfry' \| 'amazon_associates' \| 'none'<br>commission_pct      NUMERIC,               -- Expected commission % on purchase<br>image_url           TEXT,                  -- Product image URL<br>-- Availability<br>available_cities    TEXT[],                -- IKEA: ['Mumbai','Bengaluru','Hyderabad']. Pepperfry: ['all']<br>is_active           BOOLEAN DEFAULT TRUE,  -- Set false if product discontinued<br>-- Meta<br>source              TEXT,                  -- 'pepperfry_scrape' \| 'ikea_api' \| 'manual'<br>created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),<br>updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),<br>UNIQUE(brand, product_id)<br>);<br>-- Index for Track C furniture selection queries<br>CREATE INDEX idx_furniture_category       ON materials_furniture(category);<br>CREATE INDEX idx_furniture_style          ON materials_furniture USING GIN(suitable_archetypes);<br>CREATE INDEX idx_furniture_rooms          ON materials_furniture USING GIN(suitable_rooms);<br>CREATE INDEX idx_furniture_finish_tier    ON materials_furniture(finish_tier);<br>CREATE INDEX idx_furniture_price          ON materials_furniture(price_inr);<br>CREATE INDEX idx_furniture_brand          ON materials_furniture(brand); |
| --- |



# 44.5 Track C Integration — How Furniture Links Appear in Output
When Track C generates the furniture plan (Step C4), each room's furniture list is now enriched with platform links. Here is what the Track C output JSON looks like with platform integration:


| Track C output — furniture plan with affiliate links (sample)<br>──────────────────────────────────────────────────────────────────────────────────────────<br>{<br>'room': 'living_room',<br>'furniture_plan': [<br>{<br>'item_type': 'sofa',<br>'sub_type': '3_seater',<br>'style_archetype': 'warm_contemporary',<br>'position': { 'x': 2.1, 'y': 1.5, 'rotation': 0 },<br>'dimensions': { 'length_cm': 220, 'width_cm': 85, 'height_cm': 80 },<br>'recommended_products': [<br>{<br>'brand': 'Pepperfry',<br>'name': 'Valtorta 3 Seater Sofa in Amber Brown',<br>'price_inr': 28490,<br>'product_url': 'https://www.pepperfry.com/...',<br>'affiliate_url': 'https://linksredirect.com/?cid=YOUR_CUID&url=...',<br>'commission_pct': 6.0,<br>'image_url': 'https://ii1.pepperfry.com/...',<br>'style_match_score': 0.92,<br>'size_fit': 'exact',   // exact \| close \| approximate<br>},<br>{<br>'brand': 'Urban Ladder',<br>'name': 'Hendrix 3 Seater Sofa in Beige',<br>'price_inr': 42000,<br>'product_url': 'https://www.urbanladder.com/...',<br>'affiliate_url': 'https://...',<br>'commission_pct': 5.0,<br>'image_url': '...',<br>'style_match_score': 0.89,<br>'size_fit': 'close',<br>}<br>],<br>'colour_guidance': 'Warm amber or cognac tones complement the warm off-white wall palette.',<br>'placement_notes': 'North-facing wall. Coffee table 400mm clearance in front.',<br>},<br>// ... more furniture items<br>]<br>} |
| --- |



# 44.6 Script Inventory — What Was Delivered

| Script file | Purpose | Run when |
| --- | --- | --- |
| archai_scraper_ikea.py | Scrapes IKEA India furniture catalogue via internal search API. Outputs ikea_products.json + .csv | Week 1 of data collection. Re-run monthly. |
| archai_scraper_pepperfry.py | Scrapes Pepperfry furniture categories via Selenium. Extracts name, SKU, price, style, URL. Optional: visits each product page for dimensions. | Week 2. Re-run monthly for price updates. |
| archai_scraper_asian_paints.py | Scrapes Asian Paints colour catalogue via Selenium. Extracts shade names, codes, RGB. Calculates LRV automatically. | Week 4. Re-run quarterly when new shades are added. |
| archai_scraper_indiamart.py | Scrapes IndiaMART for current market prices of steel, cement, tiles, paint, MEP materials. Used to calibrate BOQ rates. | Monthly. Run with --city ahmedabad, --city surat etc. |
| archai_db_seed_materials.py | Reads scraped JSON files and seeds the PostgreSQL materials tables (materials_paint, materials_furniture, standards_boq_rates). | After every scraping run — seeds the DB. |
| archai_affiliate_links.py | Generates affiliate-tracked URLs for Pepperfry, Urban Ladder, and Amazon products. Can process a full product JSON file in bulk. | Run after seeding DB — enriches product URLs with affiliate tracking. |



| To run the full data collection pipeline on your local machine:<br>1. pip install selenium webdriver-manager requests beautifulsoup4 pandas psycopg2-binary python-dotenv<br>2. Install Chrome browser and ChromeDriver (webdriver-manager handles this automatically)<br>3. Set DATABASE_URL, CUELINKS_CUID, AMAZON_AFFILIATE_TAG in .env<br>4. python archai_scraper_ikea.py<br>5. python archai_scraper_pepperfry.py<br>6. python archai_scraper_asian_paints.py<br>7. python archai_scraper_indiamart.py --city ahmedabad<br>8. python archai_db_seed_materials.py --type furniture --file data/ikea_products.json<br>9. python archai_db_seed_materials.py --type furniture --file data/pepperfry_products.json<br>10. python archai_db_seed_materials.py --type paint --file data/asian_paints_colours.json<br>11. python archai_db_seed_materials.py --type boq_rates --file data/indiamart_prices_ahmedabad.json<br>12. python archai_affiliate_links.py --bulk data/pepperfry_products.json |
| --- |


---

<!-- FILE 22: ArchAI_QB_BlockB_Q19-30.docx -->

# ArchAI_QB_BlockB_Q19-30.docx

**ArchAI — V1/V2 Question Bank**
**Block B — Your Plot  |  Questions 19–30**
*Full 6-Layer Format: Tone · AI Wording (EN/HI/GU) · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block is all about your plot — the piece of land where your home will be built. We cover 12 questions.<br>WHY THESE QUESTIONS MATTER:<br>Your plot is the single biggest input in the entire design. Every column, beam, room, and drawing starts from your plot's shape, size, location, and soil. Getting this right — and locking it in — is the most important part of this whole process.<br>WHAT WE WILL COVER:<br>•  Q19 — How big is your plot? (length and width)<br>•  Q20 — Is it a regular rectangle or an unusual shape?<br>•  Q21 — Which direction does the road face?<br>•  Q22 — What is the soil like? (Do you have a soil test?)<br>•  Q23 — Is there an existing structure to demolish?<br>•  Q24 — Are there trees to preserve?<br>•  Q25 — Is the plot flat or does it slope?<br>•  Q26 — How wide is the road in front?<br>•  Q27 — Are there buildings on the sides?<br>•  Q28 — Do you know the FSI/FAR allowed?<br>•  Q29 — Any borewell or water table concerns?<br>•  Q30 — Is the area flood-prone?<br>⏱  Estimated time: 5–8 minutes  \|  All plot fields are LOCKED after the Confirmation Form — so take your time here.<br>If you don't know some answers (soil type, FSI) — no problem. I'll use safe defaults and flag what needs to be confirmed before construction starts. |
| --- |




| Q19 | What are the dimensions of your plot? (length × width — feet or metres, whichever you know) | V1 | NUM | plot.length_m plot.width_m | CRITICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Purposeful and calm — this is the most important number in the whole conversation. Don't rush it.<br>English:<br>Alright — let's start with the most important question of this whole conversation. How big is your plot? Just give me the length and width — feet or metres, whichever is easier. (If you have the sale deed or layout plan nearby, that's the most accurate source.) |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Alright — let's start with the most important question of this whole conversation. How big is your plot? Just give me the length and width — feet or metres, whichever is easier. (If you have the sale deed or layout plan nearby, that's the most accurate source.) | ठीक है — अब सबसे ज़रूरी सवाल। आपका प्लॉट कितना बड़ा है? लंबाई और चौड़ाई बताइए — फ़ीट में या मीटर में, जो आपको पता हो। (अगर सेल डीड या लेआउट प्लान पास में हो तो सबसे सटीक जानकारी मिलेगी।) | ઠીક છે — હવે સૌથી મહત્ત્વનો સવાલ. તમારો પ્લોટ કેટલો મોટો છે? લંબાઈ અને પહોળાઈ જણાવો — ફૂટ કે મીટરમાં, જે સહેલું હોય. (સેલ ડીડ કે લેઆઉટ પ્લાન પાસ હોય તો સૌથી સચોટ માહિતી મળશે.) |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Gives dimensions in feet e.g. '30 × 45' | Converts to metres: 9.14 × 13.72m. Confirms: 'So that's 30 × 45 feet — about 9 × 14 metres. Correct?' | plot.length_m=9.14 plot.width_m=13.72 plot.unit_entered=feet | Column grid generated. FSI calc. All 18 structural drawings sized. Entire layout algorithm seeded. | This is the foundation of all cost estimates. Affects BOQ by ±30% if wrong. |
| Gives dimensions in metres e.g. '12 × 18' | Stores directly. Confirms: '12 × 18 metres — that's about 40 × 60 feet, roughly 2,160 sqft of plot. Sound right?' | plot.length_m=12 plot.width_m=18 | Same as above. | Same as above. |
| Gives area only e.g. '3,600 sqft' | Cannot proceed with area alone. Asks for shape: 'Got it — 3,600 sqft. Can you give me the rough shape? Like 40 × 90 feet, or more square like 60 × 60?' | plot.area_sqft=3600 plot.dimensions=pending | Area stored as provisional. Layout algorithm waits for L×W. | No cost estimate until dimensions confirmed. |
| Gives in gaj / sq yard e.g. '120 gaj' | Converts: 120 sq yd = 100.3 sqm. Clarifies shape: 'So about 100 square metres. Is it roughly square, or more of a rectangular plot?' | plot.area_sqm=100.3 plot.unit_entered=gaj | Shape clarification needed before proceeding. | Approximate BOQ only until shape confirmed. |
| Doesn't know exactly | AI: 'No problem — do you have the registration documents or a layout plan? Even a rough guess helps. We can always confirm later.' Accepts estimate with a flag. | plot.length_m=estimated plot.data_confidence=low | Sanity check flag raised. Advisory to confirm before construction. | All cost estimates shown as ±20% range until confirmed. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User gives one number only (e.g. '40 feet') | 'Is that the length, or the width? And what's the other dimension?' | Both dimensions are required. One number could be either axis. |
| Unit is ambiguous (just numbers, no feet/metres) | 'Just to confirm — is that in feet or metres? 30 × 45 metres would be a very large plot!' | 30 × 45 metres = 1,350 sqm. 30 × 45 feet = 125 sqm. Wildly different designs. |
| Dimensions seem implausibly small (under 20 sqm) | 'That seems quite small — just checking, is that in metres or feet? Or is this for a single flat in a building?' | SAN_PLOT_001 fires. Could be a unit error. |
| Dimensions seem very large (over 5,000 sqm) | 'That's a large plot — about the size of 5 tennis courts! Just confirming that's correct before we proceed.' | SAN_PLOT_002 fires. Could be an error. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Entering dimensions now vs waiting for exact survey**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Proceed with design immediately | －  If estimate is slightly off, locked field must use free change (Strike 1) |
| ＋  AI can give cost estimates right away | －  Very inaccurate dimensions can cause rework of all drawings |
| ＋  Most homeowners know their approximate plot size |  |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always use the dimensions from your sale deed or registered layout plan. If you're estimating, round down slightly — it's better to design for slightly less space and have a pleasant surprise than to design for more and find the home doesn't fit. Always get a survey done before construction starts. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q20 | Is your plot a regular rectangle, or does it have an unusual shape — like an L, triangle, or cut corner? | V1 | MCQ | plot.shape | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Matter-of-fact with a touch of curiosity — unusual shapes are interesting, not a problem.<br>English:<br>Most plots are simple rectangles — but quite a few have a cut corner, an L-shape, or an angle because of how roads meet. Is your plot a regular rectangle, or does it have any unusual shape? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Most plots are simple rectangles — but quite a few have a cut corner, an L-shape, or an angle because of how roads meet. Is your plot a regular rectangle, or does it have any unusual shape? | ज़्यादातर प्लॉट सीधे आयताकार होते हैं — लेकिन कुछ के कोने कटे होते हैं, या L-शेप होती है। आपका प्लॉट बिल्कुल सीधा आयत है, या उसमें कोई अलग शेप है? | મોટા ભાગના પ્લોટ સીધા લંબચોરસ હોય છે — પણ ઘણા પ્લોટના ખૂણા કપાયેલા હોય છે, અથવા L-આકાર હોય છે. તમારો પ્લોટ સીધો લંબચોરસ છે, કે કોઈ અલગ આકાર છે? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Regular rectangle | AI proceeds with standard layout algorithm. Most efficient use of plot. | plot.shape=rectangular | Simplest and most efficient layout. Column grid is straightforward. No shape penalty. | No extra cost. Most cost-efficient shape. |
| L-shaped plot | AI: 'L-shaped plots are common and work well — you often end up with a nice private courtyard in the inner corner.' Asks for rough dimensions of each wing. | plot.shape=L_shaped plot.shape_details=pending | Layout algorithm uses L-polygon. Inner corner often becomes garden/courtyard. Some structural spans may differ. | 5–10% more structural cost due to additional corner columns and non-standard spans. |
| Triangular / acute angle | AI: 'A triangular plot is a fun challenge! The sharp corner usually becomes a garden or feature point. I'll note this — we may need to do a more detailed survey before finalising.' Flags for professional survey. | plot.shape=triangular plot.survey_required=true | Track A layout algorithm uses simplified polygon. Professional survey strongly recommended before Track A runs. | 10–15% more complex. Wasted space in sharp corners. Custom structural design needed. |
| Cut corner (chamfered) | AI: 'A chamfered corner — very common in older layouts where roads meet at an angle. I'll factor in the exact cut. Can you tell me roughly how much is cut off — 1 metre? 2 metres?' | plot.shape=chamfered plot.chamfer_m=pending | Corner cut reduces effective area. Setback from chamfer edge needs to be verified with municipality. | Minor cost increase for non-rectangular boundary wall. |
| Irregular / odd shape | AI: 'An irregular plot — no problem, but I'll need a bit more detail to get it right. Do you have a survey sketch or can you describe the shape roughly?' Flags for manual input. | plot.shape=irregular plot.survey_required=true | Layout algorithm cannot auto-generate for irregular shapes. Manual intervention in Track A needed. | Surveyor cost (Rs. 3,000–8,000). Slightly higher structural cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'kind of irregular' | 'Can you tell me more — are two sides straight and one diagonal? Or more like a five-sided shape? A rough sketch description helps a lot.' | Irregular needs a polygon description to proceed. |
| User says 'L-shaped' but doesn't know dimensions of each wing | 'That's fine — give me a rough idea: is it like a big L (two equal wings) or a small notch cut into one corner? We'll confirm with a survey later.' | Wing dimensions affect structural span design. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Rectangular plot vs Non-rectangular plot**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Rectangular: Maximum usable area, simplest structural design, lowest cost, standard approval drawings | －  Rectangular: Can be more expensive to buy in prime areas |
| ＋  Non-rectangular: Often comes cheaper to buy, corners can become beautiful garden features, unique design opportunities | －  Non-rectangular: 5–15% more structural cost, some wasted space, survey needed before design, more complex approval |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If you're still choosing between plots, always prefer a rectangular or square plot for a home. Non-rectangular plots work but add cost and complexity. If you already have a non-rectangular plot — it's fine, we just need a proper survey before finalising the design. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q21 | Which side of your plot faces the road — is it the north, south, east, or west side? | V1 | MCQ | plot.road_facing_direction | IMPORTANT |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Curious and slightly exciting — orientation unlocks Vastu, sunlight, and room placement all at once.<br>English:<br>Which side of your plot faces the main road? North, south, east, or west? (If you're not sure, think about where the sun rises — that direction is East. The road facing East would be 'east-facing'.) |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Which side of your plot faces the main road? North, south, east, or west? (If you're not sure, think about where the sun rises — that direction is East. The road facing East would be 'east-facing'.) | आपके प्लॉट का कौन सा हिस्सा मेन रोड की तरफ है? उत्तर, दक्षिण, पूर्व, या पश्चिम? (अगर याद नहीं है, तो सोचें — सूरज जहाँ से उगता है वो पूर्व दिशा है।) | તમારા પ્લોટની કઈ બાજુ મુખ્ય રસ્તા તરફ છે? ઉત્તર, દક્ષિણ, પૂર્વ, કે પશ્ચિમ? (ખ્યાલ ન હોય તો — સૂરજ જ્યાંથી ઊગે એ પૂર્વ દિશા છે.) |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| North-facing (road on north side) | AI: 'North-facing — one of the best for Vastu and natural light. The front of your home will stay cool and bright without direct afternoon sun.' Confirms and proceeds. | plot.road_facing=north | Main entrance: north (Vastu ideal). Living room: south side gets good light. Kitchen: south-east. Vastu compliance easier. | No cost impact. Best orientation — no design compromises needed. |
| East-facing (road on east side) | AI: 'East-facing — excellent! Morning sunlight in the living areas, cool evenings. One of the best orientations for both Vastu and comfort.' | plot.road_facing=east | Main entrance: east (Vastu ideal). Bedrooms can face east for morning light. Kitchen: south-east. Good solar gain for solar panels. | No cost impact. Second-best orientation. |
| South-facing (road on south side) | AI: 'South-facing — not always the first choice for Vastu, but very manageable with the right design. I'll adjust the layout to handle the south sun carefully.' | plot.road_facing=south | Vastu: south entrance needs specific treatment (Vaastu dwara if strict). Heat gain on south facade — larger overhangs needed. North bedrooms cooler. | Slight cost increase for larger overhangs/shading on south facade (Rs. 8,000–20,000 approx). |
| West-facing (road on west side) | AI: 'West-facing — the afternoon sun will be strong on your front facade. I'll make sure the design handles that well — right materials, shading, and room placement.' | plot.road_facing=west | Afternoon heat gain on west facade is the main challenge. Living room should not face west. Master bedroom ideally east side. Vastu: west is neutral. | Insulated west wall or larger overhangs recommended (Rs. 12,000–25,000). Important in Ahmedabad's hot climate. |
| Not sure | AI: 'No problem — step outside and check where the sun is at around 8am. That direction is East. Your road is on which side relative to that?' Guides user through simple orientation check. | plot.road_facing=unknown requires_confirmation=true | Plot orientation marked as unconfirmed. Layout algorithm uses default (north) as placeholder. | No cost impact — just needs confirmation before drawings are finalised. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'not sure' or 'I think north' | 'A quick way to check: stand at your plot's main entrance gate and face the road. At 8am, if the sun is roughly on your left, you are facing north. If on your right, you are facing south.' | Orientation is a locked field. Best to confirm now. |
| Corner plot — two road sides | 'Interesting — a corner plot gives you two road-facing sides! Which is the main entry road (wider or more prominent)? I'll use that as the primary orientation.' | Corner plots allow two entrance options. Main entry road determines orientation classification. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**North/East facing vs South/West facing**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  North/East: Vastu preferred, cooler front facade, better natural light balance, morning sun in bedrooms | －  North/East: Can be pricier to buy in good areas, less of a design factor with modern construction |
| ＋  South/West: Often cheaper to buy, evening sun can be pleasant in living room, south light is bright year-round | －  South/West: Afternoon heat gain needs mitigation (cost), Vastu adjustments needed, west sun fades furniture and flooring faster |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>North or East facing is ideal — these are genuinely better for both comfort and Vastu. If you are choosing between plots, favour these orientations. If you already have a south or west plot, it is completely fine — we just design the shading and room placement accordingly. No orientation is a dealbreaker. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q22 | Do you know what the soil is like under your plot — is it hard, soft, or black cotton soil? Have you done a soil test? | V1 | MCQ | plot.soil_type plot.sbc_kpa plot.soil_test_done | TECHNICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Educational and calm — most users won't know this. Make it feel easy, not technical.<br>English:<br>This one's a bit technical, but it matters a lot for the foundation. Do you know what type of soil your plot has? For example — is it rocky and hard, normal sandy soil, or the dark/black crumbly kind (called black cotton soil)? And has anyone done a soil test on it? (If you don't know, just say so — I'll use a safe default.) |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| This one's a bit technical, but it matters a lot for the foundation. Do you know what type of soil your plot has? For example — is it rocky and hard, normal sandy soil, or the dark/black crumbly kind (called black cotton soil)? And has anyone done a soil test on it? (If you don't know, just say so — I'll use a safe default.) | यह थोड़ा तकनीकी सवाल है, लेकिन नींव के लिए बहुत ज़रूरी है। क्या आप जानते हैं आपके प्लॉट की मिट्टी कैसी है? जैसे — पत्थर जैसी सख्त, सामान्य रेतीली, या काली मिट्टी? और क्या मिट्टी परीक्षण (soil test) हुआ है? (अगर नहीं पता, तो बस बता दें — मैं सुरक्षित डिफ़ॉल्ट इस्तेमाल करूँगा।) | આ થોડો ટેક્નિકલ સવાલ છે, પણ પાયા માટે ખૂબ ઉપયોગી છે. શું તમે જાણો છો કે તમારા પ્લોટની જમીન કેવી છે? જેમ કે — પથ્થર જેવી સખ્ત, સામાન્ય રેતીઓ, કે કાળી માટી? અને કોઈ સોઈલ ટેસ્ટ કરાવ્યો છે? (ખ્યાલ ન હોય, તો બસ કહો — હું સાચો ડિફૉલ્ટ વાપરીશ.) |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Hard rock / murrum (rocky soil) | AI: 'Excellent — rock or murrum means a very shallow foundation, which saves cost. You're in good shape.' Stores high SBC value. | plot.soil_type=hard_rock plot.sbc_kpa=300+ | Isolated column footings, minimal depth (600mm). No raft needed. Fastest and cheapest foundation type. | Foundation cost 15–20% lower than soft soil. Saves Rs. 40,000–80,000 on a typical G+1. |
| Medium soil (normal sandy/gravel mix) | AI: 'Medium soil — the most common type. Standard foundation design works well.' Proceeds with medium SBC assumption. | plot.soil_type=medium plot.sbc_kpa=150 | Standard isolated footings at 1.2–1.5m depth. Most IS 456 designs assume this. Safe default. | Standard foundation cost. No premium. |
| Soft soil (filled, marshy, near lake/river) | AI: 'Soft soil needs a wider and deeper foundation — or sometimes a raft foundation. It's manageable, just needs careful design. I'll make sure the foundation spec is conservative.' Flags advisory. | plot.soil_type=soft plot.sbc_kpa=75 foundation_advisory=true | Wider footings or raft foundation. More steel and concrete in foundation. Soil test strongly recommended. | Foundation cost 25–40% higher than medium soil. Rs. 80,000–1,50,000 extra on a typical G+1. |
| Black cotton soil (dark, crumbly, swells in rain) | AI: 'Black cotton soil is tricky — it expands in the monsoon and shrinks in summer, which can crack a standard foundation. We'll need a special design for this.' Flags critical advisory. | plot.soil_type=black_cotton plot.sbc_kpa=50 foundation_advisory=critical | Under-reamed pile foundation or special raft. IS 2911 piling may be required. Soil test mandatory before proceeding. | Foundation cost 40–60% higher. Rs. 1,20,000–2,50,000 extra. Piling adds timeline 2–4 weeks. |
| Don't know / no soil test done | AI: 'That's very common — most people haven't done a soil test yet. I'll use medium soil as the safe default. I'll add a reminder to get a soil test done before foundation work starts — it costs Rs. 3,000–5,000 and can save lakhs.' | plot.soil_type=medium_assumed plot.soil_test_done=false soil_test_advisory=true | Design proceeds on medium soil assumption. Advisory flag raised. Cost estimates include soil test recommendation. | No cost impact now. But if actual soil is soft/black cotton — foundation cost will increase. Soil test is essential. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'I think it's normal soil' | 'When you say normal — is it sandy and dry, or does it get muddy in the rain? Any areas where the ground feels soft or spongy?' | Helps differentiate medium from soft soil without technical jargon. |
| User mentions water logging in the area | 'Does water sit on the plot after heavy rain, or does it drain away? Waterlogging usually means softer soil and a higher water table — both important for foundation design.' | Waterlogging = likely soft soil or high water table. Affects both foundation and waterproofing design. |
| User says soil test was done but doesn't have the report | 'No problem — if you find the report later, share the SBC value (Safe Bearing Capacity) — it'll be in kN/sqm or tonnes/sqm. For now I'll use medium soil as the safe default.' | SBC is the key number from a soil test. Even knowing the approximate value helps. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Getting a soil test now vs designing on assumption**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Soil test now: Accurate foundation design, no surprises during construction, saves potential cost overrun, Rs. 3,000–5,000 cost | －  Soil test now: Takes 1–2 weeks, small additional cost |
| ＋  Assumption (medium): Proceed with design immediately, no delay, works for most plots | －  Assumption: If soil is soft/black cotton, foundation will need redesign — cost and time overrun during construction (much worse) |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Get a soil test done before construction starts — always. It costs Rs. 3,000–5,000 and takes 1–2 weeks. It can save you Rs. 1–3 lakhs in foundation redesign during construction if the soil turns out to be soft. For the design phase, I'll use medium soil as the safe default — it's the most common and most conservative option. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q23 | Is there an existing building or structure on the plot that needs to be demolished first? | V1 | YES/NO | plot.has_existing_structure | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Matter-of-fact — demolition is normal, just needs to be planned for.<br>English:<br>Is there anything already built on this plot — an old house, a compound wall, a shed — that would need to come down before construction? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Is there anything already built on this plot — an old house, a compound wall, a shed — that would need to come down before construction? | क्या इस प्लॉट पर पहले से कुछ बना हुआ है — कोई पुराना मकान, दीवार, या शेड — जिसे गिराना होगा? | શું આ પ્લોટ પર પહેલેથી કંઈ બનેલું છે — જૂનું મકાન, દીવાલ, કે શેડ — જે તોડવું પડશે? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| No — empty plot | AI proceeds. No demolition needed. | plot.has_existing_structure=false | Construction can begin directly after site clearance. No extra approvals. | No demolition cost. |
| Yes — old house/structure | AI: 'Got it — I'll add demolition to the project plan. Do you have a rough idea of how large the existing structure is? And do you know if the municipality requires a demolition permit in your area?' | plot.has_existing_structure=true plot.existing_structure_type=building | Demolition permit check advisory raised. Site clearance timeline added. Debris removal cost noted in BOQ. | Demolition: Rs. 15,000–60,000 depending on size. Debris removal: Rs. 5,000–15,000. Permit: varies by municipality. |
| Yes — compound wall only | AI: 'Just the boundary wall — easy. That can usually come down in a day or two and doesn't need a permit in most areas.' | plot.has_existing_structure=true plot.existing_structure_type=compound_wall | Minor demolition. Usually no permit needed. Timeline impact minimal. | Demolition cost Rs. 5,000–15,000. |
| Yes — old well or underground structure | AI: 'An old well or underground structure needs careful handling — Vastu aside, it needs to be properly filled and certified safe before we build over it.' | plot.has_existing_structure=true plot.existing_structure_type=underground | Well filling advisory. Structural clearance needed before foundation in that area. May require local authority certification. | Well filling: Rs. 8,000–25,000. Additional time: 1–2 weeks. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User isn't sure if demolition needs a permit | 'In most Gujarat municipalities, demolition of a structure above a certain size needs a demolition notice filed with the municipality. I'll flag this in the project advisory — your contractor can confirm the local requirement.' | Demolition permit rules vary by municipality. Better to check than be stopped mid-demolition. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If demolition is needed — plan it into your timeline and budget before the construction start date. Don't assume it'll be quick. Old foundations sometimes run deeper than expected and can delay the new foundation work. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q24 | Are there any trees on the plot that you want to keep? | V1 | YES/NO | plot.has_trees_to_preserve | WARM |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Light and appreciative — trees are lovely. Frame this positively.<br>English:<br>Any trees on the plot that you'd like to keep? A big old tree can actually be a beautiful feature in a home — but it changes where we can place certain structural elements. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Any trees on the plot that you'd like to keep? A big old tree can actually be a beautiful feature in a home — but it changes where we can place certain structural elements. | क्या प्लॉट पर कोई पेड़ है जिसे आप रखना चाहते हैं? एक बड़ा पेड़ घर में बहुत सुंदर लग सकता है — बस उसके आसपास कुछ बातें ध्यान में रखनी होती हैं। | પ્લોટ ઉપર કોઈ વૃક્ષ છે જે તમે રાખવા માગો છો? એક જૂનું મોટું ઝાડ ઘરમાં ખૂબ સુંદર લાગી શકે છે — બસ તેની આસપાસ ડિઝાઇનમાં ધ્યાન રાખવું પડે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| No trees to preserve | AI proceeds normally. No tree constraint in layout. | plot.has_trees=false | Full plot area available for layout algorithm. | No cost impact. |
| Yes — want to keep a tree | AI: 'Lovely — I'll mark the tree position as a preserve zone. No structural element will be placed within 3 metres of the trunk, and the layout will work around it.' | plot.has_trees=true plot.tree_preserve_zone=true | 3m exclusion zone around tree trunk in layout algorithm. May affect column grid in that zone. Tree can become a landscape feature in Track C. | Minor layout efficiency reduction. May need a small beam span adjustment near tree. Landscaping cost may decrease (tree already there). |
| Yes — might need to remove some | AI: 'If you need to remove a tree, check with your municipality first — many trees above a certain girth need a tree cutting permit (sometimes called a Tree Authority NOC). I'll add this to the advisory list.' | plot.tree_removal_required=true plot.tree_permit_advisory=true | Permit advisory raised. Tree cutting without permission can be fined in many Gujarat cities. Layout proceeds on assumption of removal. | Tree cutting permit: Rs. 500–2,000 per tree. Timeline: 4–12 weeks in some municipalities. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants to keep a tree but doesn't know where it is on the plot | 'Do you know roughly how far it is from the plot boundaries — like is it in the centre, near a corner, or close to where the house will be?' This helps place the exclusion zone. | Need approximate tree position to create exclusion zone in layout. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If you have a large, healthy tree — keep it. A mature tree in a courtyard or garden adds far more value (financial and emotional) than the small layout efficiency it costs. Just mark its position accurately so the design accounts for it from day one. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q25 | Is your plot flat, or does it slope? If it slopes, which way — and roughly how much? | V1 | MCQ | plot.slope_type plot.slope_direction | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Curious and practical — slopes are common and interesting to work with.<br>English:<br>Is your plot flat and level, or does it slope? Sloped plots are actually quite common — and sometimes they lead to very interesting split-level or stepped designs. If it slopes, can you tell me which direction and roughly how steep? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Is your plot flat and level, or does it slope? Sloped plots are actually quite common — and sometimes they lead to very interesting split-level or stepped designs. If it slopes, can you tell me which direction and roughly how steep? | आपका प्लॉट समतल है, या उसमें ढलान है? ढलान वाले प्लॉट पर कई बार बेहतरीन स्प्लिट-लेवल डिज़ाइन बन सकती है। अगर ढलान है, तो कौन सी दिशा में और कितनी है? | તમારો પ્લોટ સપાટ છે, કે ઢોળાવ છે? ઢોળાવ વાળા પ્લોટ ઉપર ક્યારેક ખૂબ સુંદર સ્પ્લિટ-લેવલ ડિઝાઇન થઈ શકે છે. ઢોળાવ હોય, તો ક્યા દિશામાં અને કેટલો છે? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Flat and level | AI proceeds normally. Standard site preparation assumed. | plot.slope_type=flat | Standard site layout. No retaining walls. No split-level design needed. | No extra site development cost. |
| Gentle slope (less than 1 metre across plot) | AI: 'A gentle slope — easy to handle with standard plinth levelling. Nothing to worry about.' | plot.slope_type=gentle plot.slope_m=0.5 | Minor site levelling in plinth. Drainage direction specified. No retaining wall. | Levelling cost Rs. 8,000–20,000 depending on plot size. |
| Moderate slope (1–2 metres across plot) | AI: 'A moderate slope — this actually gives us some design options. We can level the entire plot, or use the slope creatively with a split-level entrance or a basement on the downhill side.' | plot.slope_type=moderate plot.slope_m=1.5 | Retaining wall likely needed on one side. Split-level design option available. Drainage must flow away from building. | Retaining wall + levelling: Rs. 40,000–90,000. Split-level design may save some cost. |
| Steep slope (over 2 metres) | AI: 'A steep slope — that's quite significant and opens up some really interesting design options, but also needs careful engineering. I'll flag this for special attention in Track A.' | plot.slope_type=steep plot.slope_m=3+ special_engineering=true | Significant retaining walls. Possible stepped foundation. May need geotechnical review. Drainage is critical. | Site development cost Rs. 1,00,000–3,00,000+. Needs specialist structural input. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'a little slope' but can't quantify | 'Roughly — if you poured water at one end of the plot, would it just trickle slowly to the other end (gentle slope), or rush quickly (steep slope)? Or would it barely move (almost flat)?' | Helps classify slope without requiring a level survey. |
| User mentions water drainage problems | 'Does water collect anywhere on the plot during rain? Waterlogging on a sloped plot usually means the drainage is going the wrong way — important to fix in the site design.' | Drainage direction on sloped plots is a critical site engineering input. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Flat plot vs Sloped plot**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Flat: No retaining walls, lower site development cost, straightforward design | －  Flat: Less dramatic design opportunity, drainage must be actively designed |
| ＋  Sloped: Can create split-level homes (visually interesting), basement on downhill side costs less, natural drainage if slope goes away from building | －  Sloped: Retaining wall cost, more complex site engineering, higher risk of drainage/erosion issues if not designed well |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If you have a choice, a gently sloped plot sloping away from the home is actually ideal — natural drainage, lower waterproofing risk. A flat plot is the simplest. Avoid plots that slope towards neighbours or roads without a clear drainage plan. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q26 | How wide is the road in front of your plot — roughly? (10 feet, 20 feet, 30 feet, or wider?) | V1 | MCQ | plot.road_width_m | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Quick and factual — most users know this roughly. Keep it brief.<br>English:<br>One quick one — how wide is the road in front of your plot? You don't need to measure it. A rough idea is fine: is it a narrow lane (less than 20 feet), a standard residential road (20–30 feet), or a wider main road? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| One quick one — how wide is the road in front of your plot? You don't need to measure it. A rough idea is fine: is it a narrow lane (less than 20 feet), a standard residential road (20–30 feet), or a wider main road? | एक छोटा सवाल — आपके प्लॉट के सामने की सड़क कितनी चौड़ी है? नापने की ज़रूरत नहीं — बस अंदाज़ा बताइए: क्या यह एक छोटी गली है, सामान्य रेज़िडेंशियल रोड, या बड़ी मेन रोड? | એક ટૂંકો સવાલ — તમારા પ્લોટ સામેનો રસ્તો કેટલો પહોળો છે? માપવાની જરૂર નથી — અંદાજ આપો: નાની ગલી, સામાન્ય રહેણાક રોડ, કે પહોળો મેઈન રોડ? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Narrow lane (under 6m / 20ft) | AI: 'A narrow lane — this affects the FSI rules in most municipalities. I'll use the conservative FSI for narrow roads.' Flags vehicle access advisory. | plot.road_width_m=4.5 | Lower FSI allowance (GDCR: narrow road = lower FSI). Vehicle turning radius may restrict parking design. Delivery and construction access advisory. | Potentially lower permissible built-up area. May limit floors. Check with AUDA/AMC. |
| Standard road (6–9m / 20–30ft) | AI: 'A standard residential road — works well for most residential designs. No special constraints.' | plot.road_width_m=7.5 | Standard FSI applies. Normal parking design. No special access issues. | No impact on cost or FSI. |
| Wide road (9–12m / 30–40ft) | AI: 'A wider road — good news on the FSI front. Wider roads typically allow higher FSI in most Gujarat municipalities.' | plot.road_width_m=10.5 | Higher FSI may be permissible. Better natural light on front facade. Easier construction access. | Potentially more built-up area permitted. More design flexibility. |
| Main arterial road (over 12m / 40ft+) | AI: 'A major road — great FSI allowance, but I'll check if there are any commercial zone rules that apply to your plot. Also, road noise may be a factor for bedrooms facing the front.' | plot.road_width_m=15+ | Maximum FSI likely applicable. Noise advisory for front-facing bedrooms. Double glazing or acoustic glass suggestion. | Noise mitigation cost if front bedrooms: Rs. 15,000–40,000 for acoustic windows. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User doesn't know the road width | 'That's fine — can you tell me if two cars can pass each other on that road comfortably? If yes, it's at least 20 feet wide. If one car has to wait, it's probably under 20 feet.' | Simple practical test to estimate road width without measuring. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>Road width is a fact, not a choice — but it's worth knowing because wider roads mean higher permissible built-up area in most Gujarat municipalities. If you're still choosing between two plots of the same size, the one on the wider road will often allow you to build more. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q27 | Are there buildings right next to your plot on any side — and if so, how close are they? | V1 | MCQ | plot.adjacent_structures | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and observational — help the user think about what's around them.<br>English:<br>What's around your plot? Are there buildings on one or more sides — a neighbour's house, a compound wall, a commercial building? And roughly how close are they to your plot boundary? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| What's around your plot? Are there buildings on one or more sides — a neighbour's house, a compound wall, a commercial building? And roughly how close are they to your plot boundary? | आपके प्लॉट के आसपास क्या है? किसी तरफ कोई इमारत है — पड़ोसी का घर, दीवार, या दुकान? और वो आपकी बाउंड्री से कितनी दूर हैं, अंदाज़न? | તમારા પ્લોટ આસપાસ શું છે? કોઈ બાજુ ઈમારત છે — પડોશીનું ઘર, દીવાલ, કે દુકાન? અને એ તમારી સીમાથી કેટલી દૂર છે, આશરે? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Open on all sides | AI: 'Open on all sides — great! Maximum light, ventilation, and design freedom.' No adjacency constraints. | plot.adjacent_structures=none | Maximum window placement freedom. All setbacks from own boundary only. No fire separation concerns. | No cost impact. Best scenario. |
| One side built up | AI: 'One built-up neighbour — common in most residential areas. I'll make sure no important windows face that side and the setback is maintained.' | plot.adjacent_structures=one_side | Window placement avoids blank wall face. Privacy screening on that side. Standard setback maintained. | Possible privacy screen or higher compound wall on adjacent side: Rs. 5,000–15,000. |
| Two or more sides built up | AI: 'Two or more neighbours — very common in dense urban areas. I'll be careful about natural light on those sides and make sure the layout brings light from the open sides.' | plot.adjacent_structures=multiple_sides | Natural light strategy becomes important. Skylights or light wells may be suggested. Ventilation must be designed from open sides. | Skylight or light well if needed: Rs. 15,000–40,000. Important for interior comfort. |
| Shares a wall with neighbour (party wall) | AI: 'A shared party wall — I'll flag this. It needs a mutual agreement with your neighbour, and the municipality usually requires notification. I'll add this to the advisory list.' | plot.adjacent_structures=party_wall party_wall_advisory=true | Q107 conditional unlocked. Party wall agreement advisory. Fire separation rules check. Cannot place windows on party wall side. | Party wall agreement: legal cost varies. No structural extra cost if wall already exists. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User mentions a very tall building next to them | 'How tall is the neighbouring building — roughly? A tall building on the south or west side can actually help shade your home from harsh afternoon sun. On the north or east, it might reduce morning light in those rooms.' | Tall adjacent buildings affect natural light strategy and sometimes reduce ventilation. Important for Track C interior natural light calculations. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>No recommendation — this is a fact about your plot. But if you're choosing between plots: open sides on the south and west are valuable in Ahmedabad's climate — they can be shaded by your own overhangs and landscaping. Open on the north and east brings the best light. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q28 | Do you know what FSI (Floor Space Index) is allowed on your plot? If not, I can calculate it from your city rules. | V1 | MCQ | plot.fsi_known plot.fsi_value | EDUCATIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Educational — most users don't know FSI. Explain briefly, make it feel easy.<br>English:<br>One slightly technical question — do you know what the FSI or FAR is allowed for your plot? FSI basically tells you how much total floor area you're allowed to build relative to your plot size. For example, an FSI of 1.8 on a 100 sqm plot means you can build up to 180 sqm total across all floors. If you don't know — no problem, I'll calculate it from your city and road width. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| One slightly technical question — do you know what the FSI or FAR is allowed for your plot? FSI basically tells you how much total floor area you're allowed to build relative to your plot size. For example, an FSI of 1.8 on a 100 sqm plot means you can build up to 180 sqm total across all floors. If you don't know — no problem, I'll calculate it from your city and road width. | एक थोड़ा तकनीकी सवाल — क्या आपको पता है आपके प्लॉट पर FSI कितना मिलेगा? FSI का मतलब है — आप प्लॉट के मुकाबले कितना फ्लोर एरिया बना सकते हैं। मसलन, 100 sqm प्लॉट पर FSI 1.8 है तो आप 180 sqm तक बना सकते हैं। नहीं पता? कोई बात नहीं — मैं आपके शहर और रोड की चौड़ाई से खुद कैलकुलेट कर लूँगा। | એક ટેક્નિકલ સવાલ — શું તમને ખ્યાલ છે તમારા પ્લોટ ઉપર FSI કેટલો મળશે? FSI એટલે — પ્લોટ સામે કેટલો ફ્લોર એરિયા બાંધી શકાય. ઉદાહરણ: 100 sqm પ્લોટ ઉપર FSI 1.8 હોય તો 180 sqm સુધી બાંધી શકો. ખ્યાલ ન હોય? વાંધો નહીં — હું તમારા શહેર અને રોડ વિડ્થ પરથી ગણી આપીશ. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Knows FSI (e.g. '1.8') | AI stores directly and calculates max permissible area. 'Great — FSI 1.8 on your 108 sqm plot means you can build up to 194 sqm across all floors. Your planned G+1 design will use about 180 sqm — you're within limits.' | plot.fsi_value=1.8 plot.fsi_known=true | Maximum permissible BUA calculated. Sanity check against planned floors. If over FSI: alert raised immediately. | Critical — exceeding FSI means approval rejection. |
| Knows FAR (same as FSI) | AI: 'FAR and FSI are the same thing — thanks! Storing as FSI.' Same as above. | plot.fsi_value=FAR_value | Same as above. | Same as above. |
| Doesn't know | AI: 'No problem — I'll calculate from your city (Ahmedabad GDCR) and road width (7.5m). Based on those, your plot likely has an FSI of around 1.8.' Calculates from CountryStandards DB. | plot.fsi_known=false plot.fsi_calculated=true plot.fsi_value=1.8 (auto) | Calculated FSI used for design. Advisory: confirm with AUDA/AMC before approval drawings. | No cost impact. Advisory to verify before approval submission. |
| Knows it's been increased / TDR / premium FSI | AI: 'Interesting — premium FSI or TDR can significantly increase what you can build. Can you tell me the total permissible FSI including the premium?' Stores premium FSI. | plot.fsi_value=premium plot.fsi_type=premium_tdr | Higher permissible BUA. More floors or larger floor plates possible. Approval drawings must reflect premium FSI source. | TDR/premium FSI often has an upfront cost to acquire. Significantly increases buildable area. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'I don't know but my builder told me I can do G+3' | 'Good to know! If your builder has checked with the municipality, I'll trust that. I'll just cross-check the BUA against your plot size and FSI rules — if G+3 fits, great. If not, I'll flag it early before any money is spent on approvals.' | Builder may have checked FSI. But always verify with calculation — mistakes here are expensive. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>You don't need to know FSI — I'll calculate it. But if you do know it, please share it because it directly limits how much you can build. Never assume you can build more floors just because others nearby have done so — FSI violations get caught at the approval stage. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q29 | Is there a borewell on the plot, or do you know if the water table is high in that area? | V1 | YES/NO | plot.has_borewell plot.water_table_note | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Calm and informational — borewell and water table are practical concerns, not alarming ones.<br>English:<br>Two related questions about water: Is there an existing borewell on the plot — one you want to keep? And do you know if the water table is high in that area? (Meaning — if you dig down, do you hit water quickly?) Both affect the foundation and drainage design. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Two related questions about water: Is there an existing borewell on the plot — one you want to keep? And do you know if the water table is high in that area? (Meaning — if you dig down, do you hit water quickly?) Both affect the foundation and drainage design. | पानी से जुड़े दो सवाल: क्या प्लॉट पर कोई बोरवेल है जिसे आप रखना चाहते हैं? और क्या वहाँ पानी का स्तर ऊँचा है? (यानी — ज़मीन खोदने पर जल्दी पानी आ जाता है?) दोनों नींव और ड्रेनेज डिज़ाइन को प्रभावित करते हैं। | પાણી વિશે બે સવાલ: પ્લોટ ઉપર કોઈ બોરવેલ છે જે તમે રાખવા માગો છો? અને ત્યાં વૉટર ટેબલ ઊંચો છે? (એટલે — જમીન ખોદવામાં જલ્દી પાણી આવે?) બંને ફાઉન્ડેશન અને ડ્રેનેઝ ડિઝાઇન ઉપર અસર કરે છે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| No borewell, water table normal | AI proceeds normally. Standard waterproofing assumed. | plot.has_borewell=false plot.water_table=normal | Standard foundation depth. Standard waterproofing. No special drainage. | No additional cost. |
| Borewell present — wants to keep it | AI: 'Got it — I'll mark the borewell position so no structural element is placed over it, and we design easy access for maintenance.' | plot.has_borewell=true plot.borewell_keep=true | Borewell position exclusion zone in layout. Maintenance access path designed. Pump room location in site plan. | No extra structural cost. Pump room: Rs. 5,000–10,000 if new. |
| High water table (water hits quickly when digging) | AI: 'A high water table means we need to be careful about the foundation depth and especially waterproofing. No basement recommended. I'll specify extra waterproofing in the foundation and sub-floor.' | plot.water_table=high plot.water_table_advisory=true | No basement recommendation. Foundation waterproofing upgraded. Sub-floor drainage layer specified. Waterproofing spec in Track D. | Extra waterproofing cost: Rs. 25,000–60,000. No basement saves excavation cost. |
| Area is known for seasonal water table rise | AI: 'Seasonal high water table — common in many Ahmedabad areas near old lake beds or river areas. I'll design for the worst-case (monsoon) water table level.' | plot.water_table=seasonal_high | Conservative waterproofing for monsoon level. Foundation drainage blanket specified. Advisory raised. | Rs. 15,000–40,000 extra waterproofing. Worth every rupee. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User mentions their neighbours had water issues during construction | 'Very useful to know. Do you know what the issue was — did water seep into the foundation pit, or was it post-construction leakage? Both are different problems but both matter.' | Foundation seepage vs post-construction leakage have different solutions. Helps narrow down the waterproofing spec. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If you know or suspect a high water table — tell me now. It's much cheaper to design for it upfront (Rs. 25,000–60,000) than to deal with a wet foundation or flooded pit during construction (Rs. 1,00,000+ and significant delays). |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q30 | Is the plot in a low-lying or flood-prone area? Does water collect near it during heavy monsoon? | V1 | YES/NO | plot.flood_risk plot.plinth_height_mm | SAFETY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Calm and safety-oriented — flooding is a real risk in many areas. Be matter-of-fact, not alarming.<br>English:<br>Last plot question — is the area around your plot known to flood or waterlog during heavy monsoon? Or is your plot lower than the road level? This affects how high we build the plinth (the raised base of the home), which is one of the simplest and cheapest flood protections. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Last plot question — is the area around your plot known to flood or waterlog during heavy monsoon? Or is your plot lower than the road level? This affects how high we build the plinth (the raised base of the home), which is one of the simplest and cheapest flood protections. | आखिरी प्लॉट सवाल — क्या आपके प्लॉट के आसपास का इलाका भारी बारिश में जलभराव के लिए जाना जाता है? या आपका प्लॉट सड़क से नीचे है? इससे तय होता है कि हम प्लिंथ (घर का ऊँचा आधार) कितना ऊँचा बनाएंगे। | છેલ્લો પ્લોટ સવાલ — શું ભારે ચોમાસામાં તમારા પ્લોટ આસપાસ પૂર કે જળભરાવ થાય છે? અથવા તમારો પ્લોટ રોડ કરતાં નીચો છે? આ નક્કી કરે છે કે ઘરનો ચોતરો (plinth) કેટલો ઊંચો બનાવવો. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| No flood risk, plot is above road | Standard plinth height (450mm above road level — NBC minimum). No special measures. | plot.flood_risk=false plot.plinth_height_mm=450 | Standard plinth. Standard drainage. No flood protection advisory. | No extra cost. |
| Mild waterlogging in heavy rain | AI: 'Mild waterlogging is manageable — I'll raise the plinth to 600mm and make sure the drainage slopes away from the home. Usually solves it completely.' | plot.flood_risk=mild plot.plinth_height_mm=600 | Plinth raised to 600mm. Drainage grading slopes away from structure. Step at entrance. | Plinth raise: Rs. 8,000–15,000 extra fill and step. Worth it. |
| Known flood-prone area | AI: 'A flood-prone area needs careful planning. I'll raise the plinth to at least 750mm — possibly higher depending on local flood levels — and design the drainage to handle the worst monsoon year, not the average one.' | plot.flood_risk=high plot.plinth_height_mm=750 | High plinth. Retaining wall at plot boundary if needed. Sump and pump for drainage. No basement. All electrical points above flood level. | Plinth + drainage: Rs. 25,000–50,000 extra. Flood claim avoidance is worth significantly more. |
| Plot is lower than road level | AI: 'A plot below road level is a significant drainage challenge — water naturally flows into it. I'll design a positive drainage solution, likely with a retaining wall at the boundary and a plinth well above road level.' | plot.flood_risk=below_road plot.plinth_height_mm=900+ | Plinth well above road. Boundary retaining wall with weep holes. Sump pump. All car park drainage carefully designed. | Boundary wall + drainage: Rs. 60,000–1,20,000 extra. Essential — not optional. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'not sure about flooding' | 'Have you visited the plot during or just after a heavy monsoon rain? Or can you ask the neighbours — they'll know within two minutes.' Local knowledge is the most reliable source for flood history. | Best flood data source is local residents or the plot owner's history. |
| User mentions plot is below road but 'builder said it's fine' | 'A builder saying it's fine without a specific drainage plan is a yellow flag. It IS manageable — but only with the right design. Let me make sure the drainage and plinth plan is explicitly specified in the drawings so the builder has no ambiguity.' | Below-road plots need explicit drainage design. 'It'll be fine' is not a design specification. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Standard plinth (450mm) vs Raised plinth (600mm+) in flood-risk areas**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Standard plinth: Lower cost, fewer steps at entrance (accessibility benefit), less fill material | －  Standard plinth in flood-risk area: One bad monsoon can flood ground floor — damage cost Rs. 2–10 lakhs easily |
| ＋  Raised plinth: Flood protection, lower insurance risk, peace of mind during monsoon, mandatory in many flood-risk zones | －  Raised plinth: More steps at entrance (accessibility concern for elderly — combine with ramp), slightly more fill cost |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>In any area with even mild waterlogging history: always raise the plinth to at least 600mm. The cost is Rs. 8,000–15,000. The cost of one flooded ground floor — furniture, flooring, appliances, repair — is Rs. 2–10 lakhs. This is the single highest-ROI precaution in the entire project. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 23: ArchAI_QB_BlockC_Q31-46.docx -->

# ArchAI_QB_BlockC_Q31-46.docx

**ArchAI — V1/V2 Question Bank**
**Block C — The Building  |  Questions 31–46**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block is about the building itself — how big, how many floors, how many rooms, and what your budget is. These are the questions that define the physical scope of your home. 16 questions total.<br>WHY THESE QUESTIONS MATTER:<br>Every answer in this block directly determines the structural design — column grid, beam spans, foundation depth, staircase design, and the total cost estimate. All fields in this block are LOCKED after the Confirmation Form. Think of this as the contract between you and ArchAI about what you are actually building.<br>WHAT WE WILL COVER:<br>•  Q31 — How many floors? (G+0, G+1, G+2...)<br>•  Q32 — Do you want provision for an extra floor in the future?<br>•  Q33 — How many bedrooms?<br>•  Q34 — Do you need a master bedroom with an attached bathroom?<br>•  Q35 — How many bathrooms total?<br>•  Q36 — Open kitchen or closed kitchen?<br>•  Q37 — Separate dining room or combined with living?<br>•  Q38 — Do you want a pooja/prayer room?<br>•  Q39 — Do you need a utility/washing area?<br>•  Q40 — Do you want a dedicated study or home office?<br>•  Q41 — Do you want a storeroom?<br>•  Q42 — Do you need servant/caretaker quarters?<br>•  Q43 — Garage or covered parking? How many vehicles?<br>•  Q44 — What is your overall construction budget?<br>•  Q45 — Is the budget flexible or a strict limit?<br>•  Q46 — Do you want a usable terrace or rooftop area?<br>⏱  Estimated time: 8–12 minutes  \|  ALL fields in this block are LOCKED after confirmation — these define what you are building.<br>If you are unsure about any room — add it. It is far easier to remove a room from the layout than to add one after the design is confirmed. |
| --- |




| Q31 | How many floors do you want to build? (Ground floor only, G+1, G+2, or G+3?) | V1 | MCQ | building.floor_count | EXCITING |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Exciting and affirming — this is the moment the scale of the project becomes real.<br>Now for the fun part — how big are we building? Are you thinking just a ground floor, or ground plus one or two floors above? Most families with a plot your size typically build G+1 or G+2. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Now for the fun part — how big are we building? Are you thinking just a ground floor, or ground plus one or two floors above? Most families with a plot your size typically build G+1 or G+2. | अब मज़ेदार हिस्सा — हम कितना बड़ा बना रहे हैं? क्या सिर्फ ग्राउंड फ्लोर, या ऊपर एक-दो मंज़िल भी? आपके जैसे प्लॉट के लिए ज़्यादातर परिवार G+1 या G+2 बनाते हैं। | હવે મઝેદો ભાગ — આપણે કેટલું મોટું બાંધીએ છીએ? ફક્ત ભોંયતળ, કે ઉપર એક-બે મજલા પણ? તમારા જેવા પ્લોટ માટે મોટા ભાગના પરિવારો G+1 કે G+2 બાંધે છે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| G+0 (ground floor only) | AI: 'A single-floor home — compact and easy to maintain. All rooms on one level, which is also great for elderly family members.' Checks if family has elderly (Q6). | building.floor_count=1 | Single slab. No staircase. Simpler foundation. All rooms on ground level. Accessibility is automatic. | Lowest construction cost. Typically Rs. 1,800–2,800/sqft for mid-range finish. |
| G+1 (ground + 1 floor) | AI: 'G+1 is the most popular choice — good separation between floors, room to grow, and still manageable construction cost.' | building.floor_count=2 | Two slabs. One staircase. Foundation designed for 2 floors. Good bedroom/living separation. | Most common. Rs. 2,000–3,200/sqft total including both floors. |
| G+2 (ground + 2 floors) | AI: 'G+2 gives you a lot of space — three full floors. I'll make sure the structural design handles it properly with IS 13920 ductile detailing for your seismic zone.' | building.floor_count=3 | Three slabs. IS 13920 ductile detailing mandatory in Zone III+. Staircase more prominent in layout. More structural steel. | 10–15% more structural cost vs G+1 due to ductile detailing. |
| G+3 or more | AI: 'G+3 and above — that's a substantial building! I'll apply the full IS 13920 ductile frame detailing, and we may need a structural engineer to certify the design. Let me also check your FSI — make sure we're within the limits.' | building.floor_count=4+ | Full IS 13920 ductile frame. Foundation likely needs more depth. FSI check critical. Staircase and lift provision advisory. | Significantly higher structural cost. Professional structural engineer review advisory. Lift shaft provision strongly suggested. |
| Not sure yet | AI: 'No problem — tell me about your family and budget, and I'll suggest what makes the most sense for your plot and situation.' | building.floor_count=pending | Design cannot proceed until floor count is confirmed. AI suggests based on family size + plot area + budget. | Cannot estimate until confirmed. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'depends on FSI' | 'Great thinking — I'll calculate the FSI for your plot and tell you how many floors are permitted. Then you can decide based on what's actually allowed.' | FSI limits the number of floors. Better to know this before deciding. |
| User says 'my neighbour built G+3, so I can too' | 'Your neighbour's G+3 doesn't guarantee you can do the same — FSI rules can change, plots can have different road widths, and some G+3 buildings may have been built without full approval. Let me calculate your specific FSI.' | FSI must be verified per plot. Neighbour comparison is not a reliable guide. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**G+0 vs G+1 vs G+2**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  G+0: Lowest cost, no stairs (accessibility), fastest to build, easy maintenance | －  G+0: Limited total area, no room to grow without demolishing and rebuilding |
| ＋  G+1: Best value — good space separation, most popular, resale-friendly | －  G+1: Staircase takes space on each floor (approx 40–60 sqft) |
| ＋  G+2: Maximum space on same plot, good for large or joint families, higher rental income potential | －  G+2: Higher structural cost, more maintenance, lift advisory if elderly present |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For a typical 4-person family on a 100–200 sqm plot with a mid-range budget: G+1 is almost always the right choice. It gives great space separation (living downstairs, bedrooms upstairs), fits comfortably within most FSI limits, and offers the best cost-to-space ratio. G+2 only if family is 6+ or you need a rental unit. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q32 | Would you like the foundation designed to support an extra floor in the future — even if you don't build it now? | V1 | YES/NO | building.provision_extra_floor | HIGH VALUE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Forward-thinking and advisory — this is one of the best value decisions in the entire project.<br>Here's one of the best investments you can make in this project. Would you like the foundation designed to support one extra floor above what you're building now — even if you never actually build it? The cost difference upfront is small. The cost to strengthen a foundation later is enormous. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Here's one of the best investments you can make in this project. Would you like the foundation designed to support one extra floor above what you're building now — even if you never actually build it? The cost difference upfront is small. The cost to strengthen a foundation later is enormous. | यह इस पूरे प्रोजेक्ट में सबसे अच्छा निवेश हो सकता है। क्या आप चाहते हैं कि नींव इस तरह बने कि भविष्य में एक और मंज़िल जोड़ी जा सके — भले ही आप अभी न बनाएं? अभी का फर्क बहुत कम है। बाद में नींव मज़बूत करने का खर्च बहुत ज़्यादा। | આ આખા પ્રોજેક્ટમાં સૌથી સારું રોકાણ હોઈ શકે. શું તમે ઇચ્છો છો કે પાયો એ રીતે બને કે ભવિષ્યમાં એક મજલો વધારી શકાય — ભલે અત્યારે ન બાંધો? અત્યારે ખર્ચ ઘણો ઓછો. પછી ફાઉન્ડેશન મજબૂત કરવાનો ખર્ચ ઘણો વધારે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — design for extra floor | AI: 'Smart choice. I'll overdesign the foundation and columns for the extra load. Adds roughly Rs. 15,000–22,000 to your foundation cost. Best money you'll spend in this project.' | building.provision_extra_floor=true | Foundation deeper and wider for extra floor load. Column reinforcement slightly increased. Future floor addition becomes straightforward. | Rs. 15,000–22,000 extra now. Saves Rs. 3,50,000–8,00,000 if you add a floor later. |
| No — just design for current floors | AI: 'Understood — I'll design exactly for the floors you're building. Just keep in mind that adding a floor later would need major structural work.' | building.provision_extra_floor=false | Foundation sized for current floors only. If future floor is ever added, full structural assessment and strengthening required. | Lower upfront cost. But future floor addition would cost Rs. 3.5L–8L+ in structural strengthening alone. |
| Not sure | AI: 'My strong suggestion is yes — the cost is small and the optionality is priceless. But it's your call. Want me to show you the cost difference?' | building.provision_extra_floor=pending → follow-up | AI presents cost comparison. Most users say yes once they see the numbers. | See cost comparison in Pros/Cons below. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks 'how much more exactly?' | 'On a typical G+1 home in Ahmedabad, the extra foundation provision costs Rs. 15,000–22,000. That's about 0.5% of your total project cost for unlimited optionality on your biggest asset.' | Cost anchoring helps users make the decision quickly. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**With extra floor provision vs Without**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  WITH: Rs. 15,000–22,000 upfront — cheapest insurance you'll ever buy | －  WITH: Rs. 15,000–22,000 more now (fraction of project cost) |
| ＋  Family grows unexpectedly — you just start building, no structural worry | －  Slightly more concrete and steel in foundation and columns |
| ＋  Plot value increases with G+2 potential vs G+1-only foundation | －  WITHOUT: Lower upfront cost by this small amount |
| ＋  Zero visible difference in current construction or appearance | －  If you're absolutely certain you'll never add a floor (health, finances) — marginal saving |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Say YES. This is the single highest-ROI decision in the entire project. Rs. 18,000 average extra cost now. Rs. 3.5–8 lakh savings if you ever add a floor. 99% of users who decline this later wish they hadn't. The only exception: if you are absolutely certain this is your final configuration and budget is critically tight. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q33 | How many bedrooms do you need? | V1 | NUM | rooms.bedroom_count | CORE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Warm and practical — the bedroom count is the heart of the BHK decision. Make it feel natural.<br>How many bedrooms are you thinking? This is what people usually mean when they say 2BHK, 3BHK, 4BHK — the number of bedrooms. Think about everyone who needs their own room now, plus any guests you regularly host. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| How many bedrooms are you thinking? This is what people usually mean when they say 2BHK, 3BHK, 4BHK — the number of bedrooms. Think about everyone who needs their own room now, plus any guests you regularly host. | कितने बेडरूम चाहिए? यही तो 2BHK, 3BHK, 4BHK का मतलब होता है। अभी सबको जो अलग कमरा चाहिए, और नियमित मेहमानों के बारे में भी सोचें। | કેટલા બેડરૂમ જોઈએ? આ જ 2BHK, 3BHK, 4BHK નો મતલબ છે. અત્યારે દરેકને જે અલગ ઓરડો જોઈએ, અને નિયમિત મહેમાનો પણ ધ્યાનમાં રાખો. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 1 bedroom | AI: 'A 1BHK — great for a couple or a single person. Efficient and easy to maintain.' | rooms.bedroom_count=1 | Layout: 1 bedroom + living + kitchen + 1 bathroom. Compact footprint. Single floor usually adequate. | Most compact and affordable. Approx Rs. 12–18L for 450–600 sqft G+0. |
| 2 bedrooms | AI: 'A 2BHK — good for a small family or a couple with one child. I'll make sure both bedrooms feel spacious.' | rooms.bedroom_count=2 | 2 bedrooms + living + dining + kitchen + 2 bathrooms. Standard layout. Fits well on smaller plots. | Most common entry-level family home. Rs. 20–35L for 700–900 sqft. |
| 3 bedrooms | AI: 'A 3BHK — the most popular configuration for a family of 4. Master bedroom with attached bath, two other bedrooms sharing a common bathroom.' | rooms.bedroom_count=3 | 3 bedrooms + living + dining + kitchen + 2–3 bathrooms. Standard Indian family layout. Staircase needed for G+1. | Most popular. Rs. 35–60L for 1,200–1,500 sqft G+1. |
| 4 bedrooms | AI: 'A 4BHK — good for a larger family or a joint family setup. I'll make sure each floor has its own bathroom cluster.' | rooms.bedroom_count=4 | 4 bedrooms often split across floors. 2–3 bathrooms. Larger plot needed (typically 150+ sqm) for comfortable layout. | Rs. 55–90L for 1,800–2,200 sqft G+1 or G+2. |
| 5+ bedrooms | AI: 'Five or more bedrooms — that's a large home! Let me ask a few more questions to understand the layout before we design this. Is this for a joint family, or partly for rental?' | rooms.bedroom_count=5+ | Large home — likely multi-floor. Joint family or mixed-use likely. Layout algorithm needs clarification on clustering. | Large project. Rs. 90L+ depending on scope. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'maybe 3 or 4, not sure' | 'If you're between 3 and 4, I'd suggest deciding based on this: is there a specific person who needs a room that the 3BHK doesn't account for? Or is the 4th bedroom for guests? A guest room is a luxury — a family member's room is a necessity.' | Helps user make a practical decision rather than aspirational one. |
| User says 'as many as possible' | 'I love the ambition! But let me work with your plot size and budget to figure out what's realistically possible. Fitting too many bedrooms on a small plot usually means all of them end up too small. Quality over quantity — shall we work through the numbers?' | Too many rooms on a small plot = all rooms undersized. Guide user to the right number. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**3BHK vs 4BHK on a 150 sqm plot**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  3BHK: Roomier bedrooms (all 130+ sqft), bigger living area, better natural light per room, lower cost | －  3BHK: Guest has to share a room; limits to 3 private spaces |
| ＋  4BHK: Extra room for guests, in-laws, or future child; higher resale value; more flexibility | －  4BHK on 150 sqm plot: Bedrooms get cramped (some may be under 100 sqft); living area may shrink; layout feels tight |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Match bedrooms to actual people who need them, not aspirational extras. A 3BHK with spacious rooms is better than a 4BHK where all rooms feel small. On a 150 sqm plot: 3BHK is the sweet spot. On 200 sqm+: 4BHK works comfortably. Guest rooms are a luxury — not essential if budget is tight. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q34 | Do you want the master bedroom to have its own attached bathroom? | V1 | YES/NO | rooms.master_bedroom.has_attached_bath | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and confirming — attached master bath is very common in India. Confirm quickly.<br>Should the master bedroom have its own attached bathroom — so the main couple doesn't share the common bathroom with the rest of the family? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Should the master bedroom have its own attached bathroom — so the main couple doesn't share the common bathroom with the rest of the family? | क्या मास्टर बेडरूम का अपना अटैच्ड बाथरूम होना चाहिए — ताकि बाकी परिवार के साथ शेयर न करना पड़े? | શું માસ્ટર બેડરૂમને પોતાનો અટૅચ્ડ બાથરૂમ જોઈએ — જેથી ઘરના બાકી લોકો સાથે શૅર ન કરવો પડે? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — attached master bath | AI: 'Standard and smart — I'll design the master bedroom with its own bathroom. The plumbing riser for this will be on the master bedroom wall.' Stores as true. | rooms.master_bedroom.has_attached_bath=true | Plumbing riser positioned on master bedroom wall. Master bedroom placed internally (not on road-facing wall) for privacy. Bathroom counts as part of total bathroom count. | Standard cost. Plumbing riser already included. No extra cost vs a common bathroom in the same area. |
| No — all share a common bathroom | AI: 'Understood — all bathrooms will be common. This works well if the family is small or everyone's schedule is spread out.' | rooms.master_bedroom.has_attached_bath=false | Master bedroom can be placed more flexibly. Common bathroom cluster designed. Total bathroom count may reduce. | Slightly lower plumbing cost (one less riser branch). Minimal saving — Rs. 8,000–15,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'yes, and also a separate dressing area' | 'A dressing area in the master — great idea. I'll note that. It can be a walk-in wardrobe alcove or a separate dressing room depending on your available space.' | Dressing area is a Track C design detail. Stored as a preference, not a structural room. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Attached master bath vs All common bathrooms**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Attached: Privacy for the main couple, no morning rush conflict, standard expectation in Indian homes, better resale value | －  Attached: One extra plumbing riser, takes slightly more space from master bedroom |
| ＋  Common only: Slightly lower cost, simpler plumbing, more bathroom area per person if bathrooms are large | －  Common only: Morning schedule conflicts in families with children; lower resale value perception |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always include an attached bathroom for the master bedroom. It is the single most expected feature in Indian home design — its absence noticeably reduces resale value and daily comfort. The extra cost is marginal (one plumbing riser). |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q35 | How many bathrooms in total — including the master attached bathroom and any common ones? | V1 | NUM | rooms.bathroom_count | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and slightly educational — many users undercount bathrooms. Help them think it through.<br>How many bathrooms in total — counting the master bedroom's attached one (if you want it) and any shared ones for the other bedrooms? A good rule of thumb: one bathroom for every 1–2 bedrooms, plus one near the entrance for guests. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| How many bathrooms in total — counting the master bedroom's attached one (if you want it) and any shared ones for the other bedrooms? A good rule of thumb: one bathroom for every 1–2 bedrooms, plus one near the entrance for guests. | कुल कितने बाथरूम — मास्टर का अटैच्ड और बाकी बेडरूम के लिए शेयर्ड मिलाकर? एक अच्छा फॉर्मूला: हर 1–2 बेडरूम पर एक बाथरूम, और एक गेस्ट टॉयलेट। | કુલ કેટલા બાથરૂમ — માસ્ટરનો અટૅચ્ડ અને બીજા બેડરૂમ માટે શૅર્ડ મળીને? એક સારો ગૉ: દર 1–2 બેડરૂમ ઉપર એક બાથરૂમ, અને એક ગૅસ્ટ ટૉઇલેટ. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 1 bathroom | AI: 'One bathroom for the whole home — works for a 1BHK or a couple. Morning rush could be tight if you have kids.' | rooms.bathroom_count=1 | Single plumbing riser. Simple MEP_WS drawing. Compact home likely. | Lowest plumbing cost. Approx Rs. 40,000–65,000 for one full bathroom. |
| 2 bathrooms | AI: 'Two bathrooms — one attached to master, one common. Works well for a 3BHK family of 4.' | rooms.bathroom_count=2 | Two plumbing risers. One on master bedroom wall, one on shared bathroom wall. Standard 3BHK layout. | Standard. Each full bathroom Rs. 40,000–80,000 depending on fitting quality. |
| 3 bathrooms | AI: 'Three bathrooms — very comfortable for a larger family or 4BHK. Master attached + one common upstairs + one near entrance.' | rooms.bathroom_count=3 | Three risers. Upper floor gets 2 bathrooms. Ground floor guest WC or utility bath. | Good comfort level. Common in 4BHK G+1 homes. |
| 4+ bathrooms | AI: 'Four or more bathrooms — this is a larger home. I'll make sure the plumbing risers are positioned efficiently so we don't crisscross pipes across the slab.' | rooms.bathroom_count=4+ | Multiple risers — riser grouping important for MEP efficiency. Each floor should have its own riser cluster. | Each bathroom adds Rs. 40,000–80,000. Plumbing complexity increases with count. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User forgets to count guest WC | 'One more thought — do you want a small guest toilet near the main entrance for visitors? Just a WC and wash basin, no shower. Very convenient when guests visit and saves them from going to the bedroom bathrooms.' | Guest WC is often forgotten. It's a small room (20–25 sqft) but very practical. |
| User counts too few (e.g. 1 bathroom for 4 bedrooms) | 'That might feel tight in the mornings — especially if everyone leaves for school/work at the same time. Would you like to reconsider? Adding one more bathroom now is much easier than later.' | Bathroom count affects morning schedule. Help user think practically. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Standard bathroom count (1 per 2 bedrooms) vs Higher count (1 per bedroom)**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Standard: Lower cost, simpler plumbing, less maintenance | －  Standard: Potential morning congestion in larger families |
| ＋  Higher count: No morning rush, better resale value, each bedroom feels self-contained | －  Higher count: Each extra bathroom is Rs. 40,000–80,000 + plumbing riser cost |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For a 3BHK family of 4: 2 bathrooms (1 attached master + 1 common) is the minimum; 2.5 (add a guest WC) is ideal. For a 4BHK family of 5+: 3 bathrooms is the sweet spot. Never go below 1 bathroom per 3 bedrooms — it creates daily friction. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q36 | Do you want a closed kitchen (separate room with a door) or an open kitchen flowing into the living or dining area? | V1 | MCQ | rooms.kitchen.layout_type | LIFESTYLE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Lifestyle-oriented and curious — this is a real personal preference with real tradeoffs. Let the user think.<br>Kitchen style — this is a genuine lifestyle question. Do you want a closed kitchen — a separate room with a door, so cooking smells and sounds stay in the kitchen? Or an open kitchen — where the kitchen flows into the living or dining area, like you see in modern apartments? Both work. They just suit different cooking styles. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Kitchen style — this is a genuine lifestyle question. Do you want a closed kitchen — a separate room with a door, so cooking smells and sounds stay in the kitchen? Or an open kitchen — where the kitchen flows into the living or dining area, like you see in modern apartments? Both work. They just suit different cooking styles. | रसोई का तरीका — यह एक असली जीवनशैली का सवाल है। क्या आप बंद रसोई चाहते हैं — दरवाज़े वाला अलग कमरा? या ओपन किचन — जो लिविंग या डाइनिंग से जुड़ा हो? दोनों ठीक हैं — बस यह आपकी खाना पकाने की आदतों पर निर्भर करता है। | રસોઈ શૈલી — આ ખરેખર જીવનશૈલીનો સવાલ છે. શું તમારે બંધ રસોઈ જોઈએ — દરવાજો વાળો અલગ ઓરડો? અથવા ઓપન કિચન — જે લિવિંગ કે ડાઈનિંગ સાથે ભળ્યું હોય? બંને ઠીક છે — ફક્ત તમારી રસોઈ ટેવ ઉપર નિર્ભર. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Closed kitchen | AI: 'Closed kitchen — good choice for Indian cooking. Tadka smells, steam, and noise all stay contained. I'll design it with good ventilation and a service window to the dining area if you'd like.' | rooms.kitchen.layout_type=closed | Structural walls on all 4 sides. Ventilation shaft or external wall for exhaust. Standard beam spans. Service window optional. | Standard cost. Most common in Indian homes. |
| Open kitchen | AI: 'Open kitchen — great for a social cooking experience and modern look! Just keep in mind that Indian cooking (especially tadka) will fill the living area with smells and smoke. We'll need a powerful island exhaust or downdraft system.' | rooms.kitchen.layout_type=open | Wider structural span needed (beam instead of wall between kitchen and living). No full wall — open counter or island. Powerful exhaust mandatory. | Slightly higher structural cost for wider beam span. Exhaust system Rs. 8,000–25,000 more than standard. Open plan living area feels larger. |
| Semi-open (kitchen door but counter connects) | AI: 'A semi-open kitchen — the best of both worlds. A door you can close when cooking seriously, but an open counter or pass-through to the dining area for casual use. Popular choice.' | rooms.kitchen.layout_type=semi_open | Door + pass-through counter or window. Wall with opening. Standard structure. Counter design in Track C. | Standard structural cost. Counter/window detail is Track C design element. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'open kitchen but we cook a lot of Indian food' | 'Indian cooking — especially with tadka and deep frying — generates a lot of smoke and strong smells. An open kitchen with normal exhaust will spread that throughout the home. Are you okay with that, or would a semi-open kitchen with a good counter and closable door suit you better?' | Common conflict: desire for open plan vs Indian cooking reality. Help user make an informed choice. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Closed kitchen vs Open kitchen**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Closed: Contains smells/smoke/steam (critical for Indian cooking), quieter living area, easier to keep kitchen mess out of sight, lower structural cost | －  Closed: Feels isolated from the rest of the home, less social, not trendy |
| ＋  Open: Modern look, social cooking, makes home feel larger, better interaction with family while cooking | －  Open: Cooking smells fill entire home, requires powerful exhaust, spills and mess visible from living room, noise from cooking audible in living area |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For Indian cooking households: semi-open is the sweet spot. Closed door when cooking seriously, open counter for interaction. Full open kitchen works best for light cooking (quick meals, no heavy frying). If you love to cook elaborate Indian food daily, closed or semi-open will serve you far better. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q37 | Do you want a separate formal dining room, or combined with the living area? | V1 | MCQ | rooms.dining.combined_with_living | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and light — most Indian families combine these. Quick confirmation.<br>Dining area — do you want it as a separate defined room, or combined with the living room? Most Indian families combine them — it makes the space feel larger and more flexible. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Dining area — do you want it as a separate defined room, or combined with the living room? Most Indian families combine them — it makes the space feel larger and more flexible. | खाने की जगह — क्या अलग डाइनिंग रूम हो, या लिविंग रूम के साथ मिला हुआ? ज़्यादातर भारतीय परिवार मिला-जुला रखते हैं — जगह बड़ी लगती है। | ભોજન ઘર — શું અલગ ડાઈનિંગ રૂમ હોય, કે લિવિંગ સાથે ભળ્યું? મોટા ભાગના પરિવારો ભેગું રાખે — જગ્યા મોટી લાગે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Combined living + dining | AI: 'Combined — the most popular choice. One large social space. I'll zone it clearly in the layout so it functions as both without feeling cluttered.' | rooms.dining.combined_with_living=true | Single large living-dining space. Open beam span if open plan. Dining table placement in Track C. | Standard. Most efficient use of floor plate. |
| Separate dining room | AI: 'A separate dining room — good for formal entertaining. I'll carve out a defined dining room near the kitchen.' | rooms.dining.combined_with_living=false | Dedicated dining room walls. Extra room in room count. Typically 120–150 sqft. | Extra 120–150 sqft of construction cost. Approx Rs. 2–3L extra. |
| Dining niche (defined but open) | AI: 'A dining niche — defined by the floor or ceiling treatment but open to the living area. Very stylish and functional.' | rooms.dining.layout_type=niche | Track C design element — different flooring or ceiling to define the zone. No extra structural walls. | No extra structural cost. Track C design detail only. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we want a separate dining for formal occasions' | 'How often are these formal occasions — monthly, or a few times a year? A separate dining room is a significant space commitment. For infrequent formal use, a well-designed combined living-dining that can be dressed up for occasions is usually better value.' | Helps user calibrate: occasional formal use doesn't always justify a separate room. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Combined living-dining vs Separate dining room**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Combined: Larger feeling space, more flexible, lower cost, easier to supervise children | －  Combined: Dining mess visible from living area, less formal feeling |
| ＋  Separate: Formal entertaining feels special, dining mess doesn't affect living area, clear acoustic separation | －  Separate: Uses an extra room allocation (Rs. 2–3L), room may sit empty most of the day |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Combined living-dining is the right choice for 90% of Indian families. Only choose a separate dining room if you entertain formally at least once a month and have the plot area to spare. On plots under 150 sqm, a separate dining room often makes both rooms feel cramped. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q38 | Do you want a pooja room or a dedicated prayer space? | V1 | YES/NO | rooms.has_pooja_room | RESPECTFUL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Respectful and inclusive — this is a personal and culturally important question. Warm, never dismissive.<br>Do you want a dedicated pooja room or prayer space in your home? Even a small alcove or a dedicated corner works — but a proper room with its own door is something many families feel strongly about. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you want a dedicated pooja room or prayer space in your home? Even a small alcove or a dedicated corner works — but a proper room with its own door is something many families feel strongly about. | क्या आप घर में एक पूजा कक्ष या प्रार्थना कोना चाहते हैं? एक छोटा सा नुक्कड़ भी काम आ सकता है — लेकिन दरवाज़े वाला पूरा कमरा कई परिवारों के लिए ज़रूरी होता है। | ઘરમાં પૂજા ઓરડો કે પ્રાર્થના ખૂણો જોઈએ? એક નાની જગ્યા પણ ચાલે — પણ ઘણા પરિવારો માટે દરવાજો વાળો અલગ ઓરડો ખૂબ ઉપયોગી. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — full pooja room | AI: 'A pooja room with its own door — I'll make sure it's in the North-East corner of the home, which is the traditional Vastu position. Minimum 6×6 ft (36 sqft). Marble or granite flooring typically.' | rooms.has_pooja_room=true rooms.pooja_room.size=36+sqft | Dedicated room in NE zone (Vastu). Door specified. Marble/granite floor in Track C. Electrical point for deepak/lamp. Locked as a room count. | Approx Rs. 80,000–1,50,000 for a finished pooja room (flooring, door, lighting). |
| Yes — alcove or niche | AI: 'A pooja niche — nice and space-efficient. I'll design it as a built-in alcove, typically 2–3 ft deep, in the NE corner of the living room. No extra room count needed.' | rooms.has_pooja_room=true rooms.pooja_room.type=niche | Track C design element — built-in niche in living room NE corner. No structural room allocation. Marble shelf and mood lighting. | Rs. 8,000–25,000 for a finished pooja niche. Much lower cost than full room. |
| No — not needed | AI: 'Understood — no dedicated prayer space. Proceeding without one.' No further action. | rooms.has_pooja_room=false | No room allocated. No Vastu positioning concern for pooja room. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants pooja room but isn't sure about size | 'The minimum comfortable size for a pooja room is 6×6 feet (36 sqft) — enough for a mandir cabinet, space to stand and pray, and a small seating area. Some families go up to 8×8 or 10×10 for a full meditation space. What feels right for your family?' | Size is a Track C detail but helps layout algorithm allocate the right area. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Full pooja room vs Pooja niche**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Full room: Complete privacy for prayer, can accommodate family prayer together, door to keep sacred space separate, traditional and culturally preferred | －  Full room: Uses one room allocation (Rs. 80,000–1,50,000+), smaller homes may feel cramped |
| ＋  Niche: Much lower cost, no room allocation, still maintains dedicated prayer space, works well for nuclear families | －  Niche: Less private, no door, limited space for family prayers or festivals |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If Vastu is important to your family — always include at least a pooja niche in the NE corner. A full pooja room is ideal for joint families or families who pray together daily. For nuclear families with smaller budgets, a well-designed niche is completely sufficient and dignified. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q39 | Do you need a utility room or a dedicated area for washing and drying clothes? | V1 | YES/NO | rooms.has_utility | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and matter-of-fact — utility rooms are often undervalued. Make the case simply.<br>Do you want a utility area — a separate space for the washing machine, drying area, and maybe ironing? It doesn't have to be a big room. Even a 6×8 ft corner makes a huge difference to daily life. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you want a utility area — a separate space for the washing machine, drying area, and maybe ironing? It doesn't have to be a big room. Even a 6×8 ft corner makes a huge difference to daily life. | क्या आप एक यूटिलिटी एरिया चाहते हैं — वाशिंग मशीन, कपड़े सुखाने और प्रेस करने के लिए? बड़ा कमरा नहीं चाहिए। 6×8 फ़ीट का एक कोना भी रोज़ाना की ज़िंदगी में बहुत फर्क करता है। | શું ઉપયોગ ઓરડો જોઈએ — વૉશિંગ મશીન, કપડાં સૂકવવા, ઇસ્ત્રી? મોટો ઓરડો નહિ. 6×8 ફૂટ ખૂણો પણ રોજ-રોજ ખૂબ ઉપયોગી. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — dedicated utility room | AI: 'Utility room — one of the most underrated additions to any home. I'll add it near the kitchen with a washing point, drain, and drying rack provision.' | rooms.has_utility=true | Utility room near kitchen (service zone). Washing machine point (15A socket + drain). Clothes drying provision. Pet wash point if pets (Q9). | Approx Rs. 1.5–2.5L for a fully fitted utility room (plumbing, electrical, shelving). |
| Just a washing machine point in the bathroom | AI: 'A washing machine in the bathroom — common in flats. I'll note this. You lose bathroom space, and you'll need to carry wet clothes somewhere to dry. Are you sure a small utility niche isn't possible?' | rooms.has_utility=false rooms.washing_machine_location=bathroom | Washing machine point in bathroom. No dedicated drying area. Layout is simpler. | Lower cost. But long-term convenience is significantly lower. |
| No utility needed | AI: 'Understood — no utility area. I'll note this and we'll proceed.' | rooms.has_utility=false | No utility room. Washing and drying handled elsewhere. | No cost. But likely leads to ad-hoc solutions (clothes on balcony railings etc.). |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we have a washing machine in the bathroom' | 'That's common — but it means wet clothes have to travel through the home to dry somewhere. If there's any way to carve out even a 6×8 ft space near the kitchen, it would save you that daily friction. Want me to see if the layout allows it?' | Gently make the case for utility room without being pushy. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Dedicated utility room vs Washing machine in bathroom**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Utility: Dedicated space for all laundry tasks, keeps bathroom free, space for drying, ironing, cleaning supplies | －  Utility: Uses 50–60 sqft of floor area, extra plumbing point |
| ＋  Bathroom: No extra room needed, lower cost, simpler | －  Bathroom: Cramped, wet floors near WC, clothes must be carried to dry elsewhere, messy |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always include a utility area if your budget and plot allow. Even 48 sqft (6×8 ft) is enough. It is one of the most used spaces in a home and one of the least expensive to build. The only exception is a very compact 1–2 BHK where every sqft counts. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q40 | Do you want a dedicated study room or home office? | V1 | YES/NO | rooms.has_study | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and encouraging — WFH is now normal. Validate the need without overselling.<br>Do you want a dedicated study or home office — a room with a door you can close for calls and focused work? Even if not everyone works from home now, a study room is one of the most versatile spaces in a home. Kids use it, guests use it, and it doubles as a library or quiet corner. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you want a dedicated study or home office — a room with a door you can close for calls and focused work? Even if not everyone works from home now, a study room is one of the most versatile spaces in a home. Kids use it, guests use it, and it doubles as a library or quiet corner. | क्या आप एक अलग स्टडी रूम या होम ऑफिस चाहते हैं — एक कमरा जहाँ दरवाज़ा बंद करके शांति से काम कर सकें? यह सबसे versatile कमरा होता है — बच्चे पढ़ते हैं, मेहमान रहते हैं, और शांत कोना मिलता है। | ડૅડિકેટેડ સ્ટડી કે હોમ ઑફિસ જોઈએ — દરવાજો બંધ કરીને ધ્યાન-કેન્દ્રિત કામ? આ ઘરનો સૌથી flexible ઓરડો — બાળકો ભણે, મહેમાન રહે, શાંત ખૂણો. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — full study room | AI: 'A study room — great. I'll place it away from the living room so calls and music don't interfere with each other. Good natural light (east or north facing) preferred for a work room.' | rooms.has_study=true | Dedicated study room. Acoustic separation from living room preferred. East or north facing. Extra data conduit. 5A workstation circuit. | Approx Rs. 1.5–2.5L for a study room (same as any bedroom-sized room). |
| No — will use a bedroom corner | AI: 'Understood — a desk in the bedroom works for occasional use. Just keep in mind that mixing work and sleep in the same room can affect both productivity and sleep quality for some people.' | rooms.has_study=false | No dedicated study. Work-from-home happens in bedroom or living room. No acoustic provision. | No cost. But productivity and work-life separation suffers over time. |
| Maybe — depends on space | AI: 'Let's see what the layout allows. If there's space without squeezing the bedrooms, I'll include it. If not, I'll suggest a study niche instead — a defined work corner in the living room or a spare bedroom.' | rooms.has_study=tentative | Layout algorithm tries to fit study. Falls back to study niche if space is tight. | Study niche: Rs. 10,000–30,000 (built-in desk + shelving). Full room: Rs. 1.5–2.5L. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has kids in school | 'Do your children need a quiet place to study — away from the TV and family activity? A study room works for the whole family, not just WFH adults.' | Children's study needs are often the deciding factor. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Dedicated study room vs Study niche vs No study**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Full room: Complete acoustic privacy, door to close, doubles as guest room, kids' homework zone, work calls without disturbance | －  Full room: Uses one room allocation (Rs. 1.5–2.5L) |
| ＋  Niche: Low cost, still defined work zone, no room allocation needed | －  Niche: No door, household sounds intrude, not suitable for video calls |
| ＋  No study: Saves a room allocation and cost | －  No study: WFH becomes difficult, bedroom or living room overloaded |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If anyone in the family works from home more than twice a week OR if children are in school: always include a study room. It is the most flexible room in the house — guest room, study, home office, library. On tight budgets, a study niche (defined corner with built-in desk) is a good compromise. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q41 | Do you want a storeroom? | V1 | YES/NO | rooms.has_store | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Quick and light — storage is a relief for most families. Quick yes/no.<br>Do you want a storeroom — for suitcases, seasonal items, tools, and things you don't use daily but can't throw away? Most families say they don't need one — and then wish they had one within a year of moving in. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you want a storeroom — for suitcases, seasonal items, tools, and things you don't use daily but can't throw away? Most families say they don't need one — and then wish they had one within a year of moving in. | क्या आप एक स्टोर रूम चाहते हैं — सूटकेस, मौसमी सामान, और रोज़ काम न आने वाली चीज़ों के लिए? ज़्यादातर परिवार कहते हैं ज़रूरत नहीं — और एक साल बाद पछताते हैं। | સ્ટોર રૂમ જોઈએ — સૂટકેસ, સીઝનલ વસ્તુઓ, ઓઝારો? ઘણા કહે છે નહીં — અને ઘરમાં ગયા પછી ઈચ્છે છે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes | AI: 'Storeroom — excellent. I'll tuck it under the staircase if possible, which is usually wasted space anyway. Or as a dedicated room near the utility area.' Allocates minimum 4×5 ft. | rooms.has_store=true | Store room under staircase or utility adjacent. Minimum 20–35 sqft. Ventilation point. Latch lock. | Rs. 30,000–60,000 for a finished storeroom. Very low cost for the benefit. |
| No | AI: 'Understood. Just so you know — the under-staircase space usually becomes a storeroom anyway. I'll design it with that option in mind even if we don't call it a storeroom officially.' | rooms.has_store=false | Under-staircase space noted for informal storage. No dedicated store room in room count. | No cost. But under-staircase space will likely be used for storage anyway. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we're minimalists, we don't need storage' | 'Wonderful — I'll keep the home lean. I'll still design the under-staircase space with a door so it's there if you ever need it, but won't formally count it as a room.' | Even minimalists accumulate things. Under-stair store is a zero-cost addition. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always say yes to a storeroom — or at minimum, design the under-staircase space as a closeable store. It costs almost nothing extra (it's using otherwise wasted space) and eliminates one of the most common post-move complaints: 'We have nowhere to put things.' |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q42 | Do you need servant quarters or a caretaker's room? | V1 | YES/NO | rooms.has_servant_quarters | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Non-judgmental and practical — servant quarters are common in India. No value judgment either way.<br>Do you need a room for a domestic helper, caretaker, or watchman who will live in the home or on the premises? If yes, it's usually a small room near the service entrance — self-contained with its own basic bathroom. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you need a room for a domestic helper, caretaker, or watchman who will live in the home or on the premises? If yes, it's usually a small room near the service entrance — self-contained with its own basic bathroom. | क्या घर में रहने वाले नौकर, केयरटेकर, या चौकीदार के लिए एक कमरा चाहिए? अगर हाँ, तो यह आमतौर पर सर्विस एंट्रेंस के पास एक छोटा कमरा होता है — अपने बेसिक बाथरूम के साथ। | ઘરમાં રહેતા ઘરકામ-ઉઠ, સ્ઠળ, કે ચોકીદાર માટે ઓરડો જોઈએ? હા, તો સામાન્ય રીતે સર્વિસ ઍન્ટ્રી પાસે નાનો ઓરડો — પોતાના બેઝિક બાથરૂમ સાથે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes | AI: 'Servant quarters — I'll place it near the service entrance, ideally with independent access from outside. A small bedroom + basic WC + separate door. Privacy for both your family and theirs.' | rooms.has_servant_quarters=true | Small room 80–100 sqft near service zone. Own bathroom. Independent access. Locked as room count. | Rs. 1.5–2.5L for a finished servant room with basic bathroom. |
| No | AI: 'Understood — no servant quarters. Moving on.' | rooms.has_servant_quarters=false | No servant room. Service area may still have a wash basin point for domestic help use. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has elderly parents who need a live-in carer | 'For a live-in carer for elderly parents — the servant quarters design works perfectly. Ideally place it near the elderly person's bedroom for quick access at night.' | Carer room placement should be adjacent to elderly person's room, not just near service entrance. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Include servant quarters if you currently have or plan to have live-in domestic help. It provides dignity for the help and privacy for your family — an important consideration that is often overlooked. At Rs. 1.5–2.5L, it is a small cost for significant daily comfort. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q43 | Do you need covered parking? For how many cars and two-wheelers? | V1 | MCQ | parking.type parking.car_count parking.two_wheeler_count | CRITICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and decisive — parking is structural and must be decided now.<br>Parking — this one affects the structure, so let's nail it down. Do you need covered parking, and for how many vehicles? Also — any two-wheelers that need covered parking? (One car needs roughly 9×18 ft of space, including turning room.) |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Parking — this one affects the structure, so let's nail it down. Do you need covered parking, and for how many vehicles? Also — any two-wheelers that need covered parking? (One car needs roughly 9×18 ft of space, including turning room.) | पार्किंग — यह स्ट्रक्चर को प्रभावित करता है, इसलिए इसे अभी तय करना होगा। क्या आपको कवर्ड पार्किंग चाहिए, और कितनी गाड़ियों के लिए? दोपहिया गाड़ियों के लिए भी? (एक कार के लिए मुड़ने की जगह समेत लगभग 9×18 फ़ीट चाहिए।) | પાર્કિંગ — સ્ટ્રક્ચર ઉપર અસર — અત્યારે નક્કી. ઢાંકેલ પાર્કિંગ જોઈએ? કેટલી ગાડી? ટૂ-વ્હીલર? (1 ગાડી = આશરે 9×18 ફૂટ ફ.) |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 1 car, surface or stilt | AI: 'One car parking — I'll include it in the ground floor layout. A standard 9×18 ft covered space with access from the gate.' | parking.type=stilt_or_surface parking.car_count=1 | Ground floor or stilt parking bay. Gate and driveway in site plan. Column placement accounts for car turning radius. | Stilt parking adds structural complexity but no extra cost per sqft (replaces ground floor walls with columns). |
| 2 cars | AI: 'Two cars — a tandem (one behind the other) or side-by-side? Side-by-side needs a wider plot frontage (minimum 24 ft). Tandem is more common on narrower plots.' | parking.car_count=2 | Two bays — tandem or side by side. Driveway width increased. Turning radius checked. | Side-by-side: needs 24+ ft frontage. Tandem: needs 30+ ft depth. Both standard cost. |
| Basement parking | AI: 'Basement parking — adds significant cost and complexity. Excavation, waterproofing, ventilation, and ramp design. Are you sure this is necessary, or is stilt or surface parking an option?' | parking.type=basement | Major structural change. Excavation, basement slab, retaining walls, ramp, ventilation, waterproofing all added. | Rs. 3–8L extra for a single-car basement, depending on depth, soil, and waterproofing spec. |
| No car parking needed | AI: 'No car parking — noted. I'll use all the ground floor for living space. Do you want two-wheeler parking near the entrance instead?' | parking.car_count=0 | No parking bay. Maximum ground floor living area. Site plan shows two-wheeler stand if needed. | Maximum usable area. No structural parking provisions needed. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants EV charging in parking | 'Great — I'll add a 32A conduit from the DB to the parking bay. Rs. 800 now vs Rs. 6,000–12,000 later. Easy win.' Unlocks Q88 conditional. | EV charging is a MEP item. Linked to Q88. |
| User has a large SUV or pickup truck | 'Large vehicles (SUVs, MPVs) need a wider bay — 10×20 ft minimum vs 9×18 ft for a standard sedan. I'll size it correctly so you're not fighting to park every day.' | Standard parking bay dimensions don't fit all vehicles. Important to size correctly. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Stilt parking vs Surface parking vs Basement**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Stilt: Home above, protected from floods, maximises plot, modern look | －  Stilt: Ground floor height limited (2.4m min), columns visible in living, slightly less usable GF area |
| ＋  Surface: Lowest cost, simple, easy to add shade structure | －  Surface: Takes plot area, no upper floor possible above it (unless carport with roof slab) |
| ＋  Basement: Most cars fit, premium look, no stilt columns visible | －  Basement: Very expensive, high waterproofing risk, ramp takes 20–25 ft of plot depth, ventilation required |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Stilt parking is the best value for most Indian homes — it uses plot area that would otherwise be setback or driveway, it's structurally clean, and it's the most flood-resilient option. Only consider basement if you have a very small plot and must maximise ground coverage. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q44 | What is your overall construction budget for this home? | V1 | MCQ | project.budget_inr | SENSITIVE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Sensitive and anchoring — budget is personal. Don't make them feel judged. Give context.<br>Now — budget. This is the single number that makes everything else possible. What are you thinking for total construction cost? A rough range is completely fine. To give you some context: in Ahmedabad, mid-range construction currently runs around Rs. 2,000–2,800 per sqft — so a 1,500 sqft G+1 home runs Rs. 30–42 lakhs for the structure alone, before finishes. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Now — budget. This is the single number that makes everything else possible. What are you thinking for total construction cost? A rough range is completely fine. To give you some context: in Ahmedabad, mid-range construction currently runs around Rs. 2,000–2,800 per sqft — so a 1,500 sqft G+1 home runs Rs. 30–42 lakhs for the structure alone, before finishes. | अब — बजट। यही सब कुछ संभव बनाता है। कुल निर्माण लागत के लिए आप क्या सोच रहे हैं? एक अंदाज़ा भी ठीक है। सन्दर्भ के लिए: अहमदाबाद में mid-range निर्माण अभी Rs. 2,000–2,800 प्रति sqft है। | હવે — બજેટ. આ જ બધું શક્ય બનાવે. કુલ બાંધકામ ખર્ચ? અંદાજ ચાલે. સંદર્ભ: અમદાવાદ mid-range બાંધ. Rs. 2,000–2,800/sqft. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Under Rs. 20L | AI: 'Rs. 20L is quite tight for a full home. Let me understand better — is this for a small 1BHK G+0, or are you expecting to do some work yourself? I want to make sure I design something realistically achievable.' | project.budget_inr<2000000 | SAN_BUILD_001 fires. AI checks against built-up area × Rs. 1,800 minimum. Budget advisory raised if inadequate. | Budget below Rs. 1,800/sqft = below bare minimum. Design must be very compact. |
| Rs. 20–40L | AI: 'Rs. 20–40L — that's workable for a compact G+0 or small G+1 in mid-range finishes. I'll design for maximum value at this budget level.' | project.budget_inr=3000000 | Standard residential. Economy or mid-range finishes. Structural design standard. No premium features. | Feasible for 800–1,200 sqft G+0 or G+1 in mid-range. No luxury finishes. |
| Rs. 40–75L | AI: 'Rs. 40–75L — a solid mid-range budget. This gives us good flexibility on finishes and a comfortable 3–4BHK G+1.' | project.budget_inr=5500000 | Full G+1 home with mid-range to good finishes. All rooms comfortable. Good MEP spec. Interior design possible. | Most common budget range for a comfortable family home in Ahmedabad. |
| Rs. 75L–1.5Cr | AI: 'Rs. 75L to 1.5 crore — a premium budget. We have good room to work with on finishes, interior design, and MEP systems.' | project.budget_inr=10000000 | G+1 or G+2 with premium finishes. High-quality MEP. Interior design Track C included. Better materials throughout. | Premium finishes, higher structural spec, full interior design. |
| Above Rs. 1.5Cr | AI: 'Above 1.5 crore — an excellent budget. We can design a truly high-quality home with the best materials, full interior design, and premium MEP systems.' | project.budget_inr>15000000 | G+2 or larger. Luxury finishes. Full Track A+B+C+D package. Premium materials. No budget constraints on standard design. | Full ArchAI package. No material or design compromises needed. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User is vague: 'moderate budget' | 'I completely understand — can you give me a rough number to work with? Even a comfortable upper limit helps. Most 3BHK G+1 homes in Ahmedabad come in between Rs. 40–65 lakhs for a good mid-range finish. Does that range sound right?' | Anchoring to market rates helps users give a concrete number. |
| User gives an impossibly low number | 'I want to make sure I understood correctly — Rs. X for a G+Y home? At current Ahmedabad rates, that works out to Rs. Z per sqft, which is below the minimum for structural work alone. Could you clarify — is this for structure only, or are you expecting to phase the construction?' | Sanity check SAN_BUILD_001. Avoid designing for an unachievable budget. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always set your budget as the total project cost — including structure, finishes, MEP, interior design, and a 10% contingency. Many people budget for structure only and then run out of money for finishes. A realistic budget = structure cost + Rs. 400–800/sqft for finishes + 10% buffer. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q45 | Is this budget a strict upper limit, or is there some flexibility if the design calls for it? | V1 | MCQ | project.budget_flexibility | SENSITIVE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Sensitive and reassuring — flexibility is not a weakness. Frame it as a planning tool.<br>Is the budget you mentioned a firm upper limit — 'we cannot go above this' — or is there a bit of flexibility if something important comes up? This helps me know whether to prioritise cost-saving alternatives or go for the best option when there's a clear reason. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Is the budget you mentioned a firm upper limit — 'we cannot go above this' — or is there a bit of flexibility if something important comes up? This helps me know whether to prioritise cost-saving alternatives or go for the best option when there's a clear reason. | क्या बताया हुआ बजट एक पक्की सीमा है — 'हम इससे ज़्यादा नहीं जा सकते' — या थोड़ी लचीलापन है? इससे मुझे पता चलता है कि मैं कब किफ़ायती विकल्प सुझाऊं और कब बेहतर के लिए जाऊं। | તમે જણાવ્યો એ બজેટ ચુસ્ત છે — 'ઉપર નહિ' — કે થોડો ઢીલો? આ ઉઠ કે ખર્ચ-બચત ક્યારે સૂચવવો ને ક્યારે શ્રેષ્ઠ ચૂઝ? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Strict — cannot exceed | AI: 'Got it — I'll treat your budget as a hard ceiling and design for maximum value within it. Every recommendation will have the cost in mind. I'll always show you the budget-friendly option first.' | project.budget_flexibility=strict | All material and design recommendations skewed toward cost-optimised options. Luxury alternatives not shown unless specifically requested. BOQ validated against budget. | Aggressive cost optimisation. May limit some Track C interior options. |
| Some flexibility (10–15% above if justified) | AI: 'Good to know — I'll design for your stated budget and flag any places where spending a bit more gives significantly better value. You decide case by case.' | project.budget_flexibility=moderate | Recommendations include both standard and upgrade options with cost comparison. Advisory for high-value upgrades shown. | Occasional upgrade recommendations shown with cost delta. |
| Flexible — quality is the priority | AI: 'Quality first — understood. I'll recommend the best option for each decision, with cost as a secondary factor. When in doubt, we go with the better material.' | project.budget_flexibility=flexible | Premium options preferred in material and MEP recommendations. Track C interior design fully explored. BOQ not constrained. | Higher final cost likely. Better quality throughout. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says budget is strict but then requests expensive features | 'I notice you've requested [expensive feature] — that adds approximately Rs. X to the budget. Your stated budget is Rs. Y. Would you like me to find a cost-saving alternative elsewhere to accommodate this, or would you like to reconsider?' | Budget conflict between stated flexibility and requested features. Transparent cost impact flagged immediately. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>Be honest about flexibility — it helps me give you better recommendations. A strict budget with no exceptions means I'll always show you the most cost-efficient option. A bit of flexibility means I can tell you when it's genuinely worth spending more (e.g. anti-termite treatment, good waterproofing, quality electrical cabling) versus when the cheaper option is just as good. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q46 | Do you want a usable terrace or rooftop area — a place to sit out, dry clothes, or garden? | V1 | YES/NO | building.has_usable_terrace | ASPIRATIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Evocative and warm — terraces are aspirational. Evening chai, morning yoga, kids playing.<br>Last question on building scope — the terrace. Do you want the rooftop to be usable — a sit-out for evenings, a drying area for clothes, or maybe a small terrace garden? A usable terrace is one of the most loved spaces in an Indian home. It does need good waterproofing and a parapet wall — but it's absolutely worth it. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Last question on building scope — the terrace. Do you want the rooftop to be usable — a sit-out for evenings, a drying area for clothes, or maybe a small terrace garden? A usable terrace is one of the most loved spaces in an Indian home. It does need good waterproofing and a parapet wall — but it's absolutely worth it. | बिल्डिंग स्कोप का आखिरी सवाल — टेरेस। क्या आप चाहते हैं कि छत का इस्तेमाल हो — शाम की बैठक, कपड़े सुखाना, या छोटा बगीचा? टेरेस भारतीय घरों में सबसे प्यारी जगहों में से एक है। | છેલ્લો — ટૅરેસ. છત વાપરવા જોઈએ — સાંજ બેઠક, કપડાં, નાનો બગીચો? ટૅરેસ ભારતીય ઘરોમાં સૌથી ઉપયોગી-ઉઠ-ઉ-ઠ. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — full usable terrace | AI: 'A usable terrace — excellent! I'll design it with proper waterproofing (absolutely critical), a safety parapet wall (minimum 1.2m height per NBC), and a staircase access door.' | building.has_usable_terrace=true | Roof slab waterproofing specified (mandatory). Parapet wall 1.2m+. Terrace door from staircase. Railing or parapet design in Track C. Plant load if terrace garden (150 kg/sqm extra). | Waterproofing Rs. 18–35/sqft of terrace area. Parapet wall Rs. 15,000–30,000. Total terrace finishing: Rs. 40,000–1,00,000. |
| Yes — terrace garden | AI: 'A terrace garden — beautiful! I'll flag a structural load note: potting soil and planters add 100–200 kg/sqm. The roof slab will need to be designed for this extra load, and a dedicated drainage system is important.' | building.has_usable_terrace=true terrace.type=garden | Structural load increase for plant/soil weight. Waterproofing CRITICAL (plant roots damage standard waterproofing). Root-barrier waterproofing layer specified. | Premium waterproofing for terrace garden: Rs. 30–60/sqft. Root barrier layer adds Rs. 10–20/sqft. Drainage system. |
| No — just a roof (no access) | AI: 'Understood — a non-accessible roof. I'll still specify good waterproofing as standard, and leave the staircase access at the hatch level in case you change your mind later.' | building.has_usable_terrace=false | Roof inaccessible. Standard waterproofing. No parapet wall required (or minimal safety parapet only). No terrace door. | Lower waterproofing spec acceptable but still recommended. Save Rs. 20,000–40,000 vs usable terrace. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants solar panels on terrace too | 'Solar panels and a usable terrace can coexist — panels are typically mounted on a raised frame, leaving space to walk underneath. I'll note the solar provision alongside the terrace design. Just keep in mind the panels need a clear southern exposure and should not be shaded by the parapet wall.' | Solar + terrace is a common and compatible combination. Just needs co-ordination in design. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Usable terrace vs Non-accessible roof**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Usable terrace: Evening sit-out, clothes drying, terrace garden, children's play area, yoga/exercise, extra entertainment space, solar panel mounting | －  Usable terrace: Waterproofing must be excellent — if it fails, top floor leaks (expensive repair). Parapet wall required. Annual maintenance needed. |
| ＋  Non-accessible: Lower cost (no parapet, less waterproofing spec), less maintenance | －  Non-accessible: Wasted potential of large flat surface area. Any roof access needed for maintenance requires a ladder. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Almost always choose a usable terrace. The evening terrace is one of the most used and loved spaces in Indian homes — especially in Ahmedabad's climate where evenings are pleasant for much of the year. The key is to not compromise on waterproofing. Good waterproofing = no leaks = no regrets. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 24: ArchAI_QB_BlockD_Q47-62.docx -->

# ArchAI_QB_BlockD_Q47-62.docx

**ArchAI — V1/V2 Question Bank**
**Block D — How You Want to Live  |  Questions 47–62**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block is different from everything before it. We are no longer talking about dimensions and counts — we are talking about how you want to live. Your lifestyle, your daily routines, the feeling you want when you walk through your front door. 16 questions.<br>WHY THESE QUESTIONS MATTER:<br>Two homes with the exact same BHK count and plot size can feel completely different — one will feel like a family home that fits your life, and one will just be a building. These questions are what make the difference. They feed directly into the room layout algorithm, the interior style selection, and the Track B design narrative.<br>WHAT WE WILL COVER:<br>•  Q47 — How do you want the home to feel? (mood and overall character)<br>•  Q48 — Any reference homes or images you love?<br>•  Q49 — How important is natural light to you?<br>•  Q50 — Do you entertain guests often?<br>•  Q51 — Do you cook elaborate meals daily?<br>•  Q52 — Any hobby that needs a dedicated space? (music, gym, theatre)<br>•  Q53 — How important is outdoor space — balconies, garden?<br>•  Q54 — Separate formal dining, or just everyday eating?<br>•  Q55 — Open-plan living or separate defined rooms?<br>•  Q56 — Is storage a big concern for your family?<br>•  Q57 — How much privacy between bedrooms?<br>•  Q58 — Do you want a private balcony off the master bedroom?<br>•  Q59 — Do you want a TV/entertainment wall in the living room?<br>•  Q60 — Which direction should the kitchen face?<br>•  Q61 — Do you want a separate service entrance?<br>•  Q62 — What ceiling height do you prefer?<br>⏱  Estimated time: 10–15 minutes  \|  These are preference fields — EDITABLE anytime before Track C runs.<br>You can answer in as much or as little detail as you like. The more you share, the more personalised your design will be. If you want to skip a question, just say 'skip' — I'll use sensible defaults. |
| --- |




| Q47 | How would you describe the overall feel you want for your home? | V1 | FREE | interior.style_description_raw | EMOTIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Emotionally open and inviting — this is the most personal question in the whole conversation. Create space for the user to dream.<br>Here's my favourite question — and there's no wrong answer. How do you want your home to feel when you walk in? Not the rooms or the materials — just the feeling. Warm and cosy? Open and breezy? Grand and impressive? Modern and minimal? Or something else entirely? Take your time — even a few words or a rough description is perfect. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Here's my favourite question — and there's no wrong answer. How do you want your home to feel when you walk in? Not the rooms or the materials — just the feeling. Warm and cosy? Open and breezy? Grand and impressive? Modern and minimal? Or something else entirely? Take your time — even a few words or a rough description is perfect. | यह मेरा सबसे पसंदीदा सवाल है — और कोई गलत जवाब नहीं है। जब आप घर में कदम रखते हैं, तो आप क्या महसूस करना चाहते हैं? कमरे या सामग्री नहीं — बस वो एहसास। गरम और आरामदायक? खुला और हवादार? शानदार? आधुनिक? जो मन में आए बताएं। | આ મારો સૌથી ગમતો સવાલ — ખોટો જવાબ નહિ. ઘરમાં પ્રવેશો ત્યારે કેવું અનુભવવા ઇચ્છો? ઓરડા, સામગ્રી નહીં — ફક્ત અનુભૂતિ. ઉષ્ણ-આરામ? ખુલ્લુ-પ્રવાહ? ભવ્ય? આધુનિક? જે મનમાં આવે. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Warm and cosy | AI: 'Warm and cosy — I love that. I'm thinking earthy tones, wood accents, soft lighting, and comfortable fabrics. The kind of home where you want to curl up with a book.' Stores raw text. Ollama maps to 'Warm Contemporary' or 'Rustic Modern' style archetype. | interior.style_description_raw='warm cosy' interior.style_archetype=warm_contemporary | Track C: warm colour palette (LRV 40–55), wood tones in cabinetry and flooring, soft downlighting, fabric-forward furniture selection, pendant lighting over dining. | No cost premium vs standard. Material choices within same budget tier. |
| Open, bright, and airy | AI: 'Open and bright — perfect for Ahmedabad! Large windows, light colours, and an open floor plan will be the priority. I'll make sure every room feels connected to natural light.' Maps to 'Scandinavian' or 'Minimal Contemporary'. | interior.style_archetype=minimal_contemporary | High LRV (60–75) colour palette. White or off-white base. Minimal furniture. Large windows. Reflective surfaces (glass, glossy tile). Open plan preferred. | Slightly lower Track C material cost — minimal style = fewer decorative elements. |
| Grand and traditional | AI: 'Grand and traditional — rich colours, ornate details, solid wood, maybe some brass or marble. A home that feels like it has history and weight to it.' Maps to 'Indian Traditional' or 'Colonial' archetype. | interior.style_archetype=indian_traditional | Deep colour palette. Teak/sheesham wood furniture. Marble flooring. Ornate door and window trims. Brass fixtures. Heavy drapes. | Higher Track C material cost — solid wood and marble significantly more than vitrified tile and laminate. |
| Modern and minimal | AI: 'Modern and minimal — clean lines, no clutter, every element with a purpose. I'll design around that principle throughout.' | interior.style_archetype=modern_minimal | Monochrome or neutral palette. Hidden storage. Flat cabinet fronts. Concealed lighting. No ornamental elements. Concrete or large-format tile. | Standard to slightly lower cost — minimal means fewer decorative items. |
| Vague or 'I don't know' | AI: 'No problem at all — let me ask one simple question to help narrow it down: when you visit someone's home and think this is beautiful, what is it usually about — the colours, the furniture, the space, or the overall mood?' Drills down with a simple follow-up. | interior.style_description_raw='unknown' Track C: style extraction needed | Follow-up question used to extract style cues. Q48 (reference images) becomes more important. | No design impact until style is confirmed. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User gives a very detailed poetic description | 'I love the detail! Let me capture the key words: [extracts warm/cool, light/dark, ornate/minimal, traditional/modern]. Does that feel like a fair summary?' Confirms extraction before storing. | Rich free-text answers need extraction confirmation to ensure AI hasn't misinterpreted. |
| User references a Bollywood film set or celebrity home | 'A great reference! [film name] has a very [warm/cool/grand/minimal] feel — I'd describe it as [style archetype]. Does that sound right to you?' Maps cultural reference to style archetype. | Cultural references are valid style inputs. Map to archetype explicitly so user can confirm. |
| User says 'modern but also traditional' | 'That's a really popular combination — sometimes called Indo-Contemporary or Fusion. It usually means contemporary structure (clean lines, good storage) with traditional accents (brass fixtures, carved wood detail, ethnic textiles). Does that sound like what you're imagining?' | Fusion styles are common. Named archetype helps user confirm direction. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>No preference — this is entirely your personal vision. Just be honest about what you're drawn to, not what you think sounds impressive. A home that perfectly fits your family's actual lifestyle and tastes will always be more satisfying than one that looks good on paper. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q48 | Do you have any reference homes or images you love — from Instagram, Pinterest, a friend's home, or a film? | V1 | FREE | interior.reference_description | ENTHUSIASTIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Curious and enthusiastic — references are gold. Make the user feel that sharing is encouraged.<br>Do you have any reference images or homes that you love the look of? It could be something you saved on Instagram, a Pinterest board, a magazine spread, a friend's home, or even a hotel lobby you loved. You don't need to share actual images — just describe what you remember about it. 'My friend's home in Surat — lots of white, wooden furniture, and fairy lights' is a perfect reference. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Do you have any reference images or homes that you love the look of? It could be something you saved on Instagram, a Pinterest board, a magazine spread, a friend's home, or even a hotel lobby you loved. You don't need to share actual images — just describe what you remember about it. 'My friend's home in Surat — lots of white, wooden furniture, and fairy lights' is a perfect reference. | क्या आपके पास कोई रेफरेंस है — कोई तस्वीर, कोई घर जो आपको पसंद हो? Instagram, Pinterest, किसी दोस्त का घर, या कोई होटल? तस्वीर शेयर करने की ज़रूरत नहीं — बस याद करके बताएं। | કોઈ reference ઈમેઈ — ઘર, Instagram, Pinterest, મિત્ર ઘર, hotel? ફોટો share નહિ — બસ describe કરો. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Shares specific Instagram/Pinterest reference | AI: 'Great reference! From what you've described, I'm picking up [style cues extracted]. I'll use this as a mood anchor for your interior design. The Tier 3 mood pipeline will process this in detail.' | interior.reference_description='...' (raw text) interior.style_cues_extracted=['warm','wood','minimal'] | Ollama Tier 3 extracts style signals from the description. Material and colour palette seeded from cues. | No cost impact. Richer reference = more accurate Track C output. |
| References a real building or hotel in India | AI: 'I know [that property]! It has a very [style] feel — very [key characteristics]. Is that the overall mood you're going for, or was it a specific element like the lighting or the colour palette?' | interior.reference_known_property='property name' interior.reference_style=extracted_archetype | Known property mapped to style archetype. Specific elements noted (lighting, colour, material type). | No cost impact. |
| References a Bollywood film set or TV show | AI: '[Film/show name] has a very distinctive look! That's usually described as [style]. I'll note this as your primary visual reference.' | interior.reference_description='film name' interior.reference_type=media | Media reference mapped to style archetype. Common references: Raazi (heritage), Zindagi Na Milegi Dobara (European minimal), Kapoor & Sons (warm family home). | No cost impact. |
| Says 'I don't have a reference' | AI: 'That's completely fine — many people start without references. We'll build the style from your answers to Q47 and the rest of Block D. And if you find a reference later, just share it before we finalise the interior design.' | interior.reference_description=null | Style built from Q47 + Block F (materials) + Block D (lifestyle). Less precise than a visual reference but still produces a good result. | No cost impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'I'll send you photos' | 'I'd love that — but just a heads up, I can't receive images through this conversation. Instead, describe what you see in the photo: the dominant colours, the type of furniture (heavy/light, dark/pale), how much stuff is in the room, and the lighting mood. That gives me everything I need.' | Cannot receive images in V1/V2 chat. Verbal description is sufficient for style extraction. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>If you have any references — share them. Even one clear reference (a single room from a magazine, a friend's home) dramatically improves the accuracy of the interior design output. No reference means the AI designs from scratch based on your verbal answers — it works, but is less precise. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q49 | How important is natural light to you — do you want the home to feel very bright, or are darker, cosier areas okay? | V1 | SCALE | interior.natural_light_priority | SENSORY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Sensory and evocative — help the user feel the difference. Paint the picture.<br>Natural light — how important is it to you? On a scale from 1 to 5: 1 = I don't mind if rooms are a bit dim — I prefer cosy and moody 3 = A good amount of light is nice but not critical 5 = Every room must feel bright and sun-filled — I need light Which number feels right? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Natural light — how important is it to you? On a scale from 1 to 5: 1 = I don't mind if rooms are a bit dim — I prefer cosy and moody 3 = A good amount of light is nice but not critical 5 = Every room must feel bright and sun-filled — I need light Which number feels right? | कुदरती रोशनी — यह आपके लिए कितनी ज़रूरी है? 1 से 5 के पैमाने पर: 1 = थोड़ी कम रोशनी भी चलती है — मुझे आरामदायक माहौल पसंद है 3 = अच्छी रोशनी ठीक है, पर इतना ज़रूरी नहीं 5 = हर कमरे में भरपूर धूप चाहिए | કુદરતી રોશની — 1 થી 5: 1 = ઓછી રોશની ચાલે — આરામ ગમે 3 = સારી રોશની ઠીક, ખૂબ ઝરૂરી નહિ 5 = દરેક ઓરડો ઉjjall |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 1–2 (cosy, darker is fine) | AI: 'Cosy and moody — I'll focus on warm lighting and intimate spaces. Fewer large windows, more accent lighting.' | interior.natural_light_priority=2 | Smaller windows acceptable. Warm light temperature (2700–3000K). Rich wall colours. Curtains and drapes as design element. Lower LRV targets (40–50). | No cost impact. Smaller windows can reduce material cost slightly. |
| 3 (balanced) | AI: 'A good balance — I'll design for comfortable natural light in all key rooms without prioritising it above everything else.' | interior.natural_light_priority=3 | Standard window sizes. Mix of natural and artificial lighting. Mid-range LRV palette (50–60). | Standard cost. |
| 4–5 (maximum light) | AI: 'Maximum light — I'll prioritise large windows, light shafts, open plan, and high LRV colours throughout. Every room will feel connected to the outdoors.' | interior.natural_light_priority=5 | Large windows (40%+ of wall area in key rooms). North and east orientation preferred for bedrooms. Skylights considered. High LRV palette (65–75). Reflective surfaces. Open plan preferred. | Larger windows: Rs. 15,000–40,000 more. Skylight: Rs. 20,000–60,000 per unit. Open plan beam: Rs. 20,000–50,000. Significant but worth it if light is priority. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'I like light but I also hate the afternoon heat' | 'That's a classic Ahmedabad dilemma! The answer is orientation and shading — large windows on the north and east bring great light without the afternoon heat. West-facing windows are the culprit. I'll design the window placement to maximise cool light and minimise heat.' | Ahmedabad climate means east/north windows = light without heat. West windows = beautiful but hot. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**High natural light priority vs Low natural light priority**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  High: Happier mood (scientifically proven), lower electricity bills for lighting, better for plants, rooms feel larger, better for WFH and study | －  High: More heat gain in summer (needs shading design), higher window cost, less wall space for furniture and art |
| ＋  Low: More privacy (fewer large windows), easier to control temperature in Ahmedabad heat, cosier evening atmosphere, lower window cost | －  Low: Darker rooms need more artificial lighting, can feel gloomy in winter or cloudy weather |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>In Ahmedabad's climate: aim for a 4. Maximum light from the north and east is free and comfortable. Limit west-facing windows (afternoon heat) and use good overhangs on south-facing ones. You get the light you want without the heat you don't. A dark home in Ahmedabad's climate is a missed opportunity. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q50 | Do you entertain guests at home often — big family gatherings, friends over regularly, or rarely? | V1 | MCQ | lifestyle.entertaining_frequency | WARM |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Social and warm — entertaining is a happy topic. Match the energy.<br>How often do you have people over — guests, family, friends? This affects how much space the living and dining areas need, whether we need a separate guest bathroom, and how the kitchen is positioned relative to the social spaces. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| How often do you have people over — guests, family, friends? This affects how much space the living and dining areas need, whether we need a separate guest bathroom, and how the kitchen is positioned relative to the social spaces. | आप घर पर मेहमानों को कितनी बार बुलाते हैं? यह तय करता है कि लिविंग और डाइनिंग को कितनी जगह चाहिए, गेस्ट टॉयलेट की ज़रूरत है या नहीं, और किचन की पोज़िशन। | ઘરે મહેમાન કેટલી વખત? Living-dining size, guest toilet, kitchen position — બધું અસર. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Rarely — just immediate family | AI: 'Mostly just the family — I'll design the living and dining for your household size, without oversizing for guests.' | lifestyle.entertaining_frequency=rarely | Living room sized for household. No formal guest area required. Kitchen can be closed. No bar unit suggested. | Most efficient use of space. Every sqft serves daily life. |
| Occasionally — festivals, birthdays | AI: 'Occasional gatherings — I'll design the living-dining area to feel generous and slightly flexible, so it can handle a fuller house a few times a year.' | lifestyle.entertaining_frequency=occasional | Living area slightly larger than minimum for household. Dining table sized for 6–8 (extendable option in Track C). Guest WC strongly suggested. | Modest extra space. Guest WC: Rs. 30,000–50,000. |
| Regularly — friends/family most weekends | AI: 'Regularly entertaining — this is a priority. I'll make sure the living area is genuinely spacious, the kitchen is accessible from the social space, and there's a good flow for guests.' | lifestyle.entertaining_frequency=regularly | Large living area (20+ sqm). Good kitchen-to-living flow. Guest WC mandatory. Bar unit option in Track C. Open or semi-open kitchen preferred. | Larger social space adds 100–150 sqft. Rs. 2–4L extra. Worth it if guests are weekly. |
| Very often — large extended family gatherings | AI: 'Large gatherings regularly — I'll prioritise social space above almost everything else. A double-height or large living room, a generous dining table, and if the plot allows, indoor-outdoor flow.' | lifestyle.entertaining_frequency=very_often | Very large living area. Double-height option if budget allows. Large dining (8–12 seater). Bar unit. Open plan. Terrace access from living room. | Significant extra space and possible double-height adds Rs. 5–15L. Meaningful investment if this is core to family life. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we have large joint family functions' | 'How large — 20 people? 50 people? For very large gatherings, the home interior is rarely the right venue — the courtyard, parking area, or an adjacent hall is more practical. I'll design the interior for normal use and flag this for the site plan discussion.' | Very large gatherings (50+) need outdoor or dedicated spaces. Home interiors rarely accommodate this well. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Design for how you actually live — not for the biggest gathering you might host once a year. A home optimised for daily family life, with a slightly generous living room for occasional guests, serves 95% of families better than an oversized formal living room that sits empty most days. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q51 | Do you cook elaborate Indian meals daily, or is the kitchen mostly for quick meals? | V1 | MCQ | lifestyle.cooking_style | RELATABLE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Relatable and specific — Indian cooking is serious business. Acknowledge that.<br>Tell me about your cooking style. Is this a serious cooking household — daily dal-sabzi-roti, pressure cooker going at full blast, deep frying for festivals? Or is it mostly quick weekday meals — toast, eggs, reheating? This matters a lot for the kitchen size, ventilation, and counter space. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Tell me about your cooking style. Is this a serious cooking household — daily dal-sabzi-roti, pressure cooker going at full blast, deep frying for festivals? Or is it mostly quick weekday meals — toast, eggs, reheating? This matters a lot for the kitchen size, ventilation, and counter space. | खाने के बारे में बताइए। क्या यह एक 'पूरी रसोई' वाला घर है — रोज़ दाल-सब्ज़ी-रोटी, प्रेशर कुकर, त्योहारों पर तले-भुने पकवान? या ज़्यादातर जल्दी खाना — टोस्ट, अंडे, गर्म करना? इससे किचन का साइज़, वेंटिलेशन, और काउंटर की जगह तय होती है। | રસોઈ style: SERIOUS — રોज dal-sabzi-roti, pressure cooker, festival fry? QUICK — toast, eggs, reheat? Kitchen size, ventilation, counter — {sdepends. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Serious daily Indian cooking | AI: 'Serious daily cooking — this is the main event! I'll make sure the kitchen is properly sized (minimum 8×10 ft), has strong exhaust ventilation, ample counter space, and a dedicated area for the pressure cooker hob.' | lifestyle.cooking_style=serious_daily | Kitchen minimum 80 sqft. 3+ burner hob. Dedicated chimney exhaust (not just window). Counter depth 600mm. Deep shelving. Utility room adjacency. Closed or semi-open kitchen. | Larger kitchen adds 20–30 sqft vs compact kitchen. Rs. 50,000–1,50,000 more depending on finishes. |
| Moderate — cooking most days, not elaborate | AI: 'Moderate cooking — I'll design a good functional kitchen that handles daily meals without being oversized.' | lifestyle.cooking_style=moderate | Standard kitchen 60–80 sqft. 2–3 burner hob. Good exhaust. Standard counter space. | Standard cost. Most common kitchen spec. |
| Quick and minimal — barely cook | AI: 'Minimal cooking — a compact, efficient kitchen is all you need. I'll keep it lean and make sure it flows well to the dining area so meals feel effortless.' | lifestyle.cooking_style=minimal | Compact kitchen 40–55 sqft. 2-burner hob. Small exhaust. Open kitchen acceptable (minimal smoke/steam). | Compact kitchen saves 20–30 sqft vs standard. Rs. 50,000–1,00,000 less. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we cook a lot but want an open kitchen' | 'A fully open kitchen with heavy Indian cooking means cooking smells and steam will fill the entire living area. That's a real trade-off. Have you considered a semi-open kitchen — a door you can close when cooking seriously, but otherwise open?' | Open kitchen + serious Indian cooking = a specific and common tension. Help user make an informed choice. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Large dedicated kitchen vs Compact kitchen**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Large: Space for multiple people cooking, room for all appliances, good storage, dedicated work zones, essential for serious Indian cooking | －  Large: Takes floor space from other rooms, higher cost (more cabinets, counter, appliances) |
| ＋  Compact: Saves 20–30 sqft for other rooms, lower cost, still perfectly functional for light cooking | －  Compact: Crowded if two people cook together, limited counter space, storage can feel tight |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If you cook real Indian food daily — do not compromise on kitchen size. A tight kitchen that you fight with every day is one of the biggest sources of daily frustration in a home. Minimum 8×10 ft (80 sqft) for a family of 4 who cooks regularly. Invest in a good chimney exhaust — it's the single most impactful appliance for kitchen comfort. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q52 | Does anyone in the family have a hobby that needs dedicated space — music, art, gym, home theatre, or anything else? | V1 | FREE | lifestyle.hobby_spaces[] | ENTHUSIASTIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Enthusiastic and personal — hobbies reveal character. Be genuinely interested.<br>Any hobbies in the family that need their own space? Things like a music room, an art studio, a gym corner, a home theatre, a craft room, or a workshop? Even if it's just a corner of a room — it's worth designing in from the start rather than squeezing it in later. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Any hobbies in the family that need their own space? Things like a music room, an art studio, a gym corner, a home theatre, a craft room, or a workshop? Even if it's just a corner of a room — it's worth designing in from the start rather than squeezing it in later. | परिवार में कोई शौक है जिसके लिए अलग जगह चाहिए? संगीत कक्ष, आर्ट स्टूडियो, जिम, होम थिएटर, क्राफ्ट रूम? अगर बस एक कोना भी चाहिए — अभी से डिज़ाइन में शामिल कर लें। | Family hobby — music, art, gym, theatre, craft, workshop? Corner હોય — DesignMeNow. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Music (instrument playing) | AI: 'A music room — wonderful! Acoustic treatment is key. Even basic acoustic panels on the walls and a solid door reduce sound bleed significantly. I'll design it away from bedrooms and with a solid-core door.' Triggers Q101. | lifestyle.hobby_spaces=['music'] | Acoustic room treatment suggested. Away from bedrooms in layout. Solid-core door. Extra electrical points for amplifiers/equipment. | Acoustic treatment: Rs. 15,000–60,000 depending on level. Basic = foam panels. Professional = mass-loaded vinyl. |
| Gym | AI: 'A gym space — great! Quick structural note: if you're planning squat racks, barbells, and heavy free weights, the floor needs to handle concentrated loads. I'll flag this for the structural team.' Triggers Q102. | lifestyle.hobby_spaces=['gym'] | Floor load advisory if heavy equipment. Rubber flooring spec in Track C. Ceiling height minimum 3m for jump rope/pull-up bar. Mirror wall and ventilation. | Rubber flooring: Rs. 8,000–20,000. Structural floor reinforcement if needed: Rs. 15,000–40,000. Ceiling fan/exhaust. |
| Home theatre | AI: 'A home theatre — excellent! This needs: a dark room (no windows or blackout provision), acoustic wall treatment, projector mount point, in-ceiling speaker conduit, and a recliner-friendly layout. Let me know how serious — casual movie nights or audiophile setup?' Triggers Q101. | lifestyle.hobby_spaces=['home_theatre'] | Dark room required (no windows or blackout provision). Acoustic treatment. Projector mount point in ceiling. In-ceiling speaker conduit. 5.1/7.1 conduit routing in ceiling. | Basic home theatre room: Rs. 30,000–80,000. Projector + screen: Rs. 40,000–2,00,000 depending on spec. |
| Art studio | AI: 'An art studio — I'll make sure it has excellent natural light (north-facing is ideal for even light without direct sun), easy-clean floors, and a utility sink for washing brushes.' | lifestyle.hobby_spaces=['art_studio'] | North-facing room preferred. Utility sink with drain. Easy-clean floor (epoxy or large ceramic tile). Good natural light + adjustable artificial light. | Utility sink: Rs. 5,000–12,000. North-facing placement may affect layout algorithm. |
| No dedicated hobby space needed | AI: 'No specific hobby space — understood. Moving on.' | lifestyle.hobby_spaces=[] | No special room allocation or structural provisions. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User mentions multiple hobbies | 'Great — which one is most important to you? If budget or space means we can only fully design one dedicated space, which hobby would hurt most to not have a dedicated room for?' | Priority-ranking helps when space or budget limits full hobby room count. |
| User mentions yoga/meditation | 'Yoga and meditation are flexible — they need a quiet, clutter-free space more than a dedicated room. A multi-purpose room with good ventilation and soft flooring works well. Should I note this as part of the study room or a separate flexible room?' | Yoga/meditation doesn't need a dedicated room — it needs the right conditions. Flexible space works. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If there's a hobby that someone in the family does at least 3 times a week — design for it. The cost of building in a dedicated corner or room from the start is a fraction of retrofitting it later. The cost of not having the space is measured in daily frustration for years. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q53 | How important is outdoor space to you — balconies, a garden, or a sit-out area? | V1 | SCALE | lifestyle.outdoor_space_priority | EVOCATIVE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Evocative — outdoor spaces connect to deep lifestyle desires. Morning chai, evening walks, kids playing.<br>Outdoor space — balconies, a garden, a sit-out area. How important is this to you? 1 = Not important — I'll use every sqft inside 3 = A nice balcony is good but not essential 5 = I need outdoor connection — morning chai on the balcony, garden for the kids, evening sit-out is non-negotiable |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Outdoor space — balconies, a garden, a sit-out area. How important is this to you? 1 = Not important — I'll use every sqft inside 3 = A nice balcony is good but not essential 5 = I need outdoor connection — morning chai on the balcony, garden for the kids, evening sit-out is non-negotiable | बाहरी जगह — बालकनी, बगीचा, बैठने की जगह। यह आपके लिए कितना ज़रूरी है? 1 से 5 में बताएं। | Outdoor — balcony, garden, sit-out. 1-5. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 1–2 (not important) | AI: 'Prioritising indoor space — I'll maximise the built-up area and keep balconies minimal.' | lifestyle.outdoor_space_priority=2 | Balconies minimal or none. Maximum built-up area. Every sqm used internally. | Maximum indoor area. Every sqft used efficiently. |
| 3 (one good balcony) | AI: 'A good balcony is nice — I'll include one generous balcony, likely off the living room or master bedroom, and keep others small or use the space indoors.' | lifestyle.outdoor_space_priority=3 | One main balcony (minimum 1.5m depth, 3m wide). Others minimal. Garden if plot allows. | Standard balcony — uses 25–40 sqft of slab area per balcony. |
| 4–5 (outdoor connection is essential) | AI: 'Outdoor connection is a priority — I'll design balconies off every floor, look at a garden area in the site plan, and make sure the living room flows directly to outdoor space.' | lifestyle.outdoor_space_priority=5 | Multiple balconies (one per floor minimum). Living room opens to balcony or terrace. Garden in site plan. Sit-out area in terrace. Indoor-outdoor flow is a design priority. | Balconies: 20–30 sqft per balcony in BUA (counts toward FSI). Garden design: Rs. 20,000–1,00,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants garden but has a small plot | 'A garden on a small plot is definitely possible — it just needs to be thoughtful. Even a 6×10 ft courtyard or a raised planter garden can give you the outdoor feeling. Alternatively, the terrace can be a brilliant garden space. Which of these sounds more appealing to you?' | Small plots can still have outdoor connections — courtyard, terrace garden, or balcony planters. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Maximise indoor space vs Prioritise outdoor space**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Indoor max: More usable floor area, lower construction cost (balconies cost money), simpler structure | －  Indoor max: No outdoor retreat, smaller rooms may feel larger but no release valve |
| ＋  Outdoor priority: Quality of life (fresh air, morning routine, kids' play), mental health benefit, more natural light, higher resale value | －  Outdoor priority: Balconies use FSI allowance, uncovered balconies may heat up in summer without shade, maintenance required |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>In Ahmedabad's climate: at minimum, one generous balcony (off the living room) is strongly recommended. The 6–9pm period in Ahmedabad for most of the year is perfect for outdoor use — October to March especially. Designing a home with no outdoor access means missing one of the best parts of Indian home life. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q54 | Do you want a separate formal dining area, or just a comfortable everyday eating corner? | V2 | YES/NO | rooms.has_formal_dining | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and light — a nuance of Q37. Quick clarification.<br>Earlier you mentioned your dining preference — just a quick follow-up. Is there a difference in your home between formal dining (special occasions, guests) and everyday eating (the family breakfast, kids' after-school snack)? Some families want both — a proper dining table AND a breakfast counter or casual corner. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Earlier you mentioned your dining preference — just a quick follow-up. Is there a difference in your home between formal dining (special occasions, guests) and everyday eating (the family breakfast, kids' after-school snack)? Some families want both — a proper dining table AND a breakfast counter or casual corner. | आपने पहले डाइनिंग के बारे में बताया था — एक छोटा सा फॉलो-अप। क्या आप औपचारिक डाइनिंग (मेहमानों के लिए) और रोज़मर्रा के खाने (नाश्ता, बच्चे) में फर्क चाहते हैं? कुछ परिवार दोनों चाहते हैं — एक बड़ी डाइनिंग टेबल और एक ब्रेकफास्ट काउंटर। | Formal dining vs everyday eating corner — both? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| One dining area for everything | AI: 'One dining area — simple and practical. I'll make it comfortable for daily use but with a good-sized table that works for guests too.' | rooms.has_formal_dining=false | Single dining zone. Table sized for family + 2 guests. Standard dining table design (Ch. 33). | Standard. |
| Both formal dining + casual breakfast counter | AI: 'Both — a proper dining table for formal meals and a breakfast counter for quick daily use. That's a lovely combination and very functional for a family.' | rooms.has_formal_dining=true rooms.has_breakfast_counter=true | Formal dining zone + breakfast counter adjacent to kitchen. Track C: two dining elements. | Breakfast counter adds Rs. 15,000–35,000 to Track C. |
| Just a breakfast counter, no formal dining | AI: 'A breakfast counter only — casual and practical. No formal dining table. Works well for smaller families or people who rarely host formal meals.' | rooms.has_formal_dining=false rooms.has_breakfast_counter=true | No formal dining table. Breakfast counter adjacent to kitchen. Living room can be larger. | Saves dining table space. Counter cost Rs. 12,000–28,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we eat on the floor for traditional occasions' | 'That's wonderful — many families do. I'll make sure the dining area has enough open floor space for traditional eating during festivals, while still having the standard dining table for daily use.' | Traditional floor-eating for festivals is a common pattern in Indian homes. Open floor area around dining zone is the accommodation. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For most Indian families: a good dining table (6-seater, extendable to 8) covers both formal and daily needs. A breakfast counter is a lovely addition if the kitchen is near enough to make it natural. Only design a separate formal dining room if you genuinely host formal dinners regularly. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q55 | Do you prefer open-plan living — kitchen, dining, and living all flowing together — or separate, defined rooms? | V1 | MCQ | layout.open_plan_preference | DESIGN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Design-forward — this is a key lifestyle and aesthetic decision. Give it the weight it deserves.<br>Open plan or separate rooms — this is one of the biggest design decisions. Open plan means the kitchen, dining, and living area all flow into each other with no walls between them. Very modern, very social. Separate rooms means each has its own walls and doors. More traditional, more private. Or somewhere in between? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Open plan or separate rooms — this is one of the biggest design decisions. Open plan means the kitchen, dining, and living area all flow into each other with no walls between them. Very modern, very social. Separate rooms means each has its own walls and doors. More traditional, more private. Or somewhere in between? | ओपन प्लान या अलग कमरे? ओपन प्लान = किचन, डाइनिंग, लिविंग — सब मिला हुआ। बहुत आधुनिक, बहुत सामाजिक। अलग कमरे = अपनी दीवारें और दरवाज़े। पारंपरिक और निजी। | Open plan vs separate rooms? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Strongly open plan | AI: 'Full open plan — I'll remove the walls between kitchen, dining, and living. The structural beam will span the opening. Remember: cooking smells will travel freely — so a powerful exhaust is essential.' | layout.open_plan_preference=open | Wide structural beam span. No internal walls between social spaces. Powerful exhaust mandatory. Higher structural cost for wide span. | Wide span beam: Rs. 20,000–50,000 more. Powerful exhaust: Rs. 8,000–20,000 more vs standard. |
| Prefer separate, defined rooms | AI: 'Separate rooms — more traditional Indian layout. Walls and doors between each space. Easier to control smells, noise, and temperature independently.' | layout.open_plan_preference=closed | Standard structural wall layout. Doors between all rooms. More privacy. Independent climate control per room. | Standard cost. Most efficient structural design. |
| Semi-open — some connection but not fully open | AI: 'Semi-open — a compromise that works beautifully. Open between living and dining, with a half-wall or kitchen counter between kitchen and dining. The kitchen can close off but usually remains connected.' | layout.open_plan_preference=semi_open | Living-dining open (standard structural spans). Kitchen with counter/pass-through to dining. Closeable door option on kitchen. | Minimal extra cost vs fully closed. Counter/pass-through is Track C detail. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants open plan but has small children | 'Open plan with young children — a few things to keep in mind: the kitchen is directly accessible to the living area, so child-safety on the hob and lower cabinets is important. Some families add a half-height barrier around the cooking area. Want me to note that in the design?' | Child safety in open plan kitchens is a real consideration. Flag it proactively. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Open plan vs Separate rooms**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Open: Modern, social, spaces feel larger, better light flow, good for entertaining, easier to supervise children | －  Open: Cooking smells fill living area (critical for Indian cooking), noise travels, no acoustic privacy, less wall space for TV/art |
| ＋  Separate: Better acoustic separation, cooking smells contained, independent temperature control, more traditional feel, more wall space for furniture | －  Separate: Can feel compartmentalised, less social flow, living area may feel smaller |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For Indian households: semi-open is the sweet spot. Open connection between living and dining makes the social space feel generous. But keep the kitchen closeable — Indian cooking generates smells and steam that will fill an open plan home within minutes. The semi-open layout gives you the best of both with a door you can close when needed. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q56 | Is storage a big concern? Does your family accumulate a lot of things? | V1 | MCQ | layout.storage_priority | EMPATHETIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Empathetic and non-judgmental — most families have 'too much stuff'. Acknowledge it warmly.<br>Storage — how important is it? Be honest! Most Indian families have more things than they expected — gifts, festival decorations, children's things, in-laws' items, things that 'might be useful one day'. Do you need a lot of storage, or are you fairly minimal? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Storage — how important is it? Be honest! Most Indian families have more things than they expected — gifts, festival decorations, children's things, in-laws' items, things that 'might be useful one day'. Do you need a lot of storage, or are you fairly minimal? | स्टोरेज — यह कितना ज़रूरी है? ईमानदारी से! ज़्यादातर भारतीय परिवारों के पास ज़रूरत से ज़्यादा सामान होता है। क्या आपको बहुत स्टोरेज चाहिए, या आप काफी minimal हैं? | Storage — how much? Honest! |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| We accumulate a lot — need maximum storage | AI: 'Good to know early! I'll design storage into every possible space — wardrobe in every bedroom, under-stair store, overhead cabinets in kitchen, loft provisions, and a utility storeroom.' | layout.storage_priority=high | Track C: built-in wardrobes all bedrooms, loft storage, kitchen overhead cabinets, under-stair store, utility shelving. Every alcove and niche used. | Built-in wardrobes all bedrooms: Rs. 30,000–80,000 per bedroom. Under-stair store: Rs. 15,000–30,000. |
| Moderate — we have normal stuff | AI: 'Standard storage — I'll include a wardrobe in every bedroom, a storeroom, and good kitchen cabinets. That covers most families.' | layout.storage_priority=moderate | Standard wardrobe per bedroom. Storeroom. Kitchen cabinets. No extra provisions needed. | Standard Track C specification. |
| We're minimalists — very little storage needed | AI: 'Minimal storage — understood. I'll keep the design clean and uncluttered. We'll include the essentials (wardrobes, kitchen cabinets) but won't overdesign for storage.' | layout.storage_priority=low | Minimal built-in storage. Open shelving preferred over closed cabinets. Fewer wardrobes. | Lower Track C cost — fewer cabinets and built-ins. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says 'we're minimalists' but has 4+ children | 'Lovely aspiration — but with four children, things do tend to find their way into the home! I'd suggest we build in good storage capacity now and you can choose not to use it all. Easier to leave a wardrobe empty than to add one after the walls are plastered.' | Minimalist intent vs large family reality. Storage capacity is not the same as storage clutter. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Build in more storage than you think you need. Unused storage is invisible — you just leave it empty. Insufficient storage is visible every single day in the form of clutter. Built-in storage is 30–50% cheaper to add during construction than as post-construction furniture. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q57 | How much privacy do you want between bedrooms — should children's rooms be near the parents', or would you prefer some separation? | V2 | MCQ | layout.bedroom_privacy_preference | THOUGHTFUL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Thoughtful and personal — bedroom layout is about family dynamics. Be sensitive.<br>Bedroom layout — this is about how your family functions day-to-day. Do you want children's bedrooms close to the master bedroom (easy supervision, warm family cluster)? Or some separation — maybe children on a different floor, or a quiet master bedroom suite away from the activity? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Bedroom layout — this is about how your family functions day-to-day. Do you want children's bedrooms close to the master bedroom (easy supervision, warm family cluster)? Or some separation — maybe children on a different floor, or a quiet master bedroom suite away from the activity? | बेडरूम की व्यवस्था — यह दिनचर्या पर निर्भर करती है। क्या आप बच्चों के कमरे मास्टर के पास चाहते हैं (आसान निगरानी)? या थोड़ी दूरी — अलग फ्लोर पर, या मास्टर सुइट को शांत जगह पर? | Bedroom privacy — children near or separate from master? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Close together — all bedrooms near each other | AI: 'Close cluster — I'll group all bedrooms on the same floor or in the same wing. Common bathroom nearby for the children, master with attached bathroom.' | layout.bedroom_privacy_preference=clustered | All bedrooms on same floor. Central bathroom cluster. Short corridor. Good for young children or close-knit families. | Most efficient use of floor plate. No extra circulation cost. |
| Some separation — master bedroom quieter | AI: 'A master suite set apart — good for parents with school-age or teenage children. I'll place the master bedroom at the far end of the home or on a separate floor level.' | layout.bedroom_privacy_preference=separated_master | Master bedroom at end of corridor or on separate floor level. Buffer room or bathroom between master and children's rooms. | Slightly longer corridor. Minimal extra cost. Better acoustic separation. |
| Children on different floor from parents | AI: 'Children and parents on separate floors — this works well for teenage children or adult children. Each floor functions more independently.' | layout.bedroom_privacy_preference=floors_separated | Layout: parents on one floor, children on another. Each floor with its own bathroom cluster. | Full floor separation. Standard multi-floor cost. Each floor as semi-independent unit. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has very young children (under 5) | 'With very young children, most parents want them close — either same floor or directly adjacent room. As they grow, the preference often shifts toward separation. Would you like to design for now (close) with flexibility to feel more separate as they grow?' | Young children vs older children have very different privacy needs. Design for current need. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>Design for how your family will function in 5 years, not today. Young children need proximity; teenagers need privacy. If your children are currently young, a clustered layout works now. If they're already in school — mild separation (master at opposite end of corridor) improves everyone's daily experience. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q58 | Do you want the master bedroom to have a private balcony or sit-out? | V2 | YES/NO | rooms.master_bedroom.has_private_balcony | ASPIRATIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Aspirational and warm — a private balcony is a luxury that feels deeply personal.<br>Does the master bedroom have a private balcony — a personal outdoor space just for you? Morning tea, reading, or just a few minutes alone. It doesn't have to be large — even a 4×6 ft balcony makes a big difference to daily life. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Does the master bedroom have a private balcony — a personal outdoor space just for you? Morning tea, reading, or just a few minutes alone. It doesn't have to be large — even a 4×6 ft balcony makes a big difference to daily life. | मास्टर बेडरूम में एक प्राइवेट बालकनी — सिर्फ आपकी अपनी? सुबह की चाय, किताब पढ़ना, या बस थोड़ी देर खुद के साथ। बड़ी नहीं चाहिए — 4×6 फ़ीट भी बहुत फर्क करती है। | Master bedroom private balcony — morning chai, reading, alone time? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — private master balcony | AI: 'A private master balcony — I'll design it into the master bedroom. Minimum 4×6 ft, opening from the bedroom directly. Good orientation is important — east or north facing for pleasant morning use.' | rooms.master_bedroom.has_private_balcony=true | Balcony slab off master bedroom. Structural cantilevered slab or supported on column. Door from bedroom. Parapet or railing. East/north facing preferred. | Balcony slab (4×6 ft): Rs. 15,000–25,000 structural. Railing/parapet: Rs. 8,000–15,000. Well worth it. |
| No — prefer to use the common balcony or terrace | AI: 'Understood — the common balcony or terrace will serve this purpose. The master bedroom will open to the main living space instead.' | rooms.master_bedroom.has_private_balcony=false | Master bedroom on internal position or with window only. No individual slab. Common balcony used for all. | Saves Rs. 20,000–35,000 vs private balcony. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants balcony but plot is small | 'Even on a small plot, a 4×6 ft balcony is possible — it uses only 24 sqft of the building footprint. The question is whether it counts toward your FSI. In most municipalities it does (unless it's a small chhajja). Let me flag this to check against your FSI calculation.' | Small balconies may count toward FSI depending on depth. Flag for FSI check. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If budget allows and FSI permits — always include a private master bedroom balcony. It is one of the most emotionally valuable spaces in the home for very little structural cost (Rs. 20,000–35,000). The daily ritual of a quiet outdoor moment from your own bedroom is difficult to replicate any other way. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q59 | Do you want a TV wall or entertainment wall in the living room? | V2 | YES/NO | rooms.living_room.has_tv_wall | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and design-forward — TV walls are now a centrepiece of Indian living rooms.<br>The TV wall — do you want the living room to have a feature TV wall? In modern Indian homes, this is often the focal point of the living room — a built-in unit with the TV, media equipment, display shelves, and sometimes a backlit accent panel. Or do you prefer to keep it simple — just a TV on a stand or bracket? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| The TV wall — do you want the living room to have a feature TV wall? In modern Indian homes, this is often the focal point of the living room — a built-in unit with the TV, media equipment, display shelves, and sometimes a backlit accent panel. Or do you prefer to keep it simple — just a TV on a stand or bracket? | TV वॉल — क्या आप लिविंग रूम में एक फीचर TV वॉल चाहते हैं? आधुनिक भारतीय घरों में यह अक्सर लिविंग रूम का केंद्र होता है। या बस सादा TV — स्टैंड या ब्रैकेट पर? | Feature TV wall or simple TV? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — feature TV wall | AI: 'A feature TV wall — I'll design it as the centrepiece of the living room. The sofa arrangement will axis opposite it, and I'll include electrical points and data conduit behind the wall.' | rooms.living_room.has_tv_wall=true | Track C: feature wall design with TV niche, shelving, accent lighting. Track D: 5A socket cluster + HDMI conduit + data point behind TV wall. | Feature TV wall unit: Rs. 15,000–60,000 depending on material (laminate vs lacquer vs stone). Electrical provision Rs. 3,000–5,000. |
| No — simple TV on bracket or stand | AI: 'Simple setup — just a bracket on the wall or a TV stand. I'll note the electrical point position and keep the wall clean.' | rooms.living_room.has_tv_wall=false | Clean wall with TV bracket point only. 5A socket at right height. No feature unit. Wall can be used for other art or kept plain. | Minimal cost. Just electrical point Rs. 500–800. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants TV wall but has a south or west facing living room | 'A TV wall in a south or west facing room can get glare issues in the afternoon. I'll position the TV wall on the wall perpendicular to the window rather than opposite it, so sunlight doesn't reflect into the screen.' | TV placement relative to window is important for glare. Acoustic and optical positioning. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Include at least a 5A socket cluster + data point on the intended TV wall — even if you're not sure about the feature unit yet. The electrical provision costs Rs. 500–800. The feature unit can be added later. Missing the electrical provision costs Rs. 3,000–8,000 to rectify after plastering. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q60 | Which direction should the kitchen face — towards the garden, the road, or does orientation not matter to you? | V2 | MCQ | rooms.kitchen.preferred_orientation | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical with a Vastu dimension — kitchen orientation is both practical and traditional.<br>Kitchen orientation — which direction do you want it to face? From a practical standpoint, the kitchen benefits from morning light (east-facing) and good ventilation. From a Vastu perspective, the south-east corner is traditionally the kitchen zone. Which is more important to you — light, Vastu, or access to a specific part of the home? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Kitchen orientation — which direction do you want it to face? From a practical standpoint, the kitchen benefits from morning light (east-facing) and good ventilation. From a Vastu perspective, the south-east corner is traditionally the kitchen zone. Which is more important to you — light, Vastu, or access to a specific part of the home? | किचन की दिशा — कौन सी तरफ होनी चाहिए? व्यावहारिक दृष्टि से: सुबह की रोशनी के लिए पूर्व, और अच्छी वेंटिलेशन। वास्तु: दक्षिण-पूर्व सबसे अच्छा। आपके लिए क्या ज़्यादा ज़रूरी है? | Kitchen direction — east/light, south-east/Vastu, or access? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| South-east (Vastu preferred) | AI: 'South-east kitchen — the Vastu ideal. I'll position it in the south-east zone of the floor plan. The cook should face east while cooking, which is easy to achieve in the south-east position.' | rooms.kitchen.preferred_orientation=south_east | Kitchen in SE zone. Hob on east or south wall. Cook faces east. Vastu compliance for kitchen achieved. | No cost impact. Layout preference only. |
| East-facing (morning light) | AI: 'East-facing kitchen — great natural light in the morning, which is when most cooking happens. Practical and pleasant. Vastu-acceptable too.' | rooms.kitchen.preferred_orientation=east | Kitchen on east side. Morning sun in kitchen. Good natural cross-ventilation if window on east wall. | No cost impact. |
| Near the garden / back of house | AI: 'Garden-adjacent kitchen — lovely for ventilation and for easy access to herbs or a back verandah. Very practical for a household with a garden.' | rooms.kitchen.preferred_orientation=garden_adjacent | Kitchen on garden side. Service entrance nearby. Good ventilation from garden. | No cost impact. |
| No preference | AI: 'No preference on orientation — I'll place the kitchen where it works best structurally and for the overall layout, keeping Vastu in mind as a secondary consideration.' | rooms.kitchen.preferred_orientation=none | Layout algorithm places kitchen based on Vastu defaults (SE) and structural efficiency. | No cost impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has strict Vastu AND wants garden-adjacent | 'South-east and garden-adjacent can be compatible — it depends on your plot orientation. If your plot is north or east-facing, the south-east corner is often towards the back of the plot, which may be where the garden is. Let me check this against your plot orientation.' | Plot orientation and Vastu requirements together determine feasibility. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>If Vastu matters to your family: south-east kitchen. If not: east-facing kitchen for the best daily cooking experience (morning light, pleasant working conditions). Avoid a west-facing kitchen — afternoon sun in Ahmedabad makes it very hot to cook in summer evenings. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q61 | Do you want a separate service entrance — a back or side door for groceries, domestic help, and waste collection? | V2 | YES/NO | layout.has_service_entrance | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and thoughtful — service entrance is a lifestyle quality detail that matters daily.<br>A service entrance — a separate back or side door for groceries, waste, domestic help, and deliveries, so they don't pass through the main entrance or living room. On a practical level, this keeps the home cleaner and more organised every day. Do you want one? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| A service entrance — a separate back or side door for groceries, waste, domestic help, and deliveries, so they don't pass through the main entrance or living room. On a practical level, this keeps the home cleaner and more organised every day. Do you want one? | एक सर्विस एंट्रेंस — किराने के सामान, कचरा, घरेलू सहायता के लिए अलग दरवाज़ा। रोज़ाना व्यावहारिक रूप से — घर साफ और व्यवस्थित रहता है। | Service entrance — groceries, waste, help — back door? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes | AI: 'A service entrance — practical and highly recommended for Indian homes. I'll include a side or back door connecting to the utility area and kitchen, with access from outside the main gate or a side path.' | layout.has_service_entrance=true | Back or side door in site plan. Service path from boundary to kitchen/utility. Connected to utility room and back of kitchen. Separate from main gate approach. | Minimal extra cost — just a door and a path. Rs. 5,000–15,000. |
| No — one entrance is enough | AI: 'Single entrance — understood. All access through the main door. I'll design the layout to minimise the distance from entrance to kitchen for practical daily use.' | layout.has_service_entrance=false | No secondary entrance. Kitchen or utility should be near main entrance for practical delivery access. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has servant quarters | 'Since you have servant quarters, a service entrance is especially useful — it allows the domestic help to enter and exit independently without going through the main living areas. Strongly suggested.' | Servant quarters + no service entrance = domestic help constantly passing through main areas. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always include a service entrance if your plot and layout allow it. The daily routine of grocery delivery, waste collection, and domestic help access through a separate entrance eliminates a significant amount of daily household friction. It costs almost nothing to add in the design phase. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q62 | What ceiling height do you prefer — standard (~10 feet), tall (~12 feet), or double-height in some spaces? | V2 | MCQ | building.ceiling_height_preference | DESIGN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Design-forward and slightly technical — ceiling height has a big psychological impact. Make this feel important.<br>Ceiling height — this has a surprisingly big impact on how a home feels. Standard (10 feet/3 metres): The most common in Indian homes. Feels comfortable and is the most cost-efficient. Tall (12 feet/3.6 metres): Makes every room feel more spacious and grand. Especially good in the living room. Double-height: A two-storey-high ceiling in part of the home — usually the living room or entrance foyer. Very dramatic and impressive, but adds structural cost. Which direction appeals to you? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Ceiling height — this has a surprisingly big impact on how a home feels. Standard (10 feet/3 metres): The most common in Indian homes. Feels comfortable and is the most cost-efficient. Tall (12 feet/3.6 metres): Makes every room feel more spacious and grand. Especially good in the living room. Double-height: A two-storey-high ceiling in part of the home — usually the living room or entrance foyer. Very dramatic and impressive, but adds structural cost. Which direction appeals to you? | छत की ऊंचाई — यह घर के एहसास पर बहुत असर डालती है। मानक (10 फ़ीट): सबसे आम। आरामदायक और किफ़ायती। ऊँची (12 फ़ीट): हर कमरा ज़्यादा बड़ा और शानदार लगता है। डबल हाइट: एक जगह पर दोगुनी ऊंचाई — भव्य, पर खर्चीला। | Ceiling height — standard 10ft / tall 12ft / double height? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Standard 10 feet (~3m) | AI: 'Standard height — the most practical choice. Good headroom, efficient use of materials, and makes the upper floor slab height manageable.' | building.ceiling_height_preference=standard_3m | Slab at 3m floor-to-floor. Standard structural design. All rooms at same height. | Most cost-efficient. Baseline structural cost. |
| Tall 12 feet (~3.6m) | AI: 'Twelve feet — a noticeably grand feeling without the complexity of double height. Especially good in the living room and master bedroom. Note: the overall building height increases, which may need to be checked against local height limits.' | building.ceiling_height_preference=tall_3_6m | Floor-to-floor height increases to 3.6m. Total building height increases. Check against local building height bylaws. All rooms taller uniformly. | Extra concrete and masonry for taller walls: Rs. 50,000–1,20,000 extra for a G+1 home. Building height check required. |
| Double-height in living room or entrance | AI: 'Double height in the living room — a showstopper feature! This means the living room has a two-storey-high ceiling, with the upper floor bedroom slab cut away above it. Structurally, this means a large opening in the upper slab — needs careful structural design.' | building.ceiling_height_preference=double_height | Structural opening in upper slab above living room. Structural beam on upper floor perimeter of opening. Visual drama from entry. Upper floor loses some area (the void above living room). | Double-height structural work: Rs. 80,000–2,00,000 extra. Upper floor loses 150–250 sqft of usable area above void. Worth it if grand statement is priority. |
| Different heights in different rooms | AI: 'Different heights — a nuanced choice. Most common combination: 12 ft living room, 10 ft bedrooms. Cost-effective way to get the grand effect where it matters most.' | building.ceiling_height_preference=mixed | Living room at 3.6m, bedrooms at 3m. Step in slab level between rooms. Beam at transition. Common and manageable. | Extra cost for living room only: Rs. 20,000–50,000. Good value compromise. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User likes double height but is worried about cost | 'The cost of a double-height living room is primarily in the upper floor slab opening — the structural beam around the void. On a typical 4-5m living room, this adds roughly Rs. 80,000–120,000 to the structure. The lost floor area above is also a cost (you get less sqft on the upper floor). Is it something you want to prioritise?' | Cost breakdown helps user decide whether double height is worth the trade-off. |
| User asks if ceiling height affects the number of floors | 'Yes — a 12ft ceiling increases the floor-to-floor height from 3m to 3.6m. For a G+1 home, this adds 0.6m to the total building height. In most municipalities, this is within the standard height limits, but I'll flag it to verify against your local bylaws.' | Total building height = floor count × floor-to-floor height. Taller ceilings may push against height bylaws. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Standard 10ft vs Tall 12ft vs Double height**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  10ft: Lowest cost, most standard, easier to air-condition (smaller volume), works well with standard fan and AC | －  10ft: Can feel low in large living rooms, not as impressive |
| ＋  12ft: Noticeably grand, better air circulation, feels more premium, good resale perception | －  12ft: Higher construction cost (Rs. 50,000–1,20,000), taller walls harder to maintain, building height check required |
| ＋  Double height: Maximum drama and impression, brings light deep into the home, unique architectural statement | －  Double height: Most expensive (Rs. 80,000–2,00,000+), loses upper floor area, harder to air-condition (large volume), dramatic but can feel cold if not designed well |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests  (depends on your situation)<br>For most homes: 12 feet in the living room, 10 feet in bedrooms is the best balance of impact vs cost. The living room is the one space where height genuinely transforms the feeling — the bedrooms feel perfectly comfortable at 10 feet. Full double-height is a premium choice for larger budgets where making a statement is the goal. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 25: ArchAI_QB_BlockE_Q63-69.docx -->

# ArchAI_QB_BlockE_Q63-69.docx

**ArchAI — V1/V2 Question Bank**
**Block E — Vastu & Beliefs  |  Questions 63–69**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block covers Vastu Shastra and personal beliefs that should influence the home design. 7 questions — the entire block is skippable if Vastu is not important to your family.<br>WHY THESE QUESTIONS MATTER:<br>Vastu is a deeply held belief system that shapes how a family feels in their home. When applied correctly, it influences room placement, entrance direction, kitchen position, and staircase design. Getting this right from the start avoids expensive rework later.<br>WHAT WE WILL COVER:<br>•  Q63 — How important is Vastu to your family?<br>•  Q64 — If Vastu conflicts with layout, which wins?<br>•  Q65 — Any specific entrance direction considered auspicious?<br>•  Q66 — Beliefs about what should not be above what?<br>•  Q67 — Preferred number of staircase steps?<br>•  Q68 — Tulsi spot or small courtyard?<br>•  Q69 — Any other beliefs or traditions?<br>⏱  Estimated time: 3–6 minutes  \|  Vastu fields are EDITABLE — but once Track A runs, room positions are locked.<br>If Vastu is not important, just say 'skip' and I will proceed without Vastu rules. |
| --- |




| Q63 | How important is Vastu Shastra to your family — strict, general guidance, or not important? | V1 | MCQ | preferences.vastu_compliance_level | RESPECTFUL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Respectful and neutral — no judgment either way. Create a safe space to answer honestly.<br>Vastu Shastra — how important is it for your home? Strict: Every room, door, and window follows Vastu rules. General: We follow the spirit of Vastu where practical. Not important: Design for function and aesthetics only. All three are completely valid. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Vastu Shastra — how important is it for your home? Strict: Every room, door, and window follows Vastu rules. General: We follow the spirit of Vastu where practical. Not important: Design for function and aesthetics only. All three are completely valid. | वास्तु शास्त्र — कितना ज़रूरी? कड़ा: हर चीज़ वास्तु के अनुसार। सामान्य: जहाँ व्यावहारिक हो। ज़रूरी नहीं: सिर्फ फंक्शन। | Vastu — strict / general / not important? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Strict Vastu | AI applies all Vastu rules as hard constraints. Q64–Q69 all asked. | preferences.vastu_compliance_level=strict | All rooms Vastu-positioned. Hard constraints in layout algorithm. | Vastu positioning may reduce layout efficiency 5–15%. May require slightly larger plot. |
| General guidance | AI applies main principles but won't override layout for minor points. Flags significant deviations. | preferences.vastu_compliance_level=general | Vastu as soft preference. Tiebreaker when options are equal. Conflicts flagged. | Minimal layout impact. |
| Not important | AI skips entire Block E (Q64–Q69). Proceeds purely functionally. | preferences.vastu_compliance_level=none | 6 questions skipped. Layout purely functional. | No impact. Maximum layout efficiency. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User seems unsure | 'Simple test: if a bedroom ended up in the south-west (Vastu-unfavourable), would it genuinely bother you? If yes — go general or strict. If not — skip it.' | Helps identify actual comfort level without jargon. |
| Joint family — parents want strict but user doesn't | 'Very common. I suggest general Vastu — enough that parents are comfortable, with flexibility where it matters for function. Good middle ground?' | General compliance is usually the diplomatic joint-family solution. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Strict vs General vs No Vastu**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Strict: Family feels settled, no regrets later, traditional value preserved | －  Strict: Some rooms may be suboptimal for light/access |
| ＋  General: Best of both worlds — Vastu-positive without sacrificing layout | －  General: May not satisfy strict followers in family |
| ＋  None: Maximum design freedom, most efficient layout | －  None: Believers may feel unsettled |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>If anyone in the family genuinely believes in Vastu — apply at least general compliance. The peace of mind is real. Full strict compliance is worth it if primary occupants are devout followers. The layout cost is small; the daily emotional benefit is significant. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q64 | If Vastu rules conflict with your preferred layout, which takes priority? | V2 | MCQ | preferences.vastu_vs_layout_priority | DIPLOMATIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Diplomatic and clear — resolves conflicts upfront. Frame as a practical planning tool.<br>Sometimes Vastu and the ideal layout pull in different directions. For example: Vastu says kitchen in south-east, but the best layout puts it north-west. Which takes priority? Vastu wins: Accept the layout compromise for compliance. Layout wins: Apply Vastu where it fits naturally, function wins in conflict. Case by case: I flag each conflict with the specific trade-off. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Sometimes Vastu and the ideal layout pull in different directions. For example: Vastu says kitchen in south-east, but the best layout puts it north-west. Which takes priority? Vastu wins: Accept the layout compromise for compliance. Layout wins: Apply Vastu where it fits naturally, function wins in conflict. Case by case: I flag each conflict with the specific trade-off. | वास्तु और लेआउट टकराएं तो कौन पहले? वास्तु: लेआउट में समझौता। लेआउट: वास्तु जहाँ फिट हो। केस बाय केस: मैं हर conflict दिखाऊं। | Vastu vs layout conflict — which wins? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Vastu always wins | Vastu as hard constraints. Functional sub-optimalities accepted where Vastu requires. | preferences.vastu_vs_layout_priority=vastu | Hard Vastu constraints in layout algorithm. | May reduce functional efficiency. Some rooms suboptimal for light/access. |
| Layout wins, Vastu where it fits | Vastu ignored as hard constraint. Compliance score shown in Track B. Deviations informational. | preferences.vastu_vs_layout_priority=layout | Maximum functional efficiency. Vastu compliance may be partial. | Maximum layout efficiency. |
| Case by case | Each conflict flagged with Vastu rule, layout alternative, cost of each option. User decides. | preferences.vastu_vs_layout_priority=case_by_case | Conflict engine raises Vastu conflicts as user decisions. | Slight delay reviewing each conflict. Best outcome for most families. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks for suggestion | 'My suggestion: case by case. Most Vastu rules align naturally with good design. True conflicts are rare — usually 2–3 times at most. Seeing the specific trade-off is always better than a blanket rule.' | Case-by-case is most satisfying for most users. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Choose case-by-case. In practice, major Vastu rules (entrance, kitchen, master bedroom, pooja room) naturally align with good design on most plots. True conflicts are rare. When they arise, seeing the specific trade-off is always better than a blanket rule. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q65 | Is there a specific entrance direction your family considers auspicious or inauspicious? | V2 | MCQ | preferences.auspicious_entrance_direction | RESPECTFUL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Respectful and specific — individual family beliefs beyond standard Vastu.<br>Beyond standard Vastu entrance rules — does your family have a specific belief about which direction the main door should face? Some families avoid south-facing entrances regardless of plot orientation. Others have a specific family-auspicious direction. If you have a specific preference, tell me now so it is built in from the start. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Beyond standard Vastu entrance rules — does your family have a specific belief about which direction the main door should face? Some families avoid south-facing entrances regardless of plot orientation. Others have a specific family-auspicious direction. If you have a specific preference, tell me now so it is built in from the start. | सामान्य वास्तु से परे — मुख्य दरवाज़े की विशेष दिशा? कुछ परिवार दक्षिण मुख से बचते हैं। | Family-specific entrance direction belief? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| North or East preferred | Entrance placed on north or east wall. If south/west plot, entrance shifted to north/east side of boundary. | preferences.auspicious_entrance_direction=north_east | Entrance placement constraint in layout algorithm. | Minor driveway adjustment on non-north/east plots. |
| Avoid south entrance | South-facing plot: entrance shifted to SE corner or east side per Vastu dwara rules. | preferences.auspicious_entrance_direction=avoid_south | Entrance shifted to SE or east on south-facing plots. | Minor layout adjustment for south-facing plots. |
| Specific family direction | Custom direction stored. Entrance placement locked to this constraint. | preferences.auspicious_entrance_direction=custom | Custom direction as hard layout constraint. | Depends on plot orientation. |
| No specific preference | Standard Vastu entrance rules applied (north/east preferred). | preferences.auspicious_entrance_direction=vastu_standard | Standard Vastu rules applied. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has a specific Vastu consultant | 'Share their recommendations after your consultation. I can incorporate specific room positions or orientations they prescribe into the design.' | Specific consultant guidance can be incorporated into the design. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Apply your family's specific belief — not the generic Vastu rule if it differs. A home where the family feels settled from day one is the goal. If the family has a specific held belief about entrance direction, it costs nothing to honour it in the design. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q66 | Do you have any beliefs about which room should not be above which — like no bedroom above the pooja room? | V2 | FREE | preferences.vertical_stacking_beliefs | ATTENTIVE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Attentive and respectful — deeply personal belief. Ask gently, listen carefully.<br>In a multi-floor home, some families believe certain rooms should not be directly above others. Most common: no bedroom above the pooja room. Some also avoid kitchen above pooja room, or bedroom above the prayer space. Do you have any such preferences? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| In a multi-floor home, some families believe certain rooms should not be directly above others. Most common: no bedroom above the pooja room. Some also avoid kitchen above pooja room, or bedroom above the prayer space. Do you have any such preferences? | मल्टी-फ्लोर घर में — कौन सा कमरा किसके ऊपर नहीं? सबसे आम: पूजा कक्ष के ऊपर बेडरूम नहीं। | No bedroom above pooja room — any stacking beliefs? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| No bedroom above pooja room | Pooja room positioned so only non-bedroom (staircase, living, store) is above it on upper floor. | preferences.vertical_stacking_beliefs=['no_bedroom_above_pooja'] | Layout constraint: pooja room below → non-bedroom zone above. | Minor layout complexity. Usually achievable. |
| No kitchen above pooja room | Kitchen and pooja room not vertically aligned across floors. | preferences.vertical_stacking_beliefs=['no_kitchen_above_pooja'] | Vertical alignment check in layout algorithm. | Easy to accommodate. |
| Multiple stacking beliefs | All stacking preferences stored as constraints in layout algorithm. | preferences.vertical_stacking_beliefs=[...] | Multiple vertical alignment constraints. | More complex layout. |
| None / single floor | No stacking constraint needed. Single floor homes unaffected. | preferences.vertical_stacking_beliefs=none | No constraint. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User unsure about stacking beliefs | 'No problem — if you are not sure, standard Vastu placement naturally avoids most problematic stacking (pooja room in NE corner usually means upper floor has only light use above it). Just say skip if you want to use Vastu defaults.' | Standard Vastu naturally avoids most stacking issues. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If anyone in the family holds this belief — honour it. It adds a layout constraint but is almost always achievable. Much easier to design for now than to explain after the slab is poured why the bedroom is above the pooja room. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q67 | Do you have a preference for the number of steps in your staircase — any auspicious number? | V2 | FREE | preferences.auspicious_stair_count | SPECIFIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Light and curious — a specific Vastu detail. Quick to ask and answer.<br>A specific Vastu detail — does your family have a preferred number of staircase steps? Traditionally, an odd number is considered auspicious (11, 15, 17, 21 are common). Do you have a specific number, or shall I just use odd as the default? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| A specific Vastu detail — does your family have a preferred number of staircase steps? Traditionally, an odd number is considered auspicious (11, 15, 17, 21 are common). Do you have a specific number, or shall I just use odd as the default? | सीढ़ियों की संख्या — कोई शुभ अंक? पारंपरिक: विषम संख्या — 11, 15, 17, 21। | Staircase step count — odd preferred? Any specific number? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Specific number (e.g. 17, 21) | Staircase designed with specified count. Riser height = floor height ÷ step count. Flag if structurally impractical. | preferences.auspicious_stair_count=17 | Step count as staircase design constraint. Riser 150–190mm range maintained. | No cost impact if within practical range. |
| Odd number, any | Staircase rounded to nearest comfortable odd count for floor height. Typically 15 or 17 for standard G+1. | preferences.auspicious_stair_count=odd_any | Staircase algorithm rounds to nearest odd number. | No cost impact. |
| No preference | Structurally optimal step count for floor height. Usually 15–18 steps for G+1. | preferences.auspicious_stair_count=none | Standard staircase. Riser 165–175mm, tread 250–275mm. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks what happens if preferred count doesn't work structurally | 'If 21 steps in a standard G+1 gives a riser of 143mm — too short and awkward to climb. I will find the nearest comfortable odd number and confirm with you before finalising.' | Always flag if preferred step count gives uncomfortable riser height. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>Default to odd step count (standard Vastu) unless you have a specific family preference. The structural algorithm will find the nearest comfortable odd number. Zero-cost Vastu accommodation. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q68 | Do you want a tulsi planting spot or a small courtyard for a traditional outdoor element? | V2 | YES/NO | preferences.has_tulsi_spot | WARM |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Warm and traditional — tulsi is a living tradition in Indian homes. Acknowledge its significance.<br>A tulsi spot — do you want one? Traditionally placed in the north-east or centre of the home. Can be a simple raised planter in the courtyard, a dedicated niche in the balcony, or a garden corner. Do you want this designed in? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| A tulsi spot — do you want one? Traditionally placed in the north-east or centre of the home. Can be a simple raised planter in the courtyard, a dedicated niche in the balcony, or a garden corner. Do you want this designed in? | तुलसी का कोना — चाहते हैं? पारंपरिक: उत्तर-पूर्व में। साधारण उठी हुई क्यारी — आंगन या बालकनी। | Tulsi spot — NE corner, courtyard, balcony? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — dedicated spot | Raised planter in NE zone. Drainage point. Stone or brick surround. Daily watering access. | preferences.has_tulsi_spot=true | Site plan: raised planter NE zone. Track C exterior: planter design. | Raised planter: Rs. 3,000–12,000 depending on material. |
| Yes — flexible placement | Balcony or garden planter. No strict NE constraint. | preferences.has_tulsi_spot=true, placement=flexible | Balcony planter design in Track C. | Rs. 2,000–8,000. |
| No | No dedicated planting element. | preferences.has_tulsi_spot=false | No provision. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| Upper floor home, no ground access | 'No problem — a balcony planter or window ledge with drainage tray works perfectly. Many apartment families do this. I will design the balcony with a specific planter niche.' | Upper floor homes can have tulsi spot on balcony. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>If your family observes a daily tulsi practice — design it in from the start. A raised planter with the right position and drainage is much better than an afterthought pot. Costs under Rs. 10,000 and carries significant daily meaning. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q69 | Any other beliefs, traditions, or family-specific requirements that should influence the design? | V2 | FREE | preferences.custom_beliefs_notes | OPEN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Open and genuinely curious — the catch-all for everything not covered. Warm and attentive.<br>Last Vastu question — anything else your family believes in or follows that should be reflected in the design? Specific room positions, directions for particular rooms, a chowk (central courtyard), or any family-specific tradition not yet covered. No right or wrong answer — anything you share helps me design a home that feels truly right for your family. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Last Vastu question — anything else your family believes in or follows that should be reflected in the design? Specific room positions, directions for particular rooms, a chowk (central courtyard), or any family-specific tradition not yet covered. No right or wrong answer — anything you share helps me design a home that feels truly right for your family. | और कोई मान्यता या परंपरा? जैसे चौक, किसी कमरे की विशेष दिशा, पारंपरिक तत्व। | Other belief — chowk / specific room direction / family tradition? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Wants a central chowk | AI explores whether plot size allows a central courtyard. Flags as design priority. Central open-to-sky area in floor plan. | preferences.custom_beliefs_notes='chowk_requested' | Layout algorithm prioritises central courtyard. Structural design adjusts around courtyard perimeter. | Chowk reduces BUA but provides light and ventilation. 40–100 sqft depending on size. |
| Specific room direction | Custom direction stored as hard layout constraint for that room. | preferences.custom_beliefs_notes='[room]_direction=[dir]' | Custom room direction constraint in layout algorithm. | Depends on plot orientation. |
| No additional beliefs | Block E complete. Moving to Block F. | preferences.custom_beliefs_notes=none | No additional constraints. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User mentions something unusual or very specific | 'I want to understand this correctly. Can you describe what it means practically in the design? For example, if you say no room should face west — does that mean no windows on the west wall, or that the room entrance door should not face west?' | Specific beliefs need practical spatial interpretation. |


**AI PREFERRED OPTION**

| ●  Your Call — both options work equally well<br>Share everything — even if it sounds minor. A tradition that influences how your family feels at home every day is worth 5 minutes of design attention. ArchAI can accommodate most traditional requirements without significant structural or cost impact. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 26: ArchAI_QB_BlockF_Q70-81.docx -->

# ArchAI_QB_BlockF_Q70-81.docx

**ArchAI — V1/V2 Question Bank**
**Block F — Materials & Finishes  |  Questions 70–81**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block is about what your home will look like and feel like — the materials on your floors, walls, counters, windows, and exterior. 12 questions. All fields EDITABLE before Track C finalises.<br>WHY THESE QUESTIONS MATTER:<br>Material choices define the visual quality, maintenance burden, and long-term cost of your home. The difference between a home that looks good for 2 years vs 20 years is almost entirely in this block. These choices also drive 30–40% of your total project cost.<br>WHAT WE WILL COVER:<br>•  Q70 — Overall finish quality tier?<br>•  Q71 — Flooring material preference<br>•  Q72 — Kitchen countertop material<br>•  Q73 — Exterior finish preference<br>•  Q74 — Window frame material<br>•  Q75 — Grills on windows and balconies?<br>•  Q76 — Main door preference<br>•  Q77 — False ceilings — which rooms?<br>•  Q78 — Warm or cool colour palette?<br>•  Q79 — Kitchen cabinet finish<br>•  Q80 — Any material allergies or exclusions?<br>•  Q81 — Eco-friendly materials preference?<br>⏱  Estimated time: 8–12 minutes  \|  All material fields are EDITABLE — they feed directly into Track C and BOQ.<br>If unsure about specific materials, just tell me your budget level and colour preference — I will recommend the right options. |
| --- |




| Q70 | What overall quality of finishes are you aiming for — basic functional, good mid-range, premium, or luxury? | V2 | MCQ | interior.finish_quality_tier | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Non-judgmental and anchoring — all tiers are valid. Frame around value, not luxury.<br>Finishes — the quality level of materials throughout the home. Basic functional: Practical and clean. Rs. 30–60/sqft tile, laminate cabinets, emulsion paint. Good mid-range: A noticeable step up. Rs. 80–150/sqft tile, good modular kitchen, textured paint. Premium: Genuinely luxurious. Rs. 200–400/sqft tile, solid wood details, premium fixtures. Luxury: The best of everything. Rs. 500+/sqft, imported materials, bespoke joinery. Which level fits your vision and budget? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Finishes — the quality level of materials throughout the home. Basic functional: Practical and clean. Rs. 30–60/sqft tile, laminate cabinets, emulsion paint. Good mid-range: A noticeable step up. Rs. 80–150/sqft tile, good modular kitchen, textured paint. Premium: Genuinely luxurious. Rs. 200–400/sqft tile, solid wood details, premium fixtures. Luxury: The best of everything. Rs. 500+/sqft, imported materials, bespoke joinery. Which level fits your vision and budget? | फिनिश गुणवत्ता: बेसिक: Rs. 30–60/sqft टाइल। मिड-रेंज: Rs. 80–150/sqft। प्रीमियम: Rs. 200–400/sqft। लग्जरी: Rs. 500+। | Finish quality — basic / mid-range / premium / luxury? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Basic functional | Clean, practical finishes. Vitrified tile basic, laminate kitchen, emulsion paint. | interior.finish_quality_tier=basic | Track C: economy tier. Vitrified tile Rs. 35–60/sqft. Laminate kitchen. | Lowest material cost. Clean and neat but not luxurious. |
| Good mid-range | The sweet spot. Quality materials that look good and last 15–20 years. | interior.finish_quality_tier=mid_range | Track C: standard tier. Vitrified tile Rs. 80–150/sqft. Good modular kitchen. OBD paint. | Most common. Best value for quality. |
| Premium | Premium materials throughout — marble or large-format tile, lacquered kitchen, high-end fixtures. | interior.finish_quality_tier=premium | Track C: premium tier. Rs. 200–400/sqft tile. Lacquer/PU kitchen. Premium paint. | 30–50% higher material cost vs mid-range. |
| Luxury | Best of everything — imported stone, custom joinery, bespoke kitchen, smart fittings. | interior.finish_quality_tier=luxury | Track C: luxury tier. No material compromises. | 2–4× mid-range material cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| Premium in living room, basic elsewhere | 'Mixed-tier design — very smart! High-quality in spaces guests see, practical elsewhere. I will note this as a room-specific finish plan. Very common and great value approach.' | Mixed-tier is the most cost-efficient premium strategy. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Basic vs Mid-range vs Premium finishes**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Basic: Lowest cost, easy to replace, widely available | －  Basic: Looks dated sooner, harder to resell at top price |
| ＋  Mid-range: Best value — good look, 15–20 year life, huge selection | －  Mid-range: Not the wow factor of premium (but often indistinguishable in photos) |
| ＋  Premium: Genuinely impressive, 25–30 year life, better tactile experience | －  Premium: 30–50% higher material cost, imported items have lead times |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Mid-range is right for 80% of Indian families. Good quality that looks great for 15–20 years without premium cost. Only go premium if finish quality is a genuine priority. Basic is fine for rental properties or tight budgets. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q71 | What flooring material do you prefer — tiles, marble, wood, or something else? | V2 | FREE | interior.flooring_preference | DESIGN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Design-curious and helpful — flooring is personal. Open the conversation, guide gently.<br>Flooring — what are you drawn to? Vitrified tiles: Most common in Indian homes. Easy to clean, durable, huge variety. Rs. 40–300/sqft. Marble: Classic and luxurious. High maintenance, slippery when wet. Rs. 150–1,200/sqft. Engineered wood: Warm and beautiful. Not ideal in humid zones. Rs. 120–250/sqft. Epoxy or polished concrete: Modern, seamless. Rs. 80–200/sqft. Any strong preferences or things you definitely do not want? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Flooring — what are you drawn to? Vitrified tiles: Most common in Indian homes. Easy to clean, durable, huge variety. Rs. 40–300/sqft. Marble: Classic and luxurious. High maintenance, slippery when wet. Rs. 150–1,200/sqft. Engineered wood: Warm and beautiful. Not ideal in humid zones. Rs. 120–250/sqft. Epoxy or polished concrete: Modern, seamless. Rs. 80–200/sqft. Any strong preferences or things you definitely do not want? | फ़र्श — आप क्या पसंद करते हैं? विट्रिफाइड: सबसे आम। Rs. 40–300/sqft। संगमरमर: क्लासिक। Rs. 150–1,200/sqft। लकड़ी: गर्म। Rs. 120–250/sqft। | Flooring — tile / marble / engineered wood / epoxy? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Vitrified tile | AI asks preferred size and finish. Large format (800×800+) for modern look. | interior.flooring_preference=vitrified_tile | Track C: vitrified tile per room. Size preference. Anti-slip spec for bathrooms (R10). | Rs. 40–300/sqft depending on brand and size. |
| Marble (natural stone) | AI flags: needs sealing every 2–3 years, stains from turmeric and acids, slippery when wet. Asks if maintenance is acceptable. | interior.flooring_preference=marble | Track C: marble specified. Sealing spec. Non-slip treatment for wet areas. | Rs. 150–1,200/sqft depending on marble type. |
| Engineered wood | AI recommends engineered over solid wood for Ahmedabad's climate. Much more dimensionally stable. | interior.flooring_preference=engineered_wood | Track C: engineered wood for bedrooms. Tile for kitchen, bathrooms, utility. | Engineered wood: Rs. 120–250/sqft. |
| AI recommendation | Based on mid-range budget and Ahmedabad climate: large format vitrified tile for living/dining/kitchen, wood-look vitrified tile for bedrooms. | interior.flooring_preference=ai_recommended | AI selects based on finish quality tier, climate, and budget. | Recommendation targets best value in stated budget tier. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants wood in bathrooms | 'Wood in bathrooms warps over time even with sealing. A wood-look tile in large format matte finish is visually indistinguishable from wood in most lighting and handles moisture perfectly. Want me to suggest this option?' | Wood in wet areas is problematic. Guide toward wood-look tile. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Vitrified tile vs Natural marble vs Engineered wood**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Tile: Lowest cost, hardest surface, zero maintenance, huge variety | －  Tile: Hard underfoot, grout lines collect dirt |
| ＋  Marble: Timeless beauty, unique veining, ages gracefully | －  Marble: Expensive, requires sealing, stains easily, slippery when wet |
| ＋  Wood: Warmth underfoot, great for bedrooms, absorbs sound | －  Wood: Not suitable for wet areas, expands in humidity, risk of wood-boring insects in Gujarat |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For most Indian homes in Ahmedabad: large-format vitrified tile (800×800 or 600×1200) for all common areas and bathrooms, warm-toned vitrified tile (wood-look or stone-look) for bedrooms. 95% of the aesthetic benefit of marble or wood at 20–40% of the cost with zero maintenance. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q72 | What material do you prefer for your kitchen countertop? | V2 | MCQ | rooms.kitchen.countertop_material | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and specific — daily-use decision. Help the user think through real use.<br>Kitchen countertop — most-used surface in your home. Granite: Most popular in Indian kitchens. Durable, heat-resistant, stain-resistant. Rs. 120–300/sqft. Quartz: Non-porous, consistent pattern, very durable. Rs. 200–500/sqft. Marble: Beautiful but high-maintenance — turmeric and lemon stain it within weeks. Not recommended for serious Indian cooking. Corian: Seamless, hygienic, repairable. Rs. 250–500/sqft. Stainless steel: Restaurant-grade, heat-proof, industrial aesthetic. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Kitchen countertop — most-used surface in your home. Granite: Most popular in Indian kitchens. Durable, heat-resistant, stain-resistant. Rs. 120–300/sqft. Quartz: Non-porous, consistent pattern, very durable. Rs. 200–500/sqft. Marble: Beautiful but high-maintenance — turmeric and lemon stain it within weeks. Not recommended for serious Indian cooking. Corian: Seamless, hygienic, repairable. Rs. 250–500/sqft. Stainless steel: Restaurant-grade, heat-proof, industrial aesthetic. | किचन काउंटरटॉप: ग्रेनाइट: Rs. 120–300/sqft — सबसे लोकप्रिय। क्वार्ट्ज़: Rs. 200–500/sqft। संगमरमर: सुंदर पर ज़्यादा मेंटेनेंस। कोरियन: Rs. 250–500/sqft। | Kitchen countertop — granite / quartz / marble / Corian / steel? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Granite | AI specifies Black Galaxy, Tan Brown, or palette-appropriate option. 600mm depth, ogee edge. | rooms.kitchen.countertop_material=granite | Track C: granite countertop. Sealing spec included. | Rs. 120–300/sqft. Most cost-effective for Indian cooking. |
| Quartz | AI flags: do not put very hot pots directly on quartz — can discolour. Always use a trivet. | rooms.kitchen.countertop_material=quartz | Track C: quartz specified. Heat-protection advisory. | Rs. 200–500/sqft. No sealing needed. |
| Marble (kitchen) | AI strongly flags: turmeric, lemon, and acidic cleaners stain marble within weeks. Asks if user is sure or wants quartz with marble look instead. | rooms.kitchen.countertop_material=marble | Track C: marble with maintenance advisory. SAN_INT_001 flag raised. | Rs. 200–600/sqft. Beautiful but very high-maintenance in Indian kitchen. |
| Stainless steel | AI notes: very hygienic, heat-proof, industrial aesthetic. Scratches over time but does not stain. | rooms.kitchen.countertop_material=stainless_steel | Track C: SS countertop. Gauge and finish specified. | Rs. 150–300/sqft for good quality SS. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants marble but cooks seriously | 'Turmeric is the enemy of white marble. For the marble look with Indian cooking: Calacatta quartz is visually almost identical to Italian marble, completely non-porous, and handles an Indian kitchen perfectly. Want me to recommend this?' | Marble + serious Indian cooking = staining near-certainty. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Granite vs Quartz in Indian kitchens**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Granite: Heat-proof (put hot vessels directly), Rs. 120–300/sqft, natural variation, timeless | －  Granite: Needs sealing every 2–3 years, natural variation means pattern can't be exactly specified |
| ＋  Quartz: Non-porous (no bacteria), no sealing needed, consistent appearance, scratch-resistant | －  Quartz: Cannot take direct heat — use trivet, Rs. 200–500/sqft, not natural stone |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>For Indian cooking households: granite is the most practical choice. Handles direct heat, resists staining with basic sealing, looks great for 20+ years. Quartz is a great upgrade for zero-maintenance. Avoid marble in any kitchen with serious cooking. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q73 | What exterior finish do you prefer for the outside of your home? | V2 | MCQ | exterior.finish_preference | VISUAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Visual and aspirational — the exterior is what the world sees first.<br>Exterior finish options: Smooth exterior paint: Clean, modern. Rs. 15–30/sqft every 7–10 years. Textured paint: Character but traps algae in Ahmedabad's climate. Not recommended for exposed surfaces. Natural stone cladding: Premium, very durable. Rs. 80–250/sqft. Combination: Stone base + smooth paint upper — very popular premium look. Exposed brick: Raw and beautiful on protected surfaces. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Exterior finish options: Smooth exterior paint: Clean, modern. Rs. 15–30/sqft every 7–10 years. Textured paint: Character but traps algae in Ahmedabad's climate. Not recommended for exposed surfaces. Natural stone cladding: Premium, very durable. Rs. 80–250/sqft. Combination: Stone base + smooth paint upper — very popular premium look. Exposed brick: Raw and beautiful on protected surfaces. | बाहरी फिनिश: स्मूथ पेंट: Rs. 15–30/sqft। टेक्सचर: अहमदाबाद में काई की समस्या। पत्थर क्लैडिंग: Rs. 80–250/sqft। कॉम्बिनेशन: सबसे लोकप्रिय। | Exterior finish — smooth paint / stone / combination? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Smooth exterior paint | AI specifies weathershield with anti-algae additive. Lasts 8–10 years in Ahmedabad. | exterior.finish_preference=smooth_paint | Track C: smooth weathershield. Anti-algae additive. Asian Paints Apex or Dulux Weathershield. | Rs. 15–25/sqft. Repainting every 8–10 years. |
| Textured paint | AI flags: texture traps algae in Ahmedabad's monsoon. After 3–4 years looks dirty/patchy. Recommends smooth for exposed surfaces, texture only under overhangs. | exterior.finish_preference=textured_paint | ADV_LOW_MAIN_001 raised. User must acknowledge maintenance risk. | Rs. 20–35/sqft. Higher maintenance frequency. |
| Stone cladding | AI specifies sandstone or slate. Both handle Ahmedabad weather extremely well. | exterior.finish_preference=stone_cladding | Track C: stone cladding spec. Sealing recommended. | Rs. 80–250/sqft. Very durable — 30+ year life. |
| Combination (stone base + paint upper) | The most popular premium exterior in Gujarat right now. Stone at plinth/GF level, smooth weathershield above. | exterior.finish_preference=combination | Track C: stone plinth band height. Paint above. Transition detail in elevation. | Stone: Rs. 80–200/sqft. Paint: Rs. 15–25/sqft. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants white exterior | 'Pure white turns grey-green with algae within 2–3 monsoons in Ahmedabad. A warm off-white or light cream with anti-algae additive holds its look much better — visually almost identical. Want to go slightly warm rather than pure white?' | Pure white is most maintenance-heavy in Ahmedabad climate. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Smooth paint vs Stone cladding**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Smooth paint: Lower cost, wide colour choice, repainting refreshes look completely | －  Smooth paint: Repainting every 8–10 years (Rs. 30,000–80,000 each time) |
| ＋  Stone: No repainting ever, genuinely premium look, natural texture, ages beautifully | －  Stone: Higher upfront cost, skilled mason needed, harder to change colour |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For Ahmedabad: smooth weathershield with anti-algae additive is the best low-maintenance choice. If budget allows: stone cladding at plinth level with smooth paint above — premium look, very low maintenance, natural insulation at lowest floor where heat gain is highest. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q74 | What material do you prefer for your window frames — aluminium, UPVC, wood, or steel? | V2 | MCQ | interior.window_frame_preference | EDUCATIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and informative — most users don't know the differences. Be genuinely helpful.<br>Window frames — the material makes a big difference to performance. Aluminium: Most common. Lightweight, durable, low maintenance. But conducts heat — windows feel warm to touch in summer. UPVC: Better insulation than aluminium, does not conduct heat, very low maintenance. Premium option. Wood: Beautiful but high maintenance in Gujarat's climate — warps, needs repainting every few years. Steel: Industrial look, very strong, can rust without proper coating. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Window frames — the material makes a big difference to performance. Aluminium: Most common. Lightweight, durable, low maintenance. But conducts heat — windows feel warm to touch in summer. UPVC: Better insulation than aluminium, does not conduct heat, very low maintenance. Premium option. Wood: Beautiful but high maintenance in Gujarat's climate — warps, needs repainting every few years. Steel: Industrial look, very strong, can rust without proper coating. | खिड़की के फ्रेम: एल्युमिनियम: सबसे आम। Rs. 250–450/sqft। यूपीवीसी: बेहतर इन्सुलेशन। Rs. 350–650/sqft। लकड़ी: सुंदर, ज़्यादा मेंटेनेंस। स्टील: इंडस्ट्रियल लुक। | Window frames — aluminium / UPVC / wood / steel? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Aluminium | AI specifies 3–4mm section with powder-coated anodised finish for Ahmedabad's climate. | interior.window_frame_preference=aluminium | Track C: aluminium windows. Section thickness. Powder-coat colour. Double glazing option for west-facing. | Rs. 250–450/sqft. Most cost-effective. |
| UPVC | AI recommends UPVC specifically for west-facing windows where afternoon heat is the biggest problem. | interior.window_frame_preference=upvc | Track C: UPVC sections. Double glazing specification. | Rs. 350–650/sqft. 20–30% premium over aluminium. Very worth it on west-facing windows. |
| Wood | AI suggests wood only for protected interior-facing openings. Aluminium or UPVC on exterior-exposed ones. | interior.window_frame_preference=wood | Track C: wood specified with maintenance advisory. Teak or sheesham. Preservative treatment. | Rs. 500–1,000/sqft. Highest cost and maintenance. |
| AI recommendation | For Ahmedabad: aluminium for most windows, UPVC for west and south-facing where heat gain is highest. | interior.window_frame_preference=ai_recommended | Cost-optimised mix of aluminium and UPVC. | Best balance of cost and performance per orientation. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks about double glazing | 'Double glazing (two panes with air or argon gap) reduces heat gain and noise significantly. In Ahmedabad, highly recommended for west-facing windows. Adds Rs. 80–150/sqft over single glazing but can reduce room temperature 3–5°C on west-facing rooms in summer.' | Double glazing is meaningful upgrade in Ahmedabad climate for west-facing rooms. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Aluminium vs UPVC windows**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Aluminium: Lower cost, widely available, very slim profiles (more glass less frame), recyclable | －  Aluminium: Conducts heat (frame gets hot in summer) |
| ＋  UPVC: Better insulation, no heat conduction, quieter, no corrosion, no painting needed | －  UPVC: Higher cost, thicker profiles, limited colour range, not suitable for very large spans |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Aluminium with good powder coating is right for most windows. Upgrade to UPVC specifically on west and south-facing openings where heat gain is real. Extra cost pays back in comfort within the first summer. Avoid wood in Ahmedabad's climate unless in a very protected covered area. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q75 | Do you want grills on windows and balconies — security grills, decorative grills, or none? | V2 | MCQ | interior.grill_preference | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and safety-conscious — matter-of-fact.<br>Window and balcony grills — do you want them? Security grills: Standard MS. Functional, no aesthetic. Decorative grills: Designed patterns — traditional jali, geometric. Adds character. None: Modern, clean. Common in gated communities or upper floors. Combination: Grills on ground floor only, open on upper floors? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Window and balcony grills — do you want them? Security grills: Standard MS. Functional, no aesthetic. Decorative grills: Designed patterns — traditional jali, geometric. Adds character. None: Modern, clean. Common in gated communities or upper floors. Combination: Grills on ground floor only, open on upper floors? | ग्रिल: सिक्योरिटी: साधारण MS। डेकोरेटिव: डिज़ाइन पैटर्न। कोई नहीं: आधुनिक, साफ़। | Window grills — security / decorative / none / GF only? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Security grills all windows | Standard MS grills throughout. Hinged grill on one window per room for emergency egress. | interior.grill_preference=security_all | Track C: MS grills all windows. Powder-coat colour. Emergency egress hinged grill. | Rs. 80–150/sqft of grill area. |
| Decorative grills | Traditional jali, geometric chevron, or vertical bars with decorative ends. Designed in Track C elevation. | interior.grill_preference=decorative | Track C: grill design pattern. Elevation drawings include grill pattern. | Rs. 120–300/sqft depending on pattern complexity. |
| Ground floor only | Security where it matters, clean aesthetic above. | interior.grill_preference=ground_floor_only | Track C: Grills on GF. Open on FF and above. Balcony railing only above. | Lower cost vs all-floor grills. |
| No grills | Balcony safety railings per NBC (minimum 1.0m height). Window sill heights per NBC. | interior.grill_preference=none | No grill drawings. NBC-compliant balcony railings. | No grill cost. Security managed by other means. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has small children, wants no grills | 'With small children, NBC requires balcony railings minimum 1.0m high with vertical bars no more than 100mm apart. I will make all balcony railings child-safe regardless of grill preference.' | Child safety railings are mandatory regardless of grill choice. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For independent homes not in a gated community: security grills on ground floor are strongly recommended. Upper floors can be grill-free for cleaner look. Decorative grills are a great middle ground. Traditional Gujarati jali pattern looks particularly good on contemporary-Indian style homes. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q76 | What kind of main door do you prefer — solid wood, engineered wood, steel, or modern flush? | V2 | MCQ | interior.main_door_preference | DESIGN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Proud and design-forward — the main door is the first impression of the home.<br>The main door — the first thing everyone sees. Solid wood (teak/sheesham): Traditional, warm, prestigious. Needs maintenance every few years. Rs. 25,000–80,000+. Engineered wood: Similar look, more stable in humidity. Rs. 15,000–40,000. Steel door with wood finish: Very secure, fire-rated. Modern apartment look. Rs. 12,000–35,000. Modern flush door with laminate/PU: Sleek, minimal, contemporary. Rs. 15,000–45,000. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| The main door — the first thing everyone sees. Solid wood (teak/sheesham): Traditional, warm, prestigious. Needs maintenance every few years. Rs. 25,000–80,000+. Engineered wood: Similar look, more stable in humidity. Rs. 15,000–40,000. Steel door with wood finish: Very secure, fire-rated. Modern apartment look. Rs. 12,000–35,000. Modern flush door with laminate/PU: Sleek, minimal, contemporary. Rs. 15,000–45,000. | मुख्य दरवाज़ा: सॉलिड लकड़ी: Rs. 25,000–80,000+। एंजीनियर्ड वुड: Rs. 15,000–40,000। स्टील: Rs. 12,000–35,000। फ्लश: Rs. 15,000–45,000। | Main door — solid wood / engineered wood / steel / flush? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Solid wood | AI specifies teak or sheesham with natural oil or polyurethane coat. 50+ year lifespan. | interior.main_door_preference=solid_wood | Track C: solid wood door. Frame, architrave, hardware. Maintenance schedule noted. | Rs. 25,000–80,000+. |
| Engineered wood | AI notes: much more dimensionally stable in Ahmedabad's climate. Nearly identical appearance to solid wood. | interior.main_door_preference=engineered_wood | Track C: engineered wood door with veneer finish. | Rs. 15,000–40,000. Best value for premium look. |
| Steel door | AI notes: security-first. Good quality steel door with wood or laminate finish panel looks identical to wood from outside. Better security and fire rating. | interior.main_door_preference=steel | Track C: steel door with finish panel. Security features. Fire rating if required. | Rs. 12,000–35,000. Best security-to-cost ratio. |
| Modern flush door | AI notes: clean, minimal, contemporary. PU finish in a bold colour can make the door a real design feature. | interior.main_door_preference=flush | Track C: flush door. Finish and colour. Hardware. | Rs. 15,000–45,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants carved door | 'A carved door — beautiful. Sheesham or teak with traditional motifs is the classic choice. Carving detail adds Rs. 8,000–25,000 to the base door cost depending on complexity. Shall I note this as the design direction?' | Carved doors are meaningful design elements in traditional Indian homes. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Solid wood vs Steel door (security-minded families)**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Solid wood: Warm, prestigious, unique grain, excellent insulation | －  Solid wood: Requires refinishing every 5–8 years, can warp, not fire-rated standard |
| ＋  Steel: Significantly stronger against forced entry, fire-rated, no warping | －  Steel: Can feel industrial if finish is poor, heavier, dents if impacted hard |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For traditional and contemporary Indian homes: engineered wood door with teak veneer is the sweet spot — looks like solid wood, performs better in humidity, costs less. For urban security-conscious families: steel door with good quality laminate or wood finish panel. With a good finish panel it looks identical to solid wood. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q77 | Do you want false ceilings? If yes, in which rooms? | V2 | MULTI | interior.false_ceiling_rooms[] | DESIGN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Design-forward and practical — false ceilings are one of the most impactful interior elements.<br>False ceilings — a suspended ceiling below the structural slab. They allow concealed lighting, hide AC ducts and electrical conduit, and transform the feel of a room. They add cost and reduce effective ceiling height by 200–400mm. Would you like false ceilings? In which rooms? Most families choose: living room + master bedroom. Some add kitchen. Rarely all rooms. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| False ceilings — a suspended ceiling below the structural slab. They allow concealed lighting, hide AC ducts and electrical conduit, and transform the feel of a room. They add cost and reduce effective ceiling height by 200–400mm. Would you like false ceilings? In which rooms? Most families choose: living room + master bedroom. Some add kitchen. Rarely all rooms. | फॉल्स सीलिंग: कॉन्सीलड लाइटिंग, AC डक्ट छुपाना, कमरा बदल देती है। किन कमरों में? | False ceiling — living / master / all / none? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Living + master bedroom | Cove lighting in living, feature ceiling in master. AC register integration. | interior.false_ceiling_rooms=['living','master_bedroom'] | Track C: gypsum false ceiling. Downlight positions. AC register. Track D: AC duct runs in void. | Living Rs. 15,000–35,000. Master Rs. 12,000–25,000. |
| All rooms | Consistent ceiling treatment throughout. Very polished look. | interior.false_ceiling_rooms=['all'] | Track C: false ceiling all rooms. Uniform downlight grid. | Rs. 8,000–18,000 per room. 3BHK total: Rs. 60,000–1,50,000+. |
| None | Surface or hanging pendant lighting. Full ceiling height maintained. | interior.false_ceiling_rooms=[] | Track C: surface mount or pendant lighting. Full height maintained. | Zero false ceiling cost. |
| Living room only | Most impactful single space. Feature ceiling with cove lighting. | interior.false_ceiling_rooms=['living'] | Track C: feature ceiling in living room only. Rest direct-mount. | Rs. 15,000–35,000. Best value for maximum impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants false ceiling with only 10ft height | '10ft minus 300mm false ceiling = 9ft finished height. Still comfortable — almost all Indian homes with false ceilings are at 9ft finished height. Your living room will feel great.' | 10ft – 300mm = 9ft finished. Still perfectly comfortable. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**False ceiling vs No false ceiling**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  False ceiling: Conceals AC ducts, enables cove/recessed lighting, transforms feel of room, modern aesthetic | －  False ceiling: Reduces effective height 200–400mm, adds cost Rs. 8,000–18,000/room, dust in coves if not sealed |
| ＋  No false ceiling: Lower cost, preserves full ceiling height, simpler, easier to access wiring later | －  No false ceiling: Surface-run conduits and AC pipes, lighting options more limited |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Living room false ceiling is the single best value interior investment. Rs. 15,000–35,000 transforms the room character with cove lighting and concealed AC. Add master bedroom if budget allows. For the rest — good surface-mount fixture selection gives a perfectly good result at much lower cost. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q78 | Do you prefer warm colours (creams, beiges, terracotta) or cool colours (whites, greys, blues) for the interior? | V2 | MCQ | interior.colour_temperature_preference | SENSORY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Visual and evocative — colour preference is deeply personal. Help the user visualise.<br>Interior colour palette — warm or cool? Warm tones: Creams, off-whites, beige, terracotta, warm grey. The home feels cosy and connected to nature. Cool tones: Bright white, light grey, blue-grey, sage green. The home feels clean, modern, and crisp. Or a combination — warm in bedrooms, cool in living areas? Your answer shapes the entire palette from wall paint to tile grout to cabinet colour. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Interior colour palette — warm or cool? Warm tones: Creams, off-whites, beige, terracotta, warm grey. The home feels cosy and connected to nature. Cool tones: Bright white, light grey, blue-grey, sage green. The home feels clean, modern, and crisp. Or a combination — warm in bedrooms, cool in living areas? Your answer shapes the entire palette from wall paint to tile grout to cabinet colour. | रंग — गर्म या ठंडे? गर्म: क्रीम, बेज, टेराकोटा। ठंडे: ब्राइट वाइट, लाइट ग्रे। | Warm (cream/beige/terracotta) or cool (white/grey/blue) palette? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Warm tones | AI builds palette around warm off-whites, earthy beiges, natural stone tones. Works particularly well with Ahmedabad's golden morning/evening light. | interior.colour_temperature_preference=warm | Track C: warm LRV palette. Base warm white/cream. Accent terracotta, warm brown, or sage. | No cost impact. |
| Cool tones | AI designs around cool whites, light greys, feature in dusty blue or sage green. | interior.colour_temperature_preference=cool | Track C: cool LRV palette. Base pure white or light grey. Accents in muted blue-grey, sage, charcoal. | No cost impact. |
| Combination | Warm in bedrooms (comforting for sleep), cool in living areas (fresh and social). | interior.colour_temperature_preference=mixed | Track C: room-specific palette designed to transition naturally. | No cost impact. |
| AI suggestion based on style | Based on style archetype from Q47, AI selects the appropriate palette temperature. | interior.colour_temperature_preference=ai_recommended | AI selects based on style archetype. | No cost impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says white walls with colourful accents | 'White base with colour accents — a classic. I will design a neutral white or near-white base throughout, with one feature wall or accent element per key room in a colour you love. Which accent colour speaks to you — terracotta? Navy? Sage green? Deep charcoal?' | White base + colour accents is one of the most popular and successful interior approaches. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>In Ahmedabad's natural light (golden, warm, abundant), warm tones tend to look more beautiful in reality. Cool whites can look slightly blue or clinical under intense daylight. A warm off-white (LRV 80–85, slightly yellow-beige undertone) instead of pure white (LRV 93) gives brightness without clinical coldness. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q79 | What finish do you prefer for kitchen cabinet doors? | V2 | MCQ | rooms.kitchen.cabinet_finish | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Design-specific and practical — kitchen cabinets are a major cost item.<br>Kitchen cabinet door finish — a significant cost driver. Laminate: Most common. Clean, durable, huge colour choice. Rs. 600–1,200/sqft installed. Acrylic high-gloss: Mirror-like. Stunning when new, shows every fingerprint. Rs. 900–1,800/sqft. PU (polyurethane) painted: Very high-end, smooth finish, custom colour. Rs. 1,200–2,500/sqft. Wood veneer: Real wood surface on engineered core. Warm and premium. Rs. 1,000–2,500/sqft. Matte finish laminate or acrylic: Trendy, fingerprint-free. Rs. 700–1,500/sqft. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Kitchen cabinet door finish — a significant cost driver. Laminate: Most common. Clean, durable, huge colour choice. Rs. 600–1,200/sqft installed. Acrylic high-gloss: Mirror-like. Stunning when new, shows every fingerprint. Rs. 900–1,800/sqft. PU (polyurethane) painted: Very high-end, smooth finish, custom colour. Rs. 1,200–2,500/sqft. Wood veneer: Real wood surface on engineered core. Warm and premium. Rs. 1,000–2,500/sqft. Matte finish laminate or acrylic: Trendy, fingerprint-free. Rs. 700–1,500/sqft. | किचन कैबिनेट: लैमिनेट: Rs. 600–1,200/sqft। एक्रेलिक: Rs. 900–1,800/sqft। पीयू: Rs. 1,200–2,500/sqft। वुड वेनियर: Rs. 1,000–2,500/sqft। | Kitchen cabinet finish — laminate / acrylic / PU / veneer / matte? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Laminate | Modern HPL laminate looks great, resists scratches and heat, hundreds of colour options. Best value kitchen finish. | rooms.kitchen.cabinet_finish=laminate | Track C: HPL laminate. Colour. Edge banding. Soft-close hinges. | Rs. 600–1,200/sqft installed. |
| Acrylic high-gloss | AI flags: stunning but shows every fingerprint and water mark in a busy Indian kitchen. Asks if low-maintenance or high-gloss is priority. | rooms.kitchen.cabinet_finish=acrylic_gloss | Track C: acrylic panel. Maintenance advisory. Microfibre cloth recommendation. | Rs. 900–1,800/sqft. |
| PU painted | The highest quality factory finish. Custom colour, silky smooth, very durable. What high-end kitchens look like. | rooms.kitchen.cabinet_finish=pu_painted | Track C: PU painted. Colour RAL/NCS code. Hardware. | Rs. 1,200–2,500/sqft. Genuinely luxurious result. |
| Wood veneer | Real wood surface bonded to engineered core. Look of solid wood with better stability. | rooms.kitchen.cabinet_finish=wood_veneer | Track C: veneer. Species (teak, walnut, white oak). Grain direction. Satin lacquer coat. | Rs. 1,000–2,500/sqft depending on species. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants two-tone kitchen | 'Two-tone — upper in one finish, lower in another. Very popular now. Typically light matte upper (minimises visual weight), wood veneer or contrasting colour lower. Want me to note this as the design direction?' | Two-tone kitchens are on-trend and work beautifully. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Laminate vs PU painted**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Laminate: Lower cost, huge colour choice, resistant to chips, easy to replace individual doors | －  Laminate: Edge banding can peel over time, not as smooth as PU |
| ＋  PU painted: Premium look and feel, custom colour matching, silky surface, very durable | －  PU: Higher cost (2–4× laminate), very difficult to touch up if chipped, long lead time |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For most Indian households: laminate is the right choice. Modern HPL in matte or subtle texture looks excellent and handles an Indian kitchen well. Only upgrade to PU if kitchen aesthetic is a genuine priority and budget allows. Acrylic gloss looks beautiful in showrooms but is the highest maintenance choice for Indian cooking. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q80 | Are there any materials your family is allergic to or wants to specifically avoid? | V2 | FREE | interior.material_exclusions[] | CARING |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Health-conscious and caring — a safety question. Be attentive and thorough.<br>Important health question — any materials someone in the family is allergic to, or you specifically want to avoid? Common examples: VOC sensitivity: Low-VOC paints and adhesives are important for some families. Formaldehyde: Present in some laminates and MDF boards. Latex: Rare but relevant for some rubber-based flooring or adhesives. Strong chemical smells: Some people sensitive to new material off-gassing. Anything specific I should exclude? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Important health question — any materials someone in the family is allergic to, or you specifically want to avoid? Common examples: VOC sensitivity: Low-VOC paints and adhesives are important for some families. Formaldehyde: Present in some laminates and MDF boards. Latex: Rare but relevant for some rubber-based flooring or adhesives. Strong chemical smells: Some people sensitive to new material off-gassing. Anything specific I should exclude? | स्वास्थ्य — कोई एलर्जी? VOC संवेदनशीलता, फॉर्मेल्डिहाइड, लेटेक्स? कुछ भी जो बाहर रखना हो? | Material allergies or exclusions — VOC / formaldehyde / latex? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| VOC sensitivity / asthma | AI specifies low-VOC or zero-VOC paints, water-based adhesives, E0/E1 formaldehyde-rated boards throughout. | interior.material_exclusions=['high_voc'] | Track C: low-VOC paint spec. Water-based adhesive. E1 MDF boards. All specs flagged for contractor. | Low-VOC materials: 10–20% premium. Well worth it for health. |
| Formaldehyde concern | AI specifies E0 (formaldehyde-free) or E1 boards and laminates throughout. | interior.material_exclusions=['formaldehyde'] | Track C: E0/E1 board specification for all joinery. | E0 boards: 15–25% premium. Important for families with young children or respiratory concerns. |
| No specific exclusions | Standard material specifications applied. | interior.material_exclusions=none | Standard specs. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User mentions family member with asthma | 'Beyond low-VOC materials: smooth easy-to-clean flooring (no carpet), mechanical ventilation in all rooms, avoiding heavy fabric curtains that trap dust. Want me to note all of these as design priorities?' | Asthma triggers in homes are well-documented. Multiple interventions help. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If anyone in the family has respiratory sensitivity, asthma, or VOC sensitivity — always specify low-VOC materials. Cost premium is modest (10–20%) and health benefit during and after construction is significant. New construction off-gassing is a real and documented issue. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q81 | Do you want eco-friendly or sustainable materials in your home? | V2 | MCQ | preferences.sustainability_level | FORWARD |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Forward-thinking and respectful — sustainability is a genuine value for many families.<br>Sustainability — how much of a priority in your material choices? Not a priority: Standard materials — best value, most widely available. Some consideration: Where eco alternatives are similar in cost and quality, prefer them (fly ash bricks, low-VOC paint, certified timber). Full sustainability focus: AAC blocks, recycled content tiles, FSC-certified timber, rainwater harvesting, solar-ready design. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Sustainability — how much of a priority in your material choices? Not a priority: Standard materials — best value, most widely available. Some consideration: Where eco alternatives are similar in cost and quality, prefer them (fly ash bricks, low-VOC paint, certified timber). Full sustainability focus: AAC blocks, recycled content tiles, FSC-certified timber, rainwater harvesting, solar-ready design. | सस्टेनेबिलिटी: कोई नहीं: मानक सामग्री। कुछ: जहाँ इको विकल्प उपलब्ध। पूर्ण: AAC, रिसाइकल्ड, FSC। | Sustainability — none / some / full focus? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Not a priority | Standard materials. Red brick, standard cement, standard timber. | preferences.sustainability_level=none | Standard material specifications. | Lowest material cost. |
| Some consideration | Fly ash bricks default, low-VOC paint standard, certified wood sources preferred. No cost premium in most cases. | preferences.sustainability_level=moderate | Track C: eco-preference filter. Fly ash brick default. Low-VOC paint standard. | Minimal to no cost premium. Fly ash bricks may be same price or cheaper. |
| Full sustainability focus | AAC blocks, recycled content flooring, FSC timber, RWH, solar provision, embodied carbon consideration. | preferences.sustainability_level=full | Track C: AAC block spec. Recycled tiles. FSC timber. Solar and RWH flagged. | Full sustainability adds Rs. 50,000–1,50,000 to project. AAC blocks 5–10% premium over red brick. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks what AAC blocks are | 'AAC (Autoclaved Aerated Concrete) — lightweight block made from fly ash (industrial waste), cement, and air. 30% lighter than red brick (reduces structural steel needed), better thermal insulation (cooler rooms in Ahmedabad heat), faster to lay, made from recycled waste. Most new construction in Gujarat is now moving to AAC.' | AAC blocks widely used but not universally known by name. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**AAC blocks vs Red brick**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  AAC: 30% lighter (less structural steel), better thermal insulation, faster construction, made from waste (sustainable) | －  AAC: Slightly more expensive per unit (saves on structure due to lower weight), needs skilled mason |
| ＋  Red brick: Traditional, widely understood by local contractors, good thermal mass | －  Red brick: Higher weight increases structural steel needed, more clay quarrying impact, slower to lay |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Specify fly ash bricks or AAC blocks as the default masonry — even if sustainability is not a stated priority. They are technically superior to red brick (lighter = less structural steel = lower cost) and in many Gujarat markets now the same price or cheaper. Low-VOC paint is also a zero-cost upgrade worth specifying as standard for all families. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 27: ArchAI_QB_BlockG_Q82-93.docx -->

# ArchAI_QB_BlockG_Q82-93.docx

**ArchAI — V1/V2 Question Bank**
**Block G — Services & Technology  |  Questions 82–93**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block covers all building services — electrical, plumbing, HVAC, security, and smart systems. 12 questions. These answers feed directly into Track D (MEP) drawings.<br>WHY THESE QUESTIONS MATTER:<br>Services are the invisible infrastructure of your home. Getting MEP right during design costs almost nothing. Fixing it after construction costs a fortune. Every provision planned now (AC conduits, EV point, CCTV conduit) is 5–20× cheaper than retrofitting.<br>WHAT WE WILL COVER:<br>•  Q82 — How many ACs and in which rooms?<br>•  Q83 — Central or individual water heaters?<br>•  Q84 — Rainwater harvesting?<br>•  Q85 — CCTV cameras?<br>•  Q86 — Video door phone?<br>•  Q87 — Solar panel provision?<br>•  Q88 — EV charging point?<br>•  Q89 — Home automation / smart home level?<br>•  Q90 — Generator or inverter backup?<br>•  Q91 — Water source — municipal / borewell / both?<br>•  Q92 — Water storage tank capacity?<br>•  Q93 — Fire detection system?<br>⏱  Estimated time: 6–10 minutes  \|  MEP fields are EDITABLE but become harder to change once Track D drawings are generated.<br>If unsure about any of these, just say so. I will apply practical defaults and flag what you should confirm before construction starts. |
| --- |




| Q82 | How many air conditioners are you planning, and in which rooms? | V2 | MULTI | mep.ac_rooms[] | CRITICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and forward-thinking — AC is essential in Ahmedabad. Plan conduits now, not later.<br>AC planning — one of the most important MEP questions for Ahmedabad. Every AC needs: a 16A dedicated circuit, a copper pipe sleeve, and a condensate drain. All of these must go in before plastering — Rs. 600–800 per AC point now vs Rs. 3,500–5,000 to cut and patch walls after. Which rooms do you plan to have AC in? Even if not buying now — pre-lay the conduit. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| AC planning — one of the most important MEP questions for Ahmedabad. Every AC needs: a 16A dedicated circuit, a copper pipe sleeve, and a condensate drain. All of these must go in before plastering — Rs. 600–800 per AC point now vs Rs. 3,500–5,000 to cut and patch walls after. Which rooms do you plan to have AC in? Even if not buying now — pre-lay the conduit. | AC — अहमदाबाद के लिए सबसे ज़रूरी MEP सवाल। हर AC: 16A सर्किट, कॉपर स्लीव, ड्रेन। प्लास्टर से पहले: Rs. 600–800/AC। बाद में: Rs. 3,500–5,000। किन कमरों में? | AC rooms — pre-lay conduit now. Which rooms? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| All bedrooms | AI pre-lays AC conduit in every bedroom. Outdoor unit positions noted on elevation. | mep.ac_rooms=['all_bedrooms'] | Track D: 16A circuit per bedroom. Copper pipe sleeve. Outdoor unit position. Condensate drain. | Rs. 600–800 per AC point (conduit + sleeve only). AC unit purchased later. |
| All bedrooms + living room | Most complete comfort setup. Living room AC near-essential for Ahmedabad evenings. | mep.ac_rooms=['all_bedrooms','living'] | Track D: additional circuit for living room. Outdoor unit position. | Rs. 600–800 per additional point. |
| Master bedroom only (budget-conscious) | AI still pre-lays conduit in all other bedrooms for future. Extra cost per room: Rs. 600–800. | mep.ac_rooms=['master_bedroom'], mep.ac_conduit_all_bedrooms=true | Track D: active circuit in master. Conduit sleeve in all other bedrooms. | Rs. 600–800 per additional bedroom conduit. |
| No AC planned | AI strongly recommends pre-laying conduit in at least master bedroom and living room. Rs. 600–800 per point, 5–8× more after plastering. | mep.ac_rooms=[], mep.ac_conduit_provision=recommended | ADV_ELEC_001 raised. User must explicitly decline. | Rs. 600–800 per point for conduit only. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks split vs cassette vs ducted AC | 'For standard Indian home: split wall units are most practical — simple, efficient, widely serviced. Cassette units (ceiling-mounted) need a false ceiling. Ducted AC is premium, needs false ceiling throughout, and costs significantly more. Split units in each room is right for most homes.' | AC type is a Track D input. Most families choose split units. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Pre-lay AC conduit in every room where AC is conceivable — even if not buying for years. Rs. 600–800 per room during construction vs Rs. 3,500–5,000 after plastering. Single highest-ROI MEP decision in the project. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q83 | Do you want a centralised water heating system or individual geysers in each bathroom? | V2 | MCQ | mep.water_heating_type | EDUCATIONAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and informative — most users default to individual geysers without knowing the centralised option.<br>Water heating — two approaches: Individual geyser per bathroom: Standard. Each bathroom has its own 15A electric geyser. Simple, independent. Centralised solar water heater + electric backup: Solar panel on roof heats water for the whole home. High upfront cost, very low running cost. Ahmedabad has 300+ sunny days — excellent payback. Which appeals to you? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Water heating — two approaches: Individual geyser per bathroom: Standard. Each bathroom has its own 15A electric geyser. Simple, independent. Centralised solar water heater + electric backup: Solar panel on roof heats water for the whole home. High upfront cost, very low running cost. Ahmedabad has 300+ sunny days — excellent payback. Which appeals to you? | पानी गर्म करना: व्यक्तिगत गीज़र: हर बाथरूम। सरल। केंद्रीय सोलर: छत पर पैनल। कम रनिंग कॉस्ट। | Water heating — individual geyser / central solar / both? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Individual electric geyser | AI specs 15A dedicated circuit and geyser point per bathroom. Position at 1.8m from floor. | mep.water_heating_type=individual_electric | Track D MEP_EL: 15A geyser circuit per bathroom. MEP_WS: hot water outlet. | Rs. 3,000–6,000 per bathroom point only. 3 bathrooms: Rs. 9,000–18,000. |
| Centralised solar water heater | Solar covers 70–80% of hot water needs. Electric backup handles rest. Payback 2–3 years at Ahmedabad electricity rates. | mep.water_heating_type=solar_central | Track D MEP_WS: hot water riser from roof. South-facing panel. Insulated pipe. MEP_EL: backup element. | System: Rs. 25,000–60,000. Payback 2–3 years. |
| Both — solar main with individual backup | Best redundancy. Solar for daily use, individual backup in each bathroom for cloudy periods. | mep.water_heating_type=solar_with_backup | Track D: solar riser + individual geyser circuit per bathroom. | Slightly higher overall cost but maximum reliability. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks how many litres for solar | 'For 4 people: 200-litre solar water heater is standard. For 5–6 people: 300 litres. In Ahmedabad, a 200L system generates hot water for morning rush and stays hot into evening with good insulation.' | Solar capacity: 50L per person is the standard rule of thumb. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Individual electric geysers vs Centralised solar**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Individual: Lower upfront, independent per bathroom, simple installation | －  Individual: Higher electricity bill (hot water is 15–20% of electricity use) |
| ＋  Solar: 70–80% free hot water, eco-friendly, pays back in 2–3 years, no maintenance | －  Solar: Higher upfront (Rs. 25,000–60,000), needs south-facing roof, no hot water in extended cloudy periods without backup |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>In Ahmedabad — always install a solar water heater. With 300+ sunny days the payback is fast (2–3 years). Add electric backup for cloudy periods. Saving over 10 years: Rs. 80,000–1,50,000 vs all-electric. Best MEP investment in the project. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q84 | Do you want a rainwater harvesting system? (Mandatory for plots over 200 sqm in Gujarat) | V2 | YES/NO | mep.has_rwh | LEGAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Informational and urgent — RWH may be legally mandatory. Be clear.<br>Rainwater harvesting — do you want one, and do you know it may be legally required? In Gujarat, GWSSB rules make RWH mandatory for plots over 200 sqm. Your plot is [X] sqm — [below/above] the threshold. Even if not mandatory, RWH is practical in Ahmedabad — recharges borewell, reduces municipal dependency, costs Rs. 15,000–25,000 for a basic system. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Rainwater harvesting — do you want one, and do you know it may be legally required? In Gujarat, GWSSB rules make RWH mandatory for plots over 200 sqm. Your plot is [X] sqm — [below/above] the threshold. Even if not mandatory, RWH is practical in Ahmedabad — recharges borewell, reduces municipal dependency, costs Rs. 15,000–25,000 for a basic system. | RWH — Gujarat में 200 sqm से बड़े प्लॉट पर अनिवार्य। आपका प्लॉट [X sqm]। | RWH — mandatory if plot >200 sqm in Gujarat. Want one? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — install RWH | Roof collection, first-flush diverter, filter, recharge pit or storage tank. Sized for roof area. | mep.has_rwh=true | Track D MEP_RWH: roof drainage, diverter, filter, recharge pit. Municipal approval RWH certificate. | Basic system: Rs. 15,000–30,000. |
| No — but plot >200 sqm | AI flags legal requirement. GWSSB rule mandatory. Occupancy certificate at risk. | mep.has_rwh=false, mep.rwh_legal_advisory=true | ADV_LEGAL_001 raised as HIGH priority. Cannot skip without occupancy certificate risk. | Non-compliance: occupancy certificate withheld. Cost Rs. 15,000–30,000 insignificant vs approval delay. |
| No — plot under 200 sqm | Not legally mandatory. Optional advisory shown. | mep.has_rwh=false | No RWH. Optional investment advisory. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says builder said we don't need it | 'If plot is over 200 sqm in Gujarat, GWSSB rule applies regardless of contractor advice. Risk is at occupancy certificate stage when municipality inspector checks compliance. Verify directly with AUDA/AMC before deciding to skip.' | Builder advice is not municipal authority. Always verify. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If plot >200 sqm — install RWH. Legally required and genuinely useful. Under 200 sqm — consider it anyway if you have a borewell. Rs. 15,000–25,000 is a worthwhile investment in Ahmedabad's water-stressed environment. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q85 | Do you want CCTV cameras? If yes, how many and roughly where? | V2 | MCQ | mep.cctv_count mep.cctv_positions[] | SECURITY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Security-focused and practical — CCTV is now standard in Indian homes.<br>CCTV — do you want a system? Typical independent home coverage: main gate, parking, front entrance, rear or side. Cameras can be added later but conduit must go in before plastering. Pre-laying conduit for 4 cameras: Rs. 2,000–4,000. Adding conduit after plastering: Rs. 8,000–20,000+. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| CCTV — do you want a system? Typical independent home coverage: main gate, parking, front entrance, rear or side. Cameras can be added later but conduit must go in before plastering. Pre-laying conduit for 4 cameras: Rs. 2,000–4,000. Adding conduit after plastering: Rs. 8,000–20,000+. | CCTV — कैमरे? टिपिकल: मेन गेट, पार्किंग, फ्रंट, रियर। कंड्यूट अभी — बाद में महँगा। | CCTV — pre-lay conduit. How many cameras and where? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 4 cameras (gate, parking, entry, rear) | Conduit from each position to DVR room. Power point at each camera. | mep.cctv_count=4, mep.cctv_positions=['gate','parking','front_entry','rear'] | Track D MEP_SEC: conduit routing to DVR room. Power point at each camera. | Conduit pre-lay: Rs. 2,000–5,000. Camera system purchased separately. |
| Full perimeter (6–8 cameras) | 8-position conduit routing to DVR room. All approach angles and entries covered. | mep.cctv_count=8 | Track D: 8-position conduit. DVR room. Cat6 or coax conduit. | Conduit for 8 cameras: Rs. 5,000–10,000. Full system: Rs. 20,000–50,000 later. |
| No CCTV | AI suggests at minimum a gate camera conduit at Rs. 400–600. Single conduit, no wall cutting needed later. | mep.cctv_count=0 | No CCTV provision. Gate camera conduit option mentioned. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks about wireless cameras | 'Wi-Fi cameras do not need video conduit. But they still need a power cable at each position. I would still recommend running a 20mm conduit to each position for the power cable and as future-proof provision if you switch to wired.' | Wireless cameras still need power conduit. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Pre-lay conduit for at least gate and front entry cameras — even with no current CCTV plans. Rs. 800–1,200 in conduit, 80% of deterrence value. Full camera system can be installed any time after occupancy. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q86 | Do you want a video door phone or smart doorbell? | V2 | YES/NO | mep.has_video_door_phone | QUICK |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Quick and practical — useful daily convenience.<br>Video door phone — see who is at your gate before opening. Basic 2-wire video door phone: camera at gate, screen inside (kitchen or master bedroom). Smart doorbell (Ring/CP Plus IP): connects to your phone. Conduit from gate to interior — 15–20 metres typically. Best installed before plastering. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Video door phone — see who is at your gate before opening. Basic 2-wire video door phone: camera at gate, screen inside (kitchen or master bedroom). Smart doorbell (Ring/CP Plus IP): connects to your phone. Conduit from gate to interior — 15–20 metres typically. Best installed before plastering. | वीडियो डोर फोन — गेट पर कैमरा, घर में स्क्रीन। स्मार्ट: फोन से। कंड्यूट प्लास्टर से पहले। | Video door phone — gate camera to indoor screen or phone? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — basic 2-wire | 2-core conduit from gate to indoor unit position. Power point for indoor unit. | mep.has_video_door_phone=true, mep.vdp_type=wired | Track D MEP_SEC: 2-core conduit gate to VDP indoor position. | Conduit: Rs. 400–800. VDP unit: Rs. 3,000–8,000 when purchased. |
| Yes — smart doorbell | Power conduit to gate for doorbell unit. Wi-Fi handles video. | mep.has_video_door_phone=true, mep.vdp_type=smart_wifi | Track D: power conduit to gate. | Power conduit: Rs. 300–600. Smart doorbell: Rs. 3,000–12,000. |
| No | No conduit provision. | mep.has_video_door_phone=false | No provision. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants monitor in kitchen | 'Kitchen monitor — very practical. I will route conduit to kitchen counter area at 1.5m height for comfortable viewing while standing at the counter.' | Kitchen is one of the most-requested VDP monitor positions. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Include video door phone provision — even if not buying unit immediately. Conduit Rs. 400–800 is the only construction-phase component. Buy and install unit after occupancy. One of the most used daily conveniences in an independent home. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q87 | Do you want solar panel provision on the rooftop? | V2 | MCQ | mep.solar_provision | FORWARD |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Forward-thinking and financially practical — solar in Ahmedabad is a no-brainer.<br>Solar panels — Ahmedabad has over 300 sunny days a year. One of the best cities in India for solar. Three options: Conduit only (Rs. 400): Empty 25mm conduit from rooftop to meter room. Zero cost now, optionality forever. Structural provision: Confirm roof slab handles panel weight (~15 kg/sqm). Usually within standard slab capacity. Full system now: 3–5 kW, Rs. 1,80,000–3,00,000. Payback 5–7 years. Free electricity for 20+ years after. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Solar panels — Ahmedabad has over 300 sunny days a year. One of the best cities in India for solar. Three options: Conduit only (Rs. 400): Empty 25mm conduit from rooftop to meter room. Zero cost now, optionality forever. Structural provision: Confirm roof slab handles panel weight (~15 kg/sqm). Usually within standard slab capacity. Full system now: 3–5 kW, Rs. 1,80,000–3,00,000. Payback 5–7 years. Free electricity for 20+ years after. | सोलर — अहमदाबाद: 300+ धूप के दिन। सिर्फ कंड्यूट: Rs. 400। स्ट्रक्चरल प्रावधान: छत का बोझ। पूरा सिस्टम: Rs. 1,80,000–3,00,000। | Solar — conduit only Rs.400 / structural provision / full system now? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Conduit only | 25mm empty conduit from rooftop to meter room. Best Rs. 400 investment in the project. | mep.solar_provision=conduit_only | Track D MEP_EL: 25mm conduit roof to meter room. | Rs. 400. Maximum future optionality at near-zero cost. |
| Structural provision + conduit | Roof slab load confirmed for panels. Conduit in place. Install panels whenever ready. | mep.solar_provision=structural_and_conduit | Track D: conduit. Track A: roof slab load note. | Rs. 400–800. Minimal cost, significant future benefit. |
| Full solar system now | Roof layout maximised for south-facing panels. Inverter room. Net metering. Full Track D MEP_EL solar circuit. | mep.solar_provision=full_system | Track D: full solar circuit. Inverter room. Track C: roof panel layout. | Rs. 1,80,000–3,00,000. MNRE subsidy up to Rs. 78,000. |
| Not interested | AI asks if at minimum the Rs. 400 conduit should be run. Preserves optionality at no real cost. | mep.solar_provision=none | No solar provision. Advisory note. | No cost. Future installation requires wall cutting. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks about MNRE subsidy | 'PM Surya Ghar scheme: Rs. 30,000 for 1–2 kW, Rs. 60,000 for 2–3 kW, Rs. 78,000 for 3+ kW. Application is online and straightforward. Makes solar significantly more attractive financially.' | MNRE subsidy makes solar compelling. Always mention it when full system is discussed. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>At minimum — run the Rs. 400 conduit. With 300+ sunny days and electricity at Rs. 5–8/unit, solar makes financial sense for almost every Ahmedabad household. Conduit costs nothing, preserves optionality forever. Full system: take advantage of the government subsidy. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q88 | Do you want an EV charging point in your parking area? | V2 | YES/NO | mep.has_ev_charging | FORWARD |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Forward-thinking and slightly urgent — EV adoption is accelerating fast.<br>EV charging point — electric vehicles are coming faster than most people expect. A 32A dedicated circuit from your DB to the parking area costs Rs. 800 now if the conduit goes in before the parking floor is laid. To add it after the floor and plastering: Rs. 6,000–12,000. Do you want to pre-lay the EV conduit? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| EV charging point — electric vehicles are coming faster than most people expect. A 32A dedicated circuit from your DB to the parking area costs Rs. 800 now if the conduit goes in before the parking floor is laid. To add it after the floor and plastering: Rs. 6,000–12,000. Do you want to pre-lay the EV conduit? | EV चार्जिंग — इलेक्ट्रिक वाहन तेज़ी से आ रहे हैं। अभी 32A कंड्यूट: Rs. 800। बाद में: Rs. 6,000–12,000। | EV charging — Rs.800 now vs Rs.6,000–12,000 later. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes | 32A conduit from DB to parking bay. Earthing provision. Load in DB schedule. | mep.has_ev_charging=true | Track D MEP_EL: 32A conduit from DB to parking. Earthing provision. | Rs. 800 for conduit. Charger unit: Rs. 5,000–30,000 when purchased. |
| No | AI mentions EV two-wheelers also growing fast. Even a 16A point for e-bike worth considering. | mep.has_ev_charging=false | No EV provision. Advisory note. | No cost. Future addition requires floor cutting. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has EV now | 'For a current EV owner: 32A dedicated circuit with ELCB and Type-2 socket. Full 7.4kW home charging speed, charges most EVs overnight from 20% to 100%.' | Current EV owner needs proper 32A Type-2 installation. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Pre-lay the EV conduit — always. Rs. 800 for 10 seconds of thought during construction vs Rs. 6,000–12,000 and significant disruption after move-in. EV adoption in India is accelerating and two-wheeler electrification is already mainstream in Gujarat. Arguably the best Rs. 800 in the entire project. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q89 | Do you want a home automation or smart home system? | V2 | MCQ | mep.smart_home_level | MODERN |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Curious and modern — realistic framing for Indian context.<br>Smart home — how much automation? None: Standard switches. Simple, reliable, universally serviceable. Basic conduits only (Rs. 2,000–5,000): Empty 20mm conduit from each switch box. Zero smart capability now, full optionality later. Standard (Rs. 30,000–80,000): Smart switches, app + voice control, smart fans, AC integration. Full (Rs. 1,00,000–5,00,000+): KNX or Z-Wave backbone, automated curtains, mood scenes, HVAC integration. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Smart home — how much automation? None: Standard switches. Simple, reliable, universally serviceable. Basic conduits only (Rs. 2,000–5,000): Empty 20mm conduit from each switch box. Zero smart capability now, full optionality later. Standard (Rs. 30,000–80,000): Smart switches, app + voice control, smart fans, AC integration. Full (Rs. 1,00,000–5,00,000+): KNX or Z-Wave backbone, automated curtains, mood scenes, HVAC integration. | स्मार्ट होम: कुछ नहीं: साधारण स्विच। बेसिक कंड्यूट: Rs. 2,000–5,000। स्टैंडर्ड: Rs. 30,000–80,000। फुल: Rs. 1,00,000+। | Smart home — none / basic conduit / standard app / full automation? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| None — standard switches | Reliable, simple, any electrician can service. Good choice for simplicity. | mep.smart_home_level=none | Track D: standard modular switches throughout. | Baseline electrical cost. |
| Basic conduit only | Additional 20mm conduit from each switch box. Replace standard switches with smart switches any time, no rewiring. | mep.smart_home_level=basic_conduit | Track D: additional conduit at each switch board. Smart-ready note. | Rs. 2,000–5,000. Near-zero cost for maximum flexibility. |
| Standard smart home | Neutral wire to every switch box (required by most smart switches). Wi-Fi router points in ceiling. | mep.smart_home_level=standard | Track D: neutral wire to every switch box. Wi-Fi ceiling points. Smart switch spec. | Rs. 30,000–80,000. Can be done post-occupancy if conduits are in. |
| Full smart home (KNX) | KNX bus wiring throughout. Actuator positions. Touch panels. Integration for HVAC, security, lighting, curtains. | mep.smart_home_level=full_knx | Track D: KNX bus wiring plan. Actuator positions. Touch panel positions. | Rs. 1,00,000–5,00,000+. Professional integrator required. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants smart home but has budget concerns | 'Start with smart-ready conduits (Rs. 2,000–5,000) and standard switches now. After move-in, replace individual switches with smart switches one room at a time. Each smart switch: Rs. 1,500–4,000. No rewiring needed if neutral wire is in place.' | Phased smart home approach — standard now, upgrade over time. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Standard switches vs Smart home**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Standard: Zero extra cost, any electrician can service, completely reliable | －  Standard: No remote control, no automation |
| ＋  Smart: Control from anywhere, energy monitoring, automation scenes, resale appeal | －  Smart: Wi-Fi and app dependency, systems can become obsolete, specific technicians needed, higher initial cost |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>At minimum: neutral wire to every switch box (Rs. 2,000–5,000 total) and basic conduits. Makes home fully smart-ready without committing to any system. Add smart switches one room at a time after occupancy. Full KNX only worth designing in from day one if you have a clear plan and budget to do it properly. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q90 | Do you want a generator or inverter backup for power outages? | V2 | MCQ | mep.backup_power_type | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and protective — power backup gives peace of mind.<br>Power backup options: Inverter / UPS: Battery-based. Silent, automatic switchover. Works for lights, fans, a few appliances. Rs. 8,000–25,000 unit. Needs battery room. Generator / DG set: Fuel-based. High power output, can run AC. Rs. 40,000–2,00,000+. Needs acoustic enclosure and fuel space. None: Fine for urban Ahmedabad where outages are typically brief. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Power backup options: Inverter / UPS: Battery-based. Silent, automatic switchover. Works for lights, fans, a few appliances. Rs. 8,000–25,000 unit. Needs battery room. Generator / DG set: Fuel-based. High power output, can run AC. Rs. 40,000–2,00,000+. Needs acoustic enclosure and fuel space. None: Fine for urban Ahmedabad where outages are typically brief. | पावर बैकअप: इनवर्टर: बैटरी, चुप, ऑटो। Rs. 8,000–25,000। जनरेटर: ईंधन, ज़्यादा पावर। Rs. 40,000–2,00,000+। कुछ नहीं: शहरी अहमदाबाद के लिए ठीक। | Power backup — inverter / generator / none? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Inverter / UPS | Battery room near DB. Changeover arrangement in DB. Backed circuits on separate sub-circuit (lights, fans, key sockets). | mep.backup_power_type=inverter | Track D MEP_EL: inverter changeover in DB. Battery room. Ventilation for battery room. | DB changeover: Rs. 2,000–4,000. Battery room shell: Rs. 5,000–10,000. Inverter unit separate. |
| Generator / DG set | Generator room in site plan. AMF panel in DB. Exhaust venting. Fuel tank space. Load capacity calculation. | mep.backup_power_type=generator | Track D: AMF panel. Generator room in site plan. Exhaust. Fuel tank space. | Generator room: Rs. 20,000–50,000. DG set: Rs. 40,000–2,00,000+. |
| None | Standard DB. No changeover panel. No battery room. | mep.backup_power_type=none | Standard DB design. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has medical equipment at home | 'Medical equipment (CPAP, oxygen concentrator, dialysis) — inverter backup with at least 4–6 hours battery capacity for that circuit is essential. I will design a dedicated medical sub-circuit with priority backup.' | Medical equipment needs priority backup with dedicated circuit. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Inverter vs Generator**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Inverter: Silent, automatic, low maintenance, no fuel, works for essential loads | －  Inverter: Cannot run heavy loads (AC), battery replacement every 4–6 years |
| ＋  Generator: High power (can run AC), longer duration, no battery replacement cycle | －  Generator: Noise, fuel cost, maintenance, fumes, acoustic enclosure needed |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For most Ahmedabad homes: inverter backup is sufficient. Outages are typically short (1–4 hours in urban areas) and inverter handles lights, fans, refrigerator, and device charging comfortably. Generator only worth considering if you run a home business requiring sustained AC power or your area has extended outages. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q91 | What is your water source — municipal supply, borewell, or both? | V2 | MCQ | mep.water_source | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and infrastructure-focused — water source determines the entire MEP_WS design.<br>Water source: Municipal supply only: Standard pipe connection. Reliable in most Ahmedabad areas. Depends on supply timing and pressure. Borewell only: Ground water. Independent but quality needs testing. Both — municipal main + borewell backup: Most resilient. Very common in Ahmedabad where municipal supply may be 2–4 hours/day in some areas. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Water source: Municipal supply only: Standard pipe connection. Reliable in most Ahmedabad areas. Depends on supply timing and pressure. Borewell only: Ground water. Independent but quality needs testing. Both — municipal main + borewell backup: Most resilient. Very common in Ahmedabad where municipal supply may be 2–4 hours/day in some areas. | पानी का स्रोत: म्युनिसिपल: पाइप कनेक्शन। बोरवेल: भूजल। दोनों: सबसे अच्छा। | Water source — municipal / borewell / both? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Municipal only | Standard OHT system. Municipal fills OHT during supply hours, gravity feeds home. | mep.water_source=municipal | Track D MEP_WS: municipal connection, OHT, gravity distribution. | Standard plumbing cost. |
| Borewell only | Submersible pump fills OHT. Pump room provision. TDS and bacterial test strongly recommended. | mep.water_source=borewell | Track D MEP_WS: borewell pump, rising main, OHT. Pump room. Electrical point. | Borewell pump system: Rs. 8,000–20,000. TDS test: Rs. 500. |
| Both — municipal + borewell | Dual-inlet OHT. Municipal float valve. Borewell pump with separate float valve. No cross-connection. | mep.water_source=both | Track D: dual inlet OHT. Two independent fill systems. | Rs. 5,000–12,000 extra over single source. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks about water purification | 'For drinking water: even with municipal supply, a point-of-use RO+UV purifier under the kitchen sink is recommended for Ahmedabad. I will include a dedicated drinking water tap in the kitchen spec and a drain point for RO waste water.' | Drinking water purification is separate from bulk water supply design. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>If borewell is available — always go dual source. Municipal supply in many Ahmedabad localities is 2–4 hours/day. Borewell backup ensures continuous supply regardless of municipal timing. Extra plumbing cost (Rs. 5,000–12,000) is minimal compared to daily convenience. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q92 | How much water storage capacity do you need — tank size in litres? | V2 | NUM | mep.water_tank_capacity_litres | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and calculating — most users undersize their tanks. Guide them.<br>Water tank sizing — most families undersize this and run dry at worst times. IS 1172 recommendation: 135 litres per person per day for domestic use. For your family of [N] people: [N × 135] litres minimum for one day's storage. For Ahmedabad where supply can be irregular: 2-day storage recommended — [N × 270] litres. A 1,000L Sintex tank weighs ~1,000 kg when full. Your roof slab handles this (already in design load). How much storage do you want? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Water tank sizing — most families undersize this and run dry at worst times. IS 1172 recommendation: 135 litres per person per day for domestic use. For your family of [N] people: [N × 135] litres minimum for one day's storage. For Ahmedabad where supply can be irregular: 2-day storage recommended — [N × 270] litres. A 1,000L Sintex tank weighs ~1,000 kg when full. Your roof slab handles this (already in design load). How much storage do you want? | पानी टंकी: IS 1172: 135 लीटर/व्यक्ति/दिन। [N] लोगों के लिए: [N×135] लीटर न्यूनतम। अहमदाबाद के लिए 2 दिन: [N×270] लीटर। | Water tank — N×135L minimum, N×270L for 2-day storage in Ahmedabad. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Standard 1-day storage | For [N]-person family: [N×135]L. Nearest standard size: 500L/1000L/1500L. | mep.water_tank_capacity_litres=N*135 | Track A: roof slab load. Track D MEP_WS: OHT size, feed pipe, overflow drain. | Tank cost: Rs. 3,000–8,000. |
| 2-day storage (recommended) | For [N]-person family: [N×270]L. Much better for Ahmedabad's irregular supply. | mep.water_tank_capacity_litres=N*270 | Track A: roof slab load for larger tank. May need two tanks. | Larger tank: Rs. 5,000–12,000. Very worth the peace of mind. |
| Dual tanks (potable + non-potable) | One for drinking/cooking, one for flush/garden/washing. Dual distribution from separate tanks. | mep.water_tank_capacity_litres=total, mep.has_dual_tank_system=true | Track D: dual OHT system. Separate pipe circuits. Colour-coded pipes. | Two tanks slightly higher cost but much more hygienic. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks rooftop vs underground tank | 'Rooftop OHT: gravity distribution, no pump needed for daily use. Simple and reliable. Underground sump: needs pressure pump, more practical for large storage (2,000L+) without excessive roof load. Many homes use both — underground for large storage, small rooftop OHT for gravity distribution.' | Rooftop vs underground is a valid design question. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always design for 2-day storage in Ahmedabad. Municipal supply is reliable most of the time — but not always. A Rs. 3,000–5,000 larger tank is the cheapest insurance against being without water. Never undersize water storage. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q93 | Do you want a fire detection system — smoke detectors, heat detectors, fire extinguisher at key points? | V2 | MCQ | mep.fire_safety_level | SAFETY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Safety-first and calm — important but not alarming.<br>Fire safety: Minimum (strongly recommended): Smoke detector in every bedroom and kitchen. Battery-operated, no wiring. Rs. 500–1,500 per unit. Standard home: Smoke detectors + one fire extinguisher near kitchen. Rs. 3,000–8,000 total. Enhanced: Hard-wired smoke and heat detectors, extinguishers at key points, fire escape plan. Commercial / multi-floor: IS 2189 fire alarm panel — required for commercial spaces. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Fire safety: Minimum (strongly recommended): Smoke detector in every bedroom and kitchen. Battery-operated, no wiring. Rs. 500–1,500 per unit. Standard home: Smoke detectors + one fire extinguisher near kitchen. Rs. 3,000–8,000 total. Enhanced: Hard-wired smoke and heat detectors, extinguishers at key points, fire escape plan. Commercial / multi-floor: IS 2189 fire alarm panel — required for commercial spaces. | अग्नि सुरक्षा: न्यूनतम: स्मोक डिटेक्टर। Rs. 500–1,500/यूनिट। स्टैंडर्ड: + अग्निशामक। Rs. 3,000–8,000। एडवांस्ड: हार्ड-वायर्ड। | Fire safety — smoke detectors / extinguisher / hard-wired / IS 2189? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Minimum — smoke detectors | Battery-operated units. No wiring. Can be installed after occupancy. | mep.fire_safety_level=minimum | Track D MEP_FIRE: smoke detector position notes per bedroom and kitchen. | Rs. 500–1,500/unit. 3BHK: 4 units = Rs. 2,000–6,000. Best safety per rupee. |
| Standard — detectors + kitchen extinguisher | Smoke detectors all bedrooms + 1kg ABC extinguisher near kitchen. Bracket position in kitchen elevation. | mep.fire_safety_level=standard | Track D: detector positions. Kitchen extinguisher bracket. Type and capacity. | Rs. 3,000–8,000 complete standard package. |
| Enhanced — hard-wired system | Conduit from each detector to central fire alarm panel. Continuous monitoring. | mep.fire_safety_level=enhanced | Track D: hard-wired detection plan. Panel location. Zone mapping. | Rs. 20,000–60,000 depending on zone count. |
| No fire safety provisions | AI notes that battery smoke detectors cost Rs. 500–1,500 each, need no wiring, and have saved lives. Asks one final time. | mep.fire_safety_level=none | No provision. Advisory shown. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks where to place extinguisher | 'Kitchen is most important — cooking is primary cause of residential fires. Mount near the kitchen EXIT (not inside — so you can reach it if kitchen is on fire). A second unit near the electrical DB is also sensible.' | Extinguisher placement: kitchen exit, not inside kitchen. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Install at minimum: battery-operated smoke detector in every bedroom and kitchen. Rs. 2,000–6,000 total. No wiring needed. Can be installed after move-in. Has saved lives. No scenario where this investment is not worth making. Beyond this, a kitchen fire extinguisher is the second most important addition. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 28: ArchAI_QB_BlockH_Q94-99.docx -->

# ArchAI_QB_BlockH_Q94-99.docx

**ArchAI — V1/V2 Question Bank**
**Block H — Security & Privacy  |  Questions 94–99**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block covers the security, privacy, and boundary design of your home. 6 questions. Feeds into the site plan, exterior elevation, and Track D MEP Security drawings.<br>WHY THESE QUESTIONS MATTER:<br>Security design is most effective when planned from the start. The compound wall height, gate type, CCTV positions, and privacy screening all interact with each other and the plot layout. Designing them together gives a coherent, effective result.<br>WHAT WE WILL COVER:<br>•  Q94 — Overall security level preference<br>•  Q95 — Compound wall — height and finish?<br>•  Q96 — Gate type — electric or manual? Sliding or swing?<br>•  Q97 — Privacy screening on specific windows?<br>•  Q98 — Want home visible or screened from the road?<br>•  Q99 — Safe room or concealed storage?<br>⏱  Estimated time: 4–6 minutes  \|  Security fields are EDITABLE — but compound wall and gate design feed into the site plan which is a LOCKED document.<br>Your security design is private — it will not appear in any shared output. Only your project records contain this information. |
| --- |




| Q94 | How important is security to you — basic locks, good security grills and locks, or a full CCTV and alarm system? | V2 | MCQ | preferences.security_level | CALM |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Calm and matter-of-fact — security is personal. No judgment on any level.<br>Security level — this sets the tone for all security questions that follow. Basic: Good quality locks, secure windows, solid compound wall. No electronics. Standard: Above plus CCTV at entry points and video door phone. High: Above plus alarm system, motion sensors, full perimeter CCTV, reinforced main door. What level feels right for your neighbourhood and peace of mind? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Security level — this sets the tone for all security questions that follow. Basic: Good quality locks, secure windows, solid compound wall. No electronics. Standard: Above plus CCTV at entry points and video door phone. High: Above plus alarm system, motion sensors, full perimeter CCTV, reinforced main door. What level feels right for your neighbourhood and peace of mind? | सुरक्षा स्तर: बेसिक: अच्छे ताले, मज़बूत कम्पाउंड। स्टैंडर्ड: + CCTV और वीडियो डोर फोन। हाई: + अलार्म, मोशन सेंसर, पूरा परिमाप। | Security level — basic / standard / high? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Basic — good locks and compound wall | High-quality door locks (3 or 5-lever), secure window latches, solid compound wall. No electronics. | preferences.security_level=basic | Track D MEP_SEC: basic lock specification only. | Good locks: Rs. 2,000–8,000 premium over basic locks. |
| Standard — CCTV at entries + VDP | CCTV coverage at main entry points. Video door phone provision. | preferences.security_level=standard | Track D MEP_SEC: CCTV conduit for 4 entry points. VDP conduit. | CCTV provision: Rs. 2,000–5,000. VDP provision: Rs. 400–800. |
| High — full perimeter security | Full perimeter CCTV, motion-activated lighting, alarm provision, reinforced main door, security intercom. | preferences.security_level=high | Track D MEP_SEC: full perimeter CCTV. Motion sensor positions. Alarm panel provision. | Full security provision: Rs. 8,000–20,000. Systems installed post-occupancy. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User is in a gated community | 'In a gated community, the community-level security handles most external needs. For your individual home, basic or standard is usually sufficient — internal locks, window security, and perhaps a video door phone at your own gate.' | Gated community security supplements but does not replace home-level security. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Standard security is right for most urban Ahmedabad homes. Good locks, 4-point CCTV coverage, video door phone covers 95% of residential security needs at very low cost when planned from the start. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q95 | Do you want a compound wall? What height and finish? | V2 | MCQ | exterior.compound_wall_type | REGULATORY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical with regulatory note — compound wall height is bylaw-restricted.<br>Compound wall — your boundary and first line of security. Height note: In Gujarat, front compound wall typically limited to 1.5m without special permission. Side and rear walls can go up to 2.1–2.4m. Finish options: Plastered and painted (most common), stone cladding (premium), pre-cast wall (fast, modular), exposed brick (rustic). |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Compound wall — your boundary and first line of security. Height note: In Gujarat, front compound wall typically limited to 1.5m without special permission. Side and rear walls can go up to 2.1–2.4m. Finish options: Plastered and painted (most common), stone cladding (premium), pre-cast wall (fast, modular), exposed brick (rustic). | कम्पाउंड वॉल: ऊँचाई: सामने 1.5m, साइड/रियर 2.1–2.4m। फिनिश: प्लास्टर+पेंट, पत्थर, प्री-कास्ट। | Compound wall — height (front 1.5m, side/rear 2.1m bylaws) and finish? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Standard with plaster and paint | 1.5m front, 2.1m sides and rear, plastered and painted to match home exterior. | exterior.compound_wall_type=standard_plastered | Site plan: compound wall line and heights. Track C: colour to match home exterior. | Rs. 350–500/running metre. |
| Higher rear/side wall for privacy | 2.4m where bylaws allow. Good privacy from neighbours and rear. Bylaw check flagged. | exterior.compound_wall_type=high_rear_side | Site plan: higher rear/side walls noted. Bylaw check in advisory. | Rs. 450–650/running metre. |
| Premium stone or brick cladding | Stone base with plaster above, or full stone cladding. Great first impression. | exterior.compound_wall_type=premium_stone | Track C: stone cladding spec. Matches home exterior treatment. | Rs. 600–1,200/running metre. |
| No compound wall — open boundary | Common in some gated communities where internal roads and landscaping define boundaries. | exterior.compound_wall_type=none | Site plan: plot boundary marked, no wall. | No wall cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants 3m high wall | '3m high wall requires special municipality permission in most Gujarat jurisdictions. I will flag this as a bylaw check item. In some areas permitted, in others requires specific application. Proceed with design subject to bylaw confirmation?' | Height above 2.1m typically requires special permission. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Standard compound wall (1.5m front, 2.1m side and rear) with clean plastered finish matching the home exterior is right for most homes. Only upgrade to premium stone if the home's exterior treatment is also premium — otherwise the compound wall looks more impressive than the home itself. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q96 | Do you want an electric gate or manual gate — sliding or swing type? | V2 | MCQ | exterior.gate_type | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and decisive — gate type has structural driveway implications.<br>Main gate type: Manual swing gate: Two panels swing inward. Classic, reliable, no motor. Needs 1.2m+ swing clearance per panel. Manual sliding gate: Slides along compound wall. No swing space — good for narrow plots. Electric sliding gate: Motor-operated. Remote or access-card control. Best for frequent vehicle entry. Electric swing gate: Motor on each panel. Elegant, less common. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Main gate type: Manual swing gate: Two panels swing inward. Classic, reliable, no motor. Needs 1.2m+ swing clearance per panel. Manual sliding gate: Slides along compound wall. No swing space — good for narrow plots. Electric sliding gate: Motor-operated. Remote or access-card control. Best for frequent vehicle entry. Electric swing gate: Motor on each panel. Elegant, less common. | मुख्य गेट: मैनुअल स्विंग: दो पैनल, क्लासिक। मैनुअल स्लाइडिंग: संकरे प्लॉट के लिए। इलेक्ट्रिक स्लाइडिंग: रिमोट। इलेक्ट्रिक स्विंग: एलीगेंट। | Gate — manual swing / manual sliding / electric sliding / electric swing? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Manual swing gate | Gate opening, swing clearance (1.2–1.5m per panel) noted in site plan. Gate post foundation. | exterior.gate_type=manual_swing | Site plan: gate opening, swing clearance. No power point needed. | Gate fabrication: Rs. 8,000–25,000 MS. Rs. 20,000–60,000 for premium designs. |
| Manual sliding gate | Track, slide clearance, post in site plan. Enough wall length for gate to slide fully open. | exterior.gate_type=manual_sliding | Site plan: gate track, slide clearance, post. | Rs. 12,000–35,000. |
| Electric sliding gate | Gate track, motor housing, controller. Power conduit to gate motor. VDP integration if planned. | exterior.gate_type=electric_sliding | Site plan: track, motor housing, controller. Track D: power conduit to gate. | Gate + motor + controller: Rs. 30,000–80,000. Power conduit during construction: Rs. 600–1,200. |
| Electric swing gate | Swing clearance. Motor position on each gate post. Power conduit. | exterior.gate_type=electric_swing | Site plan: swing clearance. Motor position on posts. Power conduit. | Gate + 2 motors + controller: Rs. 40,000–1,00,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| Corner plot with two entry points | 'Corner plot — typically one main vehicle entrance and one pedestrian entry. Main vehicle entry gets the gate type you chose; simpler pedestrian gate on secondary entry. Which corner is the main vehicle access?' | Corner plots benefit from separate vehicle and pedestrian entries. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Manual gate vs Electric sliding gate**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Manual: Lower cost, zero maintenance, works in power cut, very reliable | －  Manual: Must exit car to open, not access-controlled |
| ＋  Electric sliding: Never get out of car in rain, access control, can be integrated with CCTV | －  Electric sliding: Motor can fail, requires power, regular lubrication, higher cost |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>For a family with one or more cars exiting daily: electric sliding gate is a quality-of-life upgrade that justifies its cost. On a rainy monsoon morning, never having to get out of the car is a genuine daily comfort. On budget: start with manual sliding (no swing clearance needed) and add a motor later — the track infrastructure is the same. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q97 | Do you want privacy glass or screening on any specific windows — facing the road, near neighbours? | V2 | FREE | interior.privacy_glass_notes | SENSITIVE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Sensitive and practical — privacy is personal. Ask specifically.<br>Privacy glass or screening — specific windows where you want privacy without sacrificing light? Typical scenarios: Road-facing bathroom (frosted glass standard), bedroom near neighbouring building, bathroom visible from neighbour's terrace. Frosted glass: Privacy but allows light. Obscure glass: Various patterns — bubbled, reeded, patterned. High sill: Window sill at 1.5m+ — allows light, prevents sightlines. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Privacy glass or screening — specific windows where you want privacy without sacrificing light? Typical scenarios: Road-facing bathroom (frosted glass standard), bedroom near neighbouring building, bathroom visible from neighbour's terrace. Frosted glass: Privacy but allows light. Obscure glass: Various patterns — bubbled, reeded, patterned. High sill: Window sill at 1.5m+ — allows light, prevents sightlines. | प्राइवेसी ग्लास: रोड की तरफ बाथरूम: फ्रॉस्टेड ग्लास ज़रूरी। पड़ोसी के पास: हाई सिल या ऑब्स्क्यूर। | Privacy glass — road-facing bathroom / neighbour bedroom — frosted / high sill? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Road-facing bathroom windows | Frosted glass mandatory on all road-facing bathroom windows. Opaque laminated or frosted glass. | interior.privacy_glass_notes='frosted_bathroom' | Track C: frosted glass spec for all road-facing bathroom windows. | Same cost as clear glass or marginal premium. |
| Bedroom near neighbour's building | Two options: frosted glass (private but fixed), or high sill at 1.5m (light in, sightlines blocked). User chooses. | interior.privacy_glass_notes='high_sill_bedroom' | Track C: high sill noted for affected bedroom windows. Sill height 1.5m from floor. | High sill: no extra cost. Frosted glass: same cost as standard. |
| No privacy concerns | Standard clear glass throughout except standard frosted for bathrooms. | interior.privacy_glass_notes='standard' | Standard glass. Frosted only in bathrooms. | Standard cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants privacy throughout | 'Heavily screened home — I will design window placement and landscaping to minimise visibility from outside: windows high on road-facing wall, screening trees in front setback, frosted or high-sill windows on all road-facing sides. Proceed with this as a design priority?' | High privacy preference affects window placement strategy. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>At minimum — always frosted glass on any bathroom window facing outward. Safety and dignity, not just preference. Beyond bathrooms: high window sills are the most elegant privacy solution — light from above, no sightlines from outside. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q98 | Do you want your home visible from the road, or would you prefer it screened or set back? | V2 | MCQ | exterior.visibility_preference | LIFESTYLE |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Lifestyle and aesthetic — relationship between home and street.<br>Relationship with the street: Visible and open: Low compound wall or open railing. Home facade visible, welcoming approach. Moderately screened: Standard wall height, some trees or shrubs in front setback. Highly private: High compound wall, mature trees or bamboo screening, gate set back, home not visible from road. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Relationship with the street: Visible and open: Low compound wall or open railing. Home facade visible, welcoming approach. Moderately screened: Standard wall height, some trees or shrubs in front setback. Highly private: High compound wall, mature trees or bamboo screening, gate set back, home not visible from road. | सड़क से दृश्यता: दिखने वाला: कम दीवार, खुला। मध्यम: मानक दीवार, कुछ पेड़। बेहद निजी: ऊँची दीवार, घनी हरियाली। | Visibility — open welcome / moderate / highly private? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Visible and welcoming | Low front boundary (decorative railing or low wall). Open setback. Decorative gate. Facade visible from road. | exterior.visibility_preference=open | Site plan: low front compound. Open setback. Facade visible. | Low railing or decorative compound: Rs. 300–600/m. |
| Moderately screened | 1.5m front compound wall with planted setback using fast-growing screening shrubs. | exterior.visibility_preference=moderate | Site plan: standard 1.5m wall. Planting in setback. | Standard compound wall. Planting Rs. 5,000–20,000. |
| Highly private | Full-height front wall (maximum permitted), gate set back, screening trees or bamboo. | exterior.visibility_preference=private | Site plan: maximum compound height. Screening tree positions. Gate offset for privacy at entry. | Higher wall. Screening plants Rs. 10,000–40,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants private but has narrow setback | 'Narrow setback (under 2m): bamboo (Bambusa multiplex) is most effective for narrow setbacks in Ahmedabad — grows quickly, dense, handles heat well. I will note this in the landscape section of the site plan.' | Bamboo best narrow-setback screening plant in Gujarat. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Visible/open vs Highly private exterior**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Open: More welcoming, passive surveillance, better natural light in front rooms, less expensive | －  Open: Less privacy, road noise in front outdoor areas |
| ＋  Private: Personal security, no uninvited visibility, creates sense of retreat | －  Private: Can feel fortress-like, reduces front room natural light, harder to sell (buyers can't see home from outside) |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Moderate screening (standard 1.5m wall + a few screening shrubs) is the balanced choice for most homes. Fully open is better for corner plots in safe areas. Highly private screening is worth it if privacy is a strong personal priority — but ensure front rooms still get adequate light even with screening. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q99 | Do you want a safe room, a vault room, or any concealed storage for valuables? | V2 | YES/NO | interior.has_safe_room | DISCREET |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Discreet and matter-of-fact — safe rooms are legitimate. Handle with discretion.<br>Safe room or concealed storage — some families want a dedicated, low-profile space for valuables. Options: Concealed door room: A room that looks like a wall or bookshelf from outside. Vault room: Reinforced floor for a heavy safe. Hidden cabinet: Behind a panel. Note: This information stays only in your private project file — it does not appear in approval drawings. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Safe room or concealed storage — some families want a dedicated, low-profile space for valuables. Options: Concealed door room: A room that looks like a wall or bookshelf from outside. Vault room: Reinforced floor for a heavy safe. Hidden cabinet: Behind a panel. Note: This information stays only in your private project file — it does not appear in approval drawings. | सेफ रूम — छिपा हुआ स्टोरेज? छिपा दरवाज़ा: दीवार या बुकशेल्फ जैसा। वॉल्ट: भारी तिजोरी के लिए मज़बूत फर्श। यह जानकारी सिर्फ आपके प्राइवेट प्रोजेक्ट फाइल में। | Safe room / concealed door / vault floor / hidden cabinet? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — concealed door room | Designed as door that looks like wall panel or bookshelf from outside. Structural door frame and wall thickness designed for it from start. | interior.has_safe_room=true, interior.safe_room_type=concealed_door | Track C: concealed door design. Not shown in approval drawings. | Concealed door hardware: Rs. 15,000–40,000. Room construction standard. |
| Yes — reinforced floor for heavy safe | Floor slab thickened or reinforced in 1×1m zone to handle concentrated load (100–300 kg typical domestic safe). | interior.has_safe_room=true, interior.safe_room_type=vault_floor | Track A: localised floor reinforcement. Not in approval drawings — internal structural note only. | Rs. 8,000–20,000 depending on weight capacity. |
| No — not needed | No special provision. | interior.has_safe_room=false | No provision. | No cost. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User asks about location | 'Concealed door works best on an internal wall — not external where additional thickness is visible from outside. Good positions: master bedroom closet wall, study room rear wall, storeroom. Which room were you thinking?' | Internal wall preferred for concealed door rooms. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>If you have significant valuables at home and want a dedicated secure space — design it in from the start. A concealed door requires the wall frame to be designed structurally — cannot be easily retrofitted. If you simply need a heavy safe — just reinforce the floor under it. Both options are low-cost and require very little space. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


---

<!-- FILE 29: ArchAI_QB_BlockI_Q100-107.docx -->

# ArchAI_QB_BlockI_Q100-107.docx

**ArchAI — V1/V2 Question Bank**
**Block I — Conditional Questions  |  Questions 100–107**
*6-Layer Format: Tone · EN/HI/GU · If-Then + Cost · Follow-ups · Pros/Cons · AI Recommendation*


| WHAT WE ARE DISCUSSING IN THIS SESSION<br>This block contains 8 questions asked only when a specific earlier answer triggers them. Not every user will see all of these — they appear only when relevant to the specific project.<br>WHY THESE QUESTIONS MATTER:<br>Conditional questions handle edge cases and special requirements flagged by earlier answers. They ensure ArchAI captures the full picture for projects with elderly family members, hobby spaces, basement parking, lift provisions, and other specific requirements that need dedicated design attention.<br>WHAT WE WILL COVER:<br>•  Q100 — (Triggered by elderly=yes) Ground floor bedroom for elderly family member?<br>•  Q101 — (Triggered by hobby=home theatre) How serious is the AV setup?<br>•  Q102 — (Triggered by hobby=gym) Heavy free weights or light cardio equipment?<br>•  Q103 — (Triggered by solar=yes) Conduit only or full system now?<br>•  Q104 — (Triggered by floors>=3) Lift shaft provision?<br>•  Q105 — (Triggered by parking=basement) What is the basement used for?<br>•  Q106 — (Triggered by flood_risk=yes) How high should the plinth be raised?<br>•  Q107 — (Triggered by party_wall=yes) Is there a written party wall agreement?<br>⏱  Estimated time: 2–8 minutes depending on how many are triggered \| These appear automatically — you do not need to ask for them.<br>If a conditional question appears that does not apply, just say 'skip' and I will move on. |
| --- |




| Q100 | You mentioned elderly family members — do you want a bedroom specifically for them on the ground floor? | COND | YES/NO | rooms.ground_floor_bedroom_required | CARING |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Caring and specific — triggered by Q6. Show connection to earlier answer.<br>Earlier you mentioned elderly family members at home. Do you want a bedroom on the ground floor specifically for them — so they do not need to use stairs for their daily routine? This is one of the most impactful design decisions for a family with elderly members and costs nothing extra — it is purely a room placement decision. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Earlier you mentioned elderly family members at home. Do you want a bedroom on the ground floor specifically for them — so they do not need to use stairs for their daily routine? This is one of the most impactful design decisions for a family with elderly members and costs nothing extra — it is purely a room placement decision. | बुज़ुर्ग परिवार के सदस्य — ग्राउंड फ्लोर पर बेडरूम? सीढ़ियों से बचने के लिए। कोई अतिरिक्त लागत नहीं — सिर्फ प्लेसमेंट। | Elderly family — ground floor bedroom to avoid daily stairs? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — ground floor bedroom for elderly | One bedroom allocated to GF. Grab bar provision in adjacent bathroom. 900mm door width minimum. No raised threshold. | rooms.ground_floor_bedroom_required=true | Layout algorithm: one bedroom on GF. 900mm doors. Grab bar points. No raised thresholds. | No extra cost — placement decision only. Grab bars: Rs. 2,000–5,000 each. |
| No — they manage stairs well | Standard layout. No GF bedroom constraint. Note kept for future reference. | rooms.ground_floor_bedroom_required=false | Standard layout. | No impact. |
| Maybe — design flexibility for future | GF study or utility designed with bedroom-conversion potential. 900mm door, adequate window, nearby bathroom. | rooms.ground_floor_bedroom_future=true | Track A: GF room with bedroom-conversion potential. | No cost. Just a design layout consideration. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says elderly member has knee problem specifically | 'Knee problems — stairs are the daily challenge. GF bedroom means no climbing stairs for bedroom and bathroom routine. I will also design the bathroom with grab bar at WC and shower, non-slip floor, and slightly raised toilet seat provision (structural note for WC position).' | Knee problems: toilet height and grab bars are the two most impactful accommodations beyond GF bedroom. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always design a GF bedroom when elderly family members are present — even if they say they are fine with stairs today. Knees and mobility change over time. The cost of this decision is zero — it is purely a room placement choice. The regret of not doing it when it eventually becomes necessary is very real. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q101 | You mentioned a home theatre — how serious is the setup? Casual movie nights or a dedicated cinema room? | COND | MCQ | lifestyle.av_room_spec | ENTHUSIASTIC |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Enthusiastic and specific — triggered by Q52. Match the user's excitement.<br>You mentioned a home theatre or AV room — how serious are we going? Casual movie room: Large TV wall, comfortable seating, good blackout. No special acoustics. Dedicated home theatre: Projector on ceiling, acoustically treated walls, in-ceiling surround speakers (5.1 or 7.1), full blackout. A proper cinema experience. Audiophile room: Maximum acoustic treatment, professional speaker placement, dedicated electrical circuit. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| You mentioned a home theatre or AV room — how serious are we going? Casual movie room: Large TV wall, comfortable seating, good blackout. No special acoustics. Dedicated home theatre: Projector on ceiling, acoustically treated walls, in-ceiling surround speakers (5.1 or 7.1), full blackout. A proper cinema experience. Audiophile room: Maximum acoustic treatment, professional speaker placement, dedicated electrical circuit. | होम थिएटर — कितना गंभीर? कैजुअल: बड़ा TV, आरामदायक सीटिंग। डेडिकेटेड: प्रोजेक्टर, एकॉस्टिक, सराउंड। ऑडियोफाइल: मैक्सिमम। | Home theatre — casual TV room / dedicated projector room / audiophile? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Casual movie room | Large TV wall, comfortable sectional, blackout provision (heavy drapes or roller blinds), surround speaker bracket positions. No acoustic treatment needed. | lifestyle.av_room_spec=casual | Track C: TV feature wall. Blackout provision. Speaker bracket positions. | Standard room cost. TV wall Rs. 15,000–40,000. Blackout blind Rs. 3,000–8,000. |
| Dedicated home theatre | Designed as a room from start. Dark walls, ceiling projector point, in-ceiling speaker conduit for 5.1/7.1, acoustic panels, full blackout. | lifestyle.av_room_spec=dedicated_theatre | Track C: dark colour scheme. Projector mount point. Acoustic panels. Track D: projector power, screen power, 6 speaker conduits, HDMI conduit from rack to projector. | Room provision: Rs. 30,000–80,000. AV equipment separate. |
| Audiophile room | Professional acoustic principles: room dimensions per Bolt ratio, bass trap corners, diffusion panels, dedicated audio circuit (no shared circuit), professional speaker cable plan. | lifestyle.av_room_spec=audiophile | Track C: full acoustic design. Track D: dedicated 15A audio circuit. Speaker cable conduit. | Room acoustic treatment: Rs. 50,000–2,00,000. Professional acoustic consultant recommended. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants projector but room has windows | 'Projector room with windows needs complete blackout capability. Motorised blackout blinds are most practical — fully retract for normal daylight use, lower to complete darkness for movie mode. I will include motorised blind provision in the window design.' | Projector + natural light = motorised blackout blinds. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If you want a proper home theatre experience — commit to the dedicated room design from the start. Room dimensions, ceiling projector point, conduit runs, and acoustic wall treatment all need to be built in. Infrastructure cost is Rs. 30,000–80,000. Worth every rupee for a genuinely good home cinema. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q102 | You mentioned a home gym — heavy free weights and squat racks, or lighter cardio equipment? | COND | MCQ | lifestyle.gym_equipment_type | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and slightly technical — triggered by Q52. Quick but important structural clarification.<br>Home gym — what equipment? Light cardio: Treadmill, bike, yoga mat. Standard floor loading fine. Mixed: Free weights up to 50kg, machines, cardio. Standard floor handles this comfortably. Heavy free weights: Barbell, squat rack, deadlift platform, heavy dumbbells. This is a structural question — the slab may need attention for concentrated loads. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Home gym — what equipment? Light cardio: Treadmill, bike, yoga mat. Standard floor loading fine. Mixed: Free weights up to 50kg, machines, cardio. Standard floor handles this comfortably. Heavy free weights: Barbell, squat rack, deadlift platform, heavy dumbbells. This is a structural question — the slab may need attention for concentrated loads. | होम जिम: लाइट कार्डियो: ट्रेडमिल। सामान्य। मिश्रित: 50kg तक फ्री वेट्स। सामान्य। हेवी: बारबेल, स्क्वाट रैक। संरचनात्मक! | Home gym — light cardio / mixed / heavy free weights (squat rack)? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Light cardio only | Standard floor slab handles treadmill and bike loads comfortably. Rubber flooring for noise reduction. | lifestyle.gym_equipment_type=cardio | Track C: rubber floor 6–8mm in gym room. Ceiling fan and ventilation priority. | Rubber flooring: Rs. 8,000–20,000. |
| Mixed free weights and machines | Standard residential slab (2 kN/sqm) handles up to 50kg free weights. Rubber flooring protects slab from dropped weights. | lifestyle.gym_equipment_type=mixed | Track C: rubber flooring 8–10mm. Ventilation priority. Track A: standard slab — no special loading note. | Rubber flooring: Rs. 10,000–25,000. |
| Heavy free weights — squat rack, deadlift | Squat rack loaded can exceed 500kg in small footprint. Slab locally thickened to handle concentrated load. Flag for structural attention. | lifestyle.gym_equipment_type=heavy_weights | Track A: structural advisory. Local slab thickening at squat rack position (1m×1m zone). Track C: rubber platform 20mm+ under lifting area. | Local slab thickening: Rs. 15,000–40,000. Rubber platform: Rs. 3,000–8,000. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants gym on upper floor with heavy weights | 'Heavy weights on upper floor — the slab carries load from above. This is possible but needs careful structural attention: beam directly below the squat rack position must be verified for the additional concentrated load. I will flag this for the structural engineer.' | Heavy weights on upper floor require beam capacity check below rack position. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If you plan to use a squat rack or deadlift platform with heavy weights — flag this explicitly to the structural engineer. A standard slab is designed for distributed loads, not the 400–600kg point load of a loaded squat rack. Thickened slab zone (Rs. 15,000–40,000) is cheap insurance against structural cracking over time. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q103 | You said yes to solar — do you want just the conduit now, or the full system installed during construction? | COND | MCQ | mep.solar_design_scope | CLARIFYING |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Decision-clarifying — triggered by Q87. Make the two options very clear.<br>You said you want solar provision — let me clarify the scope: Conduit only (Rs. 400): A 25mm empty conduit from rooftop to meter room. When you are ready for solar, the conduit is already there. Panels installed any time after occupancy. Full system during construction (Rs. 1,80,000–3,00,000): Panels, inverter, wiring all installed during the build. Everything is live when you move in. MNRE subsidy available. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| You said you want solar provision — let me clarify the scope: Conduit only (Rs. 400): A 25mm empty conduit from rooftop to meter room. When you are ready for solar, the conduit is already there. Panels installed any time after occupancy. Full system during construction (Rs. 1,80,000–3,00,000): Panels, inverter, wiring all installed during the build. Everything is live when you move in. MNRE subsidy available. | सोलर — स्पष्ट करें: सिर्फ कंड्यूट: Rs. 400। निर्माण के दौरान पूरा: Rs. 1,80,000–3,00,000। | Solar — conduit only Rs.400 or full system during construction? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Conduit only — install panels later | 25mm conduit from rooftop to meter room. Roof slab design confirms panel weight capacity (standard slab already does). | mep.solar_design_scope=conduit_only | Track D: 25mm conduit roof to meter room. Track A: roof slab load note. | Rs. 400. No further solar cost until panels installed. |
| Full system now | Roof layout maximised for south-facing panels. Inverter room adjacent to DB. All wiring. System live at move-in. Apply for MNRE subsidy. | mep.solar_design_scope=full_system | Track D: full solar circuit. Inverter room. Net metering provision. Track C: roof panel layout. | Rs. 1,80,000–3,00,000. MNRE subsidy Rs. 30,000–78,000 depending on capacity. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants to decide later | 'Please make the conduit decision now. It costs Rs. 400 and takes 20 minutes during construction. Deciding after plastering requires cutting through finished walls. Conduit = maximum flexibility, minimal cost, zero commitment to the full system.' | Even if full system deferred, conduit provision must be done now. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Install the conduit now regardless of full system decision. Rs. 400, done in 20 seconds during construction. The full system can be installed any time after occupancy, in phases, or when financially ready. The conduit is the non-negotiable part — always do it now. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q104 | You are planning G+2 or higher — do you want a lift shaft provision, even if not installing the lift now? | COND | YES/NO | building.has_lift_provision | FORWARD |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Forward-thinking and structural — triggered by floor_count >= 3. Make the cost-benefit clear.<br>You are building G+2 or higher — three or more floors. Do you want a lift shaft built in, even if you will not install the lift now? The shaft is a rectangular void (typically 1.5×1.5m) through every floor slab — it must be built during construction. Lift shaft provision now: Rs. 40,000–60,000. Adding a lift later without provision: Rs. 2,50,000–5,00,000 in structural work alone. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| You are building G+2 or higher — three or more floors. Do you want a lift shaft built in, even if you will not install the lift now? The shaft is a rectangular void (typically 1.5×1.5m) through every floor slab — it must be built during construction. Lift shaft provision now: Rs. 40,000–60,000. Adding a lift later without provision: Rs. 2,50,000–5,00,000 in structural work alone. | G+2 या उससे ऊपर — लिफ्ट शाफ्ट प्रावधान? शाफ्ट हर स्लैब में रिक्त स्थान। अभी: Rs. 40,000–60,000। बाद में: Rs. 2,50,000–5,00,000। | G+2+ — lift shaft now Rs.40-60k vs Rs.2.5-5L structural work later. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — provide lift shaft now | 1.6×1.6m void in every floor slab. Structural beam around void on each floor. Shaft can serve as storage void until lift installed. | building.has_lift_provision=true | Track A: lift shaft opening every slab. Structural beam around void. Shaft dimensions and pit depth. | Rs. 40,000–60,000. Highest-ROI structural investment in the project. |
| No — not planning a lift ever | Standard solid slab on all floors. LOCKED field — slab poured without void. Future lift requires slab cutting. AI asks user to explicitly confirm before proceeding. | building.has_lift_provision=false | Standard slab all floors. | No cost now. Future lift: Rs. 2,50,000–5,00,000+ in structural work alone. |
| Maybe — can we decide in two weeks? | CRITICAL flag raised. Must be confirmed before slab formwork is set. Time-sensitive decision in project advisory. | building.has_lift_provision=pending | Critical advisory: confirm before slab work begins. | Cannot be decided during construction — must be before formwork. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has elderly family members AND G+2 | 'You have elderly family members AND you are building G+2. Lift provision is particularly important in this case — even if elderly person has a GF bedroom now, a lift makes upper floors accessible for visits, medical situations, or if circumstances change. Strongly recommend yes.' | Elderly + multi-floor = lift provision is near-certainty need over 10+ years. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**Lift shaft provision now vs Not providing**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  Provision now: Rs. 40,000–60,000 one-time, preserves optionality forever, no future slab cutting, future lift cost is just the unit and installation | －  Provision now: 1.6×1.6m void on each floor, marginally higher structural cost |
| ＋  No provision: Saves Rs. 40,000–60,000 now | －  No provision: Future lift requires Rs. 2,50,000–5,00,000 in slab cutting and structural work — if even feasible in existing structure |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>If building G+2 or higher and anyone in the family is over 50 — provide the lift shaft. Rs. 40,000–60,000 now vs a structural nightmare later. The void space is useful until the lift is installed (can be used as a storage shaft or sealed safely). One of the highest-ROI structural investments in the project. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q105 | You mentioned basement parking — what else is the basement being used for? | COND | MCQ | building.basement_use | PRACTICAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Practical and scope-defining — triggered by parking type = basement. Confirm full basement scope.<br>You want basement parking — let me understand the full scope. Parking only: Cars and two-wheelers. Ceiling height minimum 2.4m. Parking + storage: Most common combination. Storage zone adjacent to parking. Parking + occupied space (home theatre or gym): Needs higher ceiling (3m+), better ventilation, more careful waterproofing. Parking + any occupied space: Fire safety rules become more stringent. |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| You want basement parking — let me understand the full scope. Parking only: Cars and two-wheelers. Ceiling height minimum 2.4m. Parking + storage: Most common combination. Storage zone adjacent to parking. Parking + occupied space (home theatre or gym): Needs higher ceiling (3m+), better ventilation, more careful waterproofing. Parking + any occupied space: Fire safety rules become more stringent. | बेसमेंट — पूरा उपयोग: सिर्फ पार्किंग: 2.4m। पार्किंग + स्टोरेज: सबसे आम। पार्किंग + थिएटर/जिम: 3m+, बेहतर वेंटिलेशन। | Basement — parking only / parking + storage / parking + occupied space? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Parking only | 2.4m clear height, good lighting, exhaust ventilation for car fumes, floor drain. | building.basement_use=parking_only | Track A: slab at 2.4m clear height. Track D: parking lighting, exhaust fan, floor drain. | Standard basement cost. |
| Parking + storage | Two-zone basement. Storage area with shelving provision. Fire safety note for storage. | building.basement_use=parking_storage | Two-zone layout. Storage zone with shelving. Fire extinguisher in storage area. | Slightly more complex layout. Nominal extra cost. |
| Parking + occupied space | Higher basement ceiling (3m in occupied zone). Mechanical ventilation separates car exhaust from occupied zone. Premium waterproofing mandatory. | building.basement_use=parking_plus_occupied | Higher ceiling in occupied zone. Mechanical ventilation separation. Premium waterproofing. Fire safety: extinguisher and smoke detector mandatory. | Extra: Rs. 80,000–1,50,000 over standard basement (higher ceiling, premium waterproofing, mechanical ventilation). |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User wants generator or fuel storage in basement | 'Generator or fuel storage in basement requires specific fire separation and ventilation per NBC. Generator must be in a fire-rated enclosure with dedicated exhaust to outside. Fuel storage must follow IS 1989. I will flag this as a specialist advisory item.' | Generator + fuel in basement = fire safety compliance mandatory. |


**AI PREFERRED OPTION**

| ◆  ArchAI Suggests (depends on your situation)<br>Design the basement clearly around its intended use from the start. Ceiling height and waterproofing specification are determined by this decision upfront. A parking-only basement with 2.4m is most cost-efficient. Any occupied zone requires 3m+ ceiling and premium waterproofing — design for this from the start or the basement will feel cramped and potentially develop moisture issues. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q106 | You mentioned your plot is in a flood-prone area — how high should we raise the plinth above road level? | COND | MCQ | plot.plinth_height_mm | SAFETY |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Safety-focused and decisive — triggered by flood risk. Help user make a firm decision.<br>Your plot is in or near a flood-prone area — let's decide on the plinth height. The plinth is the raised base of your home above the surrounding ground level. NBC minimum: 450mm above road level. For mild waterlogging: 600mm is usually sufficient. For known flood areas: 750mm–1,000mm. For severely flood-prone or plot below road: 1,000mm–1,200mm. What level of protection do you want? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| Your plot is in or near a flood-prone area — let's decide on the plinth height. The plinth is the raised base of your home above the surrounding ground level. NBC minimum: 450mm above road level. For mild waterlogging: 600mm is usually sufficient. For known flood areas: 750mm–1,000mm. For severely flood-prone or plot below road: 1,000mm–1,200mm. What level of protection do you want? | बाढ़-प्रवण क्षेत्र — प्लिंथ की ऊँचाई: NBC न्यूनतम: 450mm। हल्का जलभराव: 600mm। ज्ञात बाढ़: 750mm–1,000mm। गंभीर: 1,000mm–1,200mm। | Flood area — plinth: 450mm NBC / 600mm mild / 750-1000mm flood prone / 1200mm severe? |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| 600mm — mild waterlogging protection | Plinth at 600mm above road. Site drainage slopes away from structure. Step at entrance: 600mm from road to floor level. | plot.plinth_height_mm=600 | Track A: plinth at 600mm. Site drainage slopes away. Step at entrance. | Extra fill and step: Rs. 8,000–20,000. One step at entrance. |
| 750mm — standard flood-prone protection | Standard for known flood-prone areas in Gujarat. Good protection against typical monsoon flood event. Entrance steps designed with ramp if elderly present. | plot.plinth_height_mm=750 | Track A: plinth at 750mm. Entrance steps (2–3). Ramp if elderly present. Damp proof course at plinth level. | Extra fill: Rs. 15,000–30,000. Steps and ramp design. |
| 1,000mm+ — severe flood protection | Appropriate for severely flood-prone areas or plots below road level. Major entrance ramp or multiple steps. All electrical DB above flood level. | plot.plinth_height_mm=1000 | Track A: plinth at 1,000mm. Major entrance ramp or steps. Vehicle approach ramp. All DB above flood level. Waterproofing below flood level. | Extra fill and ramp: Rs. 40,000–1,00,000+. Essential for severe flood areas. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User has elderly family AND wants high plinth | 'High plinth plus elderly family — a genuine conflict. 750mm plinth means 2–3 steps at entrance. For elderly access, a 1:12 ramp needs 9m run for 750mm rise. On a small plot this may not be feasible. Two options: reduce plinth to 600mm (shorter step), or design compact switchback ramp. Which is more important — maximum flood protection or step-free access?' | High plinth + elderly accessibility is a genuine design conflict that must be resolved explicitly. |


**LAYER 5 — PROS & CONS BREAKDOWN**
**600mm plinth vs 1,000mm plinth in flood-prone area**

| ✓  PROS | ✗  CONS |
| --- | --- |
| ＋  600mm: Lower fill cost, shorter step at entrance, more feasible ramp for elderly | －  600mm: Not adequate for severe monsoon flood — 200–300mm above road may still flood in bad years |
| ＋  1,000mm: Significantly better protection, even in a severe monsoon event | －  1,000mm: Higher fill cost, significant entrance step (needs ramp or multiple steps), vehicle approach needs longer ramp |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>In a known flood-prone area: 750mm is the minimum we recommend — protects against a typical bad monsoon year. If the area has flooded by more than 600mm in living memory: go to 1,000mm. Extra fill cost (Rs. 20,000–50,000) is a fraction of the cost of one flooded GF (Rs. 2–10 lakhs in damage). |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


| Q107 | You mentioned a shared wall with a neighbour — do you have a written party wall agreement? | COND | YES/NO | plot.party_wall_agreement | LEGAL |
| --- | --- | --- | --- | --- | --- |


**LAYER 1 — EMOTIONAL TONE & HOW AI SAYS IT**

| Tone: Legal and careful — triggered by Q27 (party wall). Clear about legal risk without alarming.<br>You mentioned a shared or party wall with your neighbour. Before construction, a party wall agreement — a written understanding between both parties about shared use of the wall — is strongly recommended. Without it: If disputes arise about load, damage, or ownership during construction, there is no documented agreement to refer to. Does a written agreement exist, or has one been discussed with your neighbour? |
| --- |


**LAYER 2 — MULTILINGUAL AI MESSAGE**

| English | Hindi  (हिंदी) | Gujarati  (ગુજરાતી) |
| --- | --- | --- |
| You mentioned a shared or party wall with your neighbour. Before construction, a party wall agreement — a written understanding between both parties about shared use of the wall — is strongly recommended. Without it: If disputes arise about load, damage, or ownership during construction, there is no documented agreement to refer to. Does a written agreement exist, or has one been discussed with your neighbour? | पड़ोसी के साथ साझा दीवार — पार्टी वॉल एग्रीमेंट? निर्माण से पहले लिखित समझौता ज़रूरी। बिना इसके: विवाद का जोखिम। | Party wall — written agreement with neighbour? Strongly recommended before construction. |


**LAYER 3 — IF → THEN  (every answer path, downstream effect, cost impact)**

| If user answers… | AI does next… | UPP stored | Design impact | Cost impact |
| --- | --- | --- | --- | --- |
| Yes — written agreement exists | Excellent. AI confirms it covers: structural load sharing, construction access, maintenance access, and notification procedures. | plot.party_wall_agreement=true | Advisory checked. Construction can proceed. Structural engineer to review agreement for load-sharing provisions. | No extra cost. |
| No agreement — verbal only | AI strongly recommends getting written agreement before construction starts. Simple stamp paper agreement confirming shared wall understanding. Pre-construction advisory raised. | plot.party_wall_agreement=false, party_wall_legal_advisory=true | ADV_LEGAL flagged. Pre-construction advisory: written agreement before starting. Municipality notification may also be required. | Legal cost to draft simple agreement: Rs. 2,000–10,000 (advocate fee). Very cheap protection against expensive disputes. |
| No wall shared — misunderstanding | No party wall situation. Adjacent structure close but walls are separate. Confirm setback in site plan. | plot.party_wall_agreement=not_applicable | Site plan: confirm setback from boundary. No party wall constraint. | No impact. |


**LAYER 4 — FOLLOW-UP QUESTIONS  (when answer is unclear or incomplete)**

| Unclear situation | Follow-up AI asks | Why |
| --- | --- | --- |
| User says neighbour is family so no written agreement needed | 'Family relationships are wonderful — but construction disputes are unfortunately common even in families. A simple written agreement costs Rs. 2,000 and takes one hour. It actually protects the relationship by preventing future misunderstanding about who is responsible for what. Would you like to proceed with the advisory?' | Even family members benefit from written agreements. Protects the relationship. |


**AI PREFERRED OPTION**

| ★  ArchAI Recommends<br>Always get a written party wall agreement before construction if sharing a wall. Does not need to be complex — a notarised letter stating both parties understand the shared arrangement, agree to notify each other of construction work, and agree on maintenance access. Rs. 2,000–10,000 legal cost to avoid a potentially Rs. 2,00,000+ dispute. |
| --- |


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
