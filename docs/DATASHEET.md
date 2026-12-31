# Datasheet for Dataset: Ottoman Cinema Press (OCP) v1.0

Following Gebru et al. (2021), *"Datasheets for Datasets," Communications of the ACM* 64(12): 86–92 (https://doi.org/10.1145/3458723).

- **Dataset Name:** Ottoman Cinema Press (OCP): A Source-Critical, Multi-Scale Dataset for Early Cinema History in Istanbul (1896–1928)
- **Version:** 1.0.0 (29 December 2026)
- **Zenodo DOI:** `10.5281/zenodo.25715652` (https://doi.org/10.5281/zenodo.25715652)
- **Repository:** https://github.com/ayhauy/ottoman-cinema-press
- **Live Portal:** https://ayhauy.github.io/ottoman-cinema-press/
- **License:** CC BY 4.0 (data & documentation); MIT (code & portal)

---

## 1. Motivation

### 1.1 For what purpose was the dataset created?
OCP v1.0 was created to build an open, reusable, and source-critically documented Digital Humanities infrastructure for early cinema history in Istanbul and the late Ottoman Empire / early Republic of Turkey (1896–1928). Existing international New Cinema History databases (e.g., *Cinema Context*, *Cinema Belgica*) primarily model Western European and North American Latin-script sources. Meanwhile, Ottoman and early Republican cinema history has remained fragmented across Arabic-script periodicals, Francophone Levant newspapers, and state archives, with no open, schema-standardized, HoMER-aligned dataset. Grounded in **digital source criticism** (Fickers & Tatarinov, 2022), **digital tool criticism** (Koolen, van Gorp, & van Ossenbruggen, 2019), **corpus criticism** (Bode, 2019, 2020), and **capta / uncertainty documentation** (Drucker, 2011), OCP also documents LLM/OCR extraction errors, lexical misreadings, and vocabulary alignment decisions rather than smoothing them over.

### 1.2 Who created the dataset and on behalf of which entity?
Created and maintained by **Aynülhayat Uybadın** (`ayhauy`, Sakarya University, Faculty of Communication; ORCID: https://orcid.org/0000-0001-6564-7241) as an internationally collaborative Digital Humanities dataset and open protocol commons archived on Zenodo (`10.5281/zenodo.25715652`) and GitHub.

### 1.3 Who funded the creation of the dataset?
Independent scholarly research; no commercial sponsorship.

---

## 2. Composition

### 2.1 What do the instances that comprise the dataset represent?
The dataset spans **2,415 structured rows** across four explicitly separated evidentiary scales:
1. **Micro — Pilot Critical Edition (`data/pilot_edition_sh67/`):** Coordinate-anchored text blocks (`20`), announced programme rows (`11`), ticket tariffs (`4`), selected entities (`16`), lexical contexts (`17`), OCV-to-HoMER vocabulary alignment candidates (`58`), and OCP extraction review decisions (`15`) for *Sinema Haberleri* No. 67 (9 December 1914, private research copy `D173`).
2. **Meso — Periodicals Corpus & Spatial Gazetteer (`data/corpus/`):** Master bibliographic registry of `16` Ottoman/bilingual cinema periodicals (1914–1928), standardized `67`-issue holdings registry (`OCP_Holdings.csv`), `25` cross-issue OCV term links (`OCV_Issue_Links.csv`), SHA-256 verified file inventory of `216` local archival files (`issues.csv`, metadata only), and `45` cross-linked Istanbul screening venues (`istanbul_venues_master.csv` & `istanbul_venues.geojson`).
3. **Meso — Multi-Venue Programme Sample (`data/samples/`):** `138` venue-day reported programme rows transcribed from the 6 surviving Ramadan covers of *Sinema Rehberi* (19–25 April 1924, Millî Kütüphane `1974 SB 284`) across `23` Istanbul venues.
4. **Macro — Cross-Archival Discovery Catalogs (`data/archives/`):** `552` BnF Gallica Francophone press records (with IIIF thumbnail and high-resolution links), `90` *La Turquie* (1908–1911) records (`18` visually verified press clippings + `72` OCR candidate hits), and `1,125` Presidency of the Republic of Turkey State Archives catalog abstracts (`1,089` BOA Ottoman Archives + `36` BCA Republican Archives).

### 2.2 Are there missing data or known archival gaps?
Yes — following principles of **corpus criticism** (Bode, 2019, 2020), OCP documents archival gaps explicitly as first-class records:
- **Missing Periodicals in Local Archive:** `3` historically attested titles (*Türk Sineması / Cinéma-Turc* [7 May 1914], *Sinematograf Ceridesi* [7 May 1914], and *Sinema Mecmuası* [1924]) are included in `periodicals.csv` with `local_availability_status=missing_in_local_collection`.
- **Missing Issue Sequences:** *Sinema Rehberi* (`1974 SB 284`) lacks Issue No. 19 (24 April 1924) between No. 18 and No. 20.
- **Digitization Gaps in Francophone Press:** BnF Gallica's `cb327941766` (*Istanboul*) covers 1934–1964; 1896–1914 *Le Stamboul* coverage in Gallica is sparse, while *La Turquie* (`cb32882325b`) spans 1908–1911.
- **Unresolved Readings:** Damaged or faint Ottoman typography in `SH-1-67` and *Sinema Rehberi* is preserved with `[…]` and `[?]` brackets and explicit `uncertain_reading=true` flags rather than silently guessed.

### 2.3 Does the dataset contain confidential, sensitive, or offensive content?
- **No living individuals' private data (PII):** All primary records date from 1896–1928.
- **Historical Wartime & Nationalist Rhetoric:** Primary sources from WWI and the 1920s contain period polemics, religious-warfare slogans (e.g., *"İslâmiyet düşmanı"*, *"heykel-i mel'ûn"*), and colonial press stereotypes. These are retained verbatim in scholarly transliteration/excerpts solely for historical analysis.

---

## 3. Collection Process

### 3.1 How were the data acquired and verified?
- **Pilot `SH-1-67`:** Two 1435×1900 px scans of *Sinema Haberleri* No. 67 (`D173`) were segmented into 20 `xyxy` blocks, transliterated with diacritics, translated into modern Turkish and English, and reviewed visually against prior LLM extraction outputs (`V1-A`, `V3-T`, `OCP Review 0.7`, and 24 December visual verification notes).
- **Periodicals Inventory (`issues.csv`):** Automated SHA-256 hashing of 216 local research files combined with visual cover inspection of all untitled/ambiguous PDFs (`Untitled.pdf`, `Untitled-2/3/4.pdf`, `6. sayı.pdf`, İBB paired numeric codes, and photographic folders).
- ***Sinema Rehberi* 1924 Sample:** Direct visual reading of all 6 high-resolution front-cover scans (`1974 SB 284` indices 1, 9, 17, 25, 33, 41).
- **Macro Archives:** Systematic SRU/API and browser queries across BnF Gallica (rate-limited, with IIIF visual inspection of key clippings including *Le Stamboul* 12 Dec 1896 and 18 *La Turquie* 1908–1911 clippings) and Turkish State Archives (BOA/BCA) across Hijri (`1313–1347`), Rumi (`1311–1344`), and Gregorian (`1896–1928`) calendars.

### 3.2 What sampling or exclusion biases exist?
- **Survival Bias:** Only a tiny fraction of Ottoman cinema ephemera survived fires, wartime paper shortages, and the 1928 script transition.
- **Geographic Bias:** Heavily concentrated in Istanbul (Beyoğlu/Pera, Şehzadebaşı/Direklerarası, Sirkeci/Bâbıâli, Kadıköy), with provincial Ottoman cinema represented primarily through BOA/BCA abstracts.
- **Archival Visibility Bias:** State archives (BOA/BCA) over-represent regulatory friction (censorship, fire safety, licensing, taxation, police surveillance), whereas periodicals over-represent promotional self-praise and elite Beyoğlu/Şehzadebaşı venues.

---

## 4. Preprocessing, Cleaning & Data Provenance Labeling

- **No silent overwriting:** The original 10 files of `OCP_SH67` are preserved byte-for-byte in `data/pilot_edition_sh67/`; English summaries (`ocv_homer_alignment.csv`, `ocp_extraction_review_en.csv`) are released as additive companion tables.
- **Exact Duplicate Detection:** 4 exact SHA-256 duplicate pairs in the local archive (`Untitled-2.pdf == Untitled-3.pdf` and 3 *Müdhike* WhatsApp JPEGs) are flagged in `exact_duplicate_of` without deleting original files.
- **Source-Critical Claim Tagging:** Every table exposes `claim_type` (e.g., `reported_programme`, `verified_press_clipping`, `ocr_candidate_hit`, `archival_catalog_abstract`) and `review_status` (`pending`, `verified_clipping`, `verified_via_literature`).
- **Spatial Precision Tagging:** `istanbul_venues_master.csv` and `istanbul_venues.geojson` explicitly label every coordinate pair as `street_approx` or `district_centroid`.

---

## 5. Uses

### 5.1 Appropriate Uses
- Comparative New Cinema History research (programming circulation, bilingual trade culture, urban exhibition geography).
- Controlled vocabulary interoperability testing (evaluating HoMER Network concepts against non-Western, Arabic-script historical vocabularies).
- Digital tool criticism and evaluation of LLM/VLM historical OCR and relation-extraction pipelines against documented error cases (`OCP-001`–`OCP-015`).
- Teaching Digital Humanities data modeling, digital source criticism, and Frictionless Data standards.

### 5.2 Uses to Avoid (Data Criticism Warnings)
- **Do NOT treat `programme.csv` or `sinema_rehberi_1924_programmes.csv` as verified box-office attendance or confirmed screening logs.** Management explicitly reserved the right to alter programmes (`SH-1-67`, Block `B07`).
- **Do NOT treat `istanbul_venues.geojson` points as exact cadastral building footprints.**
- **Do NOT aggregate `prior_candidates.csv` as corpus-wide lexical frequency statistics** (explicitly warned in `README.txt`).
- **Do NOT cite `state_archives_boa_bca_1896_1928.csv` abstracts as verified full-document transcriptions** without inspecting the original Ottoman/Republican dossiers.

---

## 6. Distribution & Maintenance

- **Distribution:** Openly published via Zenodo primary archival deposit (`https://doi.org/10.5281/zenodo.25715652`), GitHub (`https://github.com/ayhauy/ottoman-cinema-press`), and the live interactive GitHub Pages portal (`https://ayhauy.github.io/ottoman-cinema-press/`).
- **Institutional Copyright Boundary:** Raw PDFs and archival images from Millî Kütüphane, İBB Atatürk Kitaplığı, and Hakkı Tarık Us Koleksiyonu are strictly excluded (`public_pdf_redistributed=false`; `.gitignore` blocks `*.pdf`).
- **Maintenance & Versioning:** Semantic versioning (`v1.0.0`, `v1.1.0`, …). Planned future releases will promote `review_status: pending` rows to human-expert-verified status, add critical editions for `F57` (*Ferah*), `SY18` (*Sinema Yıldızı*), and `SM1` (*Sinema Mihveri*), and link venue IDs to external authority files (Wikidata / GeoNames / HoMER).
