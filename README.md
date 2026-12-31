# Ottoman Cinema Press (OCP) v1.0

**Ottoman Cinema Press (OCP): A Source-Critical, Multi-Scale Dataset for Early Cinema History in Istanbul (1896–1928)**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25715652.svg)](https://doi.org/10.5281/zenodo.25715652)
[![Version](https://img.shields.io/badge/version-1.0.0-8b2e1f)](https://github.com/ayhauy/ottoman-cinema-press)
[![Data License](https://img.shields.io/badge/data-CC%20BY%204.0-1f4e52)](LICENSE)
[![Code License](https://img.shields.io/badge/code-MIT-1f4e52)](LICENSE)
[![Standard](https://img.shields.io/badge/standard-Frictionless%20Data%20%2B%20HoMER-b5692a)](datapackage.json)
[![Live Portal](https://img.shields.io/badge/Live%20Portal-GitHub%20Pages-2d5a27)](https://ayhauy.github.io/ottoman-cinema-press/)

- **Author / Principal Investigator:** Aynülhayat Uybadın (`ayhauy`, Sakarya University, Faculty of Communication) · ORCID: https://orcid.org/0000-0001-6564-7241
- **Zenodo Archival DOI:** https://doi.org/10.5281/zenodo.25715652 (`10.5281/zenodo.25715652`)
- **Repository:** https://github.com/ayhauy/ottoman-cinema-press
- **Interactive Portal:** https://ayhauy.github.io/ottoman-cinema-press/
- **Collaboration & Contributions:** Open to national and international contributors — see [CONTRIBUTING.md](CONTRIBUTING.md) (*Adopt an Issue / Adopt a Fonds / Adopt a Term*).

---

## Overview

**Ottoman Cinema Press (OCP) v1.0** is an open, multilingual, and **source-critical** Digital Humanities dataset spanning **1896–1928** — from the earliest documented public cinematograph screenings at Istanbul's Salle Sponeck (*Le Stamboul*, 12 December 1896) to the final Ottoman-script cinema magazines published on the eve of the 1928 Turkish Alphabet Reform.

Designed in dialogue with international New Cinema History infrastructures (*Cinema Context*, *Cinema Belgica*, and the **HoMER Network Vocabulary**) and established frameworks of **digital source criticism** (Fickers & Tatarinov, 2022), **digital tool criticism** (Koolen, van Gorp, & van Ossenbruggen, 2019), **corpus criticism** (Bode, 2019, 2020), and **capta / uncertainty modeling** (Drucker, 2011), OCP addresses two structural challenges in non-Latin Digital Film Historiography:

1. **Multi-scale archival fragmentation:** Early Istanbul cinema evidence is distributed across Arabic-script Ottoman cinema periodicals, bilingual Ottoman–French trade magazines, Francophone Levant newspapers (BnF Gallica), and Ottoman/Republican state administrative archives (BOA/BCA) indexed across three calendars (Hijri, Rumi, Gregorian).
2. **Source and tool flattening in automated pipelines:** Automated OCR/HTR and Large Language Model (LLM) extraction routinely blur *advertised programmes* into *verified screenings*, convert *editorial praise* into *measured fact*, prematurely merge ambiguous entities, and misread Arabic-script orthography. OCP embeds explicit **data provenance**, **uncertainty flags**, and **verification records** directly inside the released tables.

---

## Dataset Architecture (2,415 Structured Rows Across 4 Scales)

| Scale / Layer | Files | Rows / Scope | Core Source-Critical Feature |
|---|---|---|---|
| **1. Micro — Pilot Critical Edition (`SH-1-67`)** | `data/pilot_edition_sh67/*` | **20** `xyxy` text blocks, **11** announced programme items, **4** price tiers, **16** entities, **17** contexts, **58** OCV–HoMER alignment candidates, **15** OCP extraction review decisions | Verbatim preservation of *Sinema Haberleri* No. 67 (9 Dec 1914) + documented LLM/OCR error cases (`OCP-001`, `OCP-012`, `OCP-013`) & HoMER vocabulary alignment review (`Broader` / `Contextual` / `Withdraw`). |
| **2. Meso — Ottoman Cinema Periodicals Corpus (1914–1928)** | `data/corpus/periodicals.csv`, `issues.csv`, `OCP_Holdings.csv`, `OCV_Issue_Links.csv` | **16** periodicals (13 local + 3 documented archival gaps), **67** standardized issue IDs (`OCP_Holdings`), **25** cross-issue OCV term links (`SH-1-67`, `F-1-57`, `SY-1-03`, `SM-1-01`), **216** SHA-256 verified files (**4** exact duplicates flagged) | Full bibliographic data provenance, standardized *"Adopt an Issue"* IDs, and call numbers without redistributing institutional PDFs (`public_pdf_redistributed=false`). |
| **3. Meso — Multi-Venue Programme Sample & Spatial Gazetteer** | `data/samples/sinema_rehberi_1924_programmes.csv`, `data/corpus/istanbul_venues_master.csv`, `istanbul_venues.geojson` | **138** venue-day programme rows (19–25 April 1924, 23 venues, 6 issues of *Sinema Rehberi*), **45** cross-linked Istanbul venues | Strict `claim_type=reported_programme`, `actual_screening_verified=false`, and explicit `coord_precision` (`street_approx` / `district_centroid`) to avoid false cartographic precision. |
| **4. Macro — Cross-Archival Discovery Catalogs (1896–1928)** | `data/archives/gallica_francophone_press_1896_1928.csv`, `la_turquie_1908_1911.csv`, `state_archives_boa_bca_1896_1928.csv` | **552** BnF Gallica records (with IIIF URLs), **90** *La Turquie* records (**18** visually verified clippings), **1,125** BOA/BCA state archival abstracts (1,089 BOA + 36 BCA) | Separates visually verified press clippings from OCR candidates and catalog abstracts (`full_document_inspected=false`). |

---

## Core Source-Critical Principles

Every table in OCP v1.0 enforces five explicit principles inherited from the `SH-1-67` pilot edition:

1. **Advertised / Promised ≠ Verified Screening:** *Sinema Haberleri* No. 67 itself prints a management disclaimer (*"Müdîriyet lede'l-îcâb programı kâmilen veya kısmen tebdîl itmek hak ve salâhiyetine mâlikdir"*, Block `B07`). Programme entries in both `SH-1-67` and *Sinema Rehberi* (1924) are coded as `reported_programme` or `promised_screening`, never as confirmed screenings.
2. **Editorial Appraisal ≠ Measured Fact:** Phrases such as *"millî bir temâşâhâne"*, *"bütün sinemalara tefevvuk eyleyen"*, or *"salonu erkenden doluyor"* are categorized as `appraisal` or `competition_rhetoric`, not attendance statistics or market-structure edges.
3. **No Premature Entity Resolution:** Personal initials (`M. Kemâl`), phonetic variants (`Mösyö Mordo` / `Murdo`), and building-vs.-operator distinctions (`Ali Efendi Sineması`) remain unmerged until corroborated by independent authority records.
4. **Transparent Review Status & Uncertainty as Data:** Unverified human-review rows openly carry `review: pending` and `uncertain_reading` markers — following Drucker's (2011) conception of *capta* and uncertainty as primary humanities information.
5. **Dual Criticism Workflow (Vocabulary Alignment + Extraction Review):**
   - **OCV ↔ HoMER Network Vocabulary (`ocv_homer_alignment.csv`):** Tests Ottoman cinema terms against international controlled concepts using explicit decisions (`Broader`, `Contextual`, `Withdraw`, `Local record`, `Local role`, `Proper name`) — e.g., withdrawing `operatör → roles:Projectionist` because in `SH-1-67` *operatör* Ali Fuad Bey is filming (cinematographer), not projecting, and broadening `temâşâhâne` from `venues:Cinema_theatre` to `venues:Venue`.
   - **OCP Extraction Review (`ocp_extraction_review_en.csv` & `prior_review.csv`):** Applies digital tool criticism (Koolen et al., 2019) to 15 LLM-extracted triples with `Keep`, `Correct`, `Scope`, or `Withdraw` decisions — catching concrete misreadings such as `OCP-001` (fabricated "Bahçekapı" location), `OCP-012` (*Budapeşte* misread as "Vodayna"), and `OCP-013` (*şerîki* [partner] misread as *şerîti* [reel], which falsely implied commissioning).

---

## Repository Structure

```text
ottoman-cinema-press/
├── README.md                                  # Project overview (EN + TR summary)
├── CITATION.cff                               # Machine-readable citation metadata (DOI: 10.5281/zenodo.25715652)
├── CONTRIBUTING.md                            # Open collaboration guide (Adopt an Issue / Fonds / Term)
├── LICENSE                                    # CC BY 4.0 (data/docs) + MIT (code/portal/protocols)
├── datapackage.json                           # Frictionless Data descriptor (24 resources)
├── ZENODO_RELEASE_GUIDE.md                    # Zenodo deposit (25715652) & GitHub Pages checklist
├── skills/                                    # V3-S, V3-T, V1-A v1.1 protocols & Glossary v1.1
├── agents/                                    # Reusable BnF Gallica & BOA/BCA discovery protocols
├── errata/                                    # Public errata & verification log (Vizyon Sineması, OCP-001/012/013)
├── data/
│   ├── dataset_summary.json                   # Machine-readable KPI totals
│   ├── pilot_edition_sh67/                    # Verbatim SH-1-67 edition + EN review & alignment tables
│   ├── corpus/                                # periodicals, issues, OCP_Holdings (67), OCV_Issue_Links (25), istanbul_venues*
│   ├── samples/                               # sinema_rehberi_1924_programmes.csv
│   ├── protocols/                             # 9 distinctions, 20 research questions, confidence divergence
│   └── archives/                              # Gallica, La Turquie, BOA/BCA catalogs
├── docs/
│   ├── index.html                             # GitHub Pages interactive portal (EN/TR)
│   ├── pilot_sh67.html                        # Integrated SH-1-67 coordinate reader
│   ├── data/                                  # Synced relative-path mirror for GitHub Pages
│   ├── DATASHEET.md                           # Gebru et al. (2021) Datasheet for Datasets
│   ├── CODEBOOK.md                            # Complete field-level codebook
│   └── METHODOLOGY_SOURCE_CRITICISM.md        # Digital source & tool criticism methodology
└── scripts/
    └── build_ocp_release.py                   # Reproducible build & checksum pipeline
```

---

## Quickstart

- **Explore online (zero installation):** Visit https://ayhauy.github.io/ottoman-cinema-press/
- **Load in Python (`pandas` / `frictionless`):**
  ```python
  import pandas as pd
  venues = pd.read_csv("data/corpus/istanbul_venues_master.csv")
  review = pd.read_csv("data/pilot_edition_sh67/ocp_extraction_review_en.csv")
  sr1924 = pd.read_csv("data/samples/sinema_rehberi_1924_programmes.csv")
  ```
- **Documentation:** Read [Datasheet](docs/DATASHEET.md), [Codebook](docs/CODEBOOK.md), and [Digital Source & Tool Criticism Methodology](docs/METHODOLOGY_SOURCE_CRITICISM.md).

---

## Rights, Ethics & Archival Stewardship

- **No Institutional Raw PDFs Redistributed:** Scans belonging to Millî Kütüphane, İBB Atatürk Kitaplığı, and Hakkı Tarık Us Koleksiyonu are **not** included in this repository. Researchers can locate every source using the institution names, call numbers, and SHA-256 verification digests in `data/corpus/issues.csv`.
- **Pilot Copy `D173` Notice:** *Sinema Haberleri* No. 67 (9 December 1914) is an Ottoman imprint over 110 years old; digital scan `D173` derives from a private research copy and is accompanied by explicit data provenance notes (`pages.csv`, `README.txt`).
- **Historical Language Notice:** Primary-source excerpts from 1914–1928 preserve period wartime, nationalist, and colonial rhetoric (e.g., *"heykel-i mel'ûn"*, *"İslâmiyet düşmanı"*) verbatim solely for historical documentation and philological source criticism.

---

## Türkçe Özet (Turkish Summary)

**Ottoman Cinema Press (OCP) v1.0**, 1896–1928 yılları arasında İstanbul ve geç Osmanlı / erken Cumhuriyet dönemi sinema tarihine yönelik **dijital kaynak eleştirisi ilkeleriyle hazırlanmış çok ölçekli** açık bir Dijital İnsanbilimleri (DH) veri setidir. Proje, dört katmanı tek bir şeffaf veri ekosisteminde birleştirir:

1. **Mikro Pilot Kritik Edisyon (`SH-1-67`):** *Sinema Haberleri* No. 67 (9 Aralık 1914) için `xyxy` koordinatlı 20 metin bloğu, 11 program kalemi, bilet tarifeleri, 58 **OCV ↔ HoMER Vocabulary** terim hizalama adayı ve 15 **OCP** yapay zekâ/OCR araç eleştirisi ve doğrulama kaydı (ör. `OCP-001` Bahçekapı uydurması, `OCP-012` Budapeşte/Vodayna ve `OCP-013` *şerîki*/*şerîti* düzeltmeleri).
2. **Osmanlıca Sinema Süreli Yayınları Külliyatı (1914–1928):** Klasörde eksik olan 7 Mayıs 1914 tarihli *Türk Sineması / Cinéma-Turc* ve *Sinematograf Ceridesi* dâhil 16 süreli yayının tam künyesi ile 216 dosyalık `sha256` doğrulamalı envanteri (kurum kopyası ham PDF'ler **kesinlikle paylaşılmaz**).
3. **Çok Salonlu Program Örneği & Mekân Haritası:** *Sinema Rehberi* (19–25 Nisan 1924, `1974 SB 284`) kapaklarından 23 salon ve 6 sayıya yayılan 138 `reported_programme` kaydı ile 5 farklı arşiv katmanından çapraz bağlı 45 İstanbul sinema mekânı (`istanbul_venues.geojson`).
4. **Makro Arşiv Katalogları:** BnF Gallica Frankofon basın (552 kayıt, IIIF bağlantılı), *La Turquie* 1908–1911 (90 kayıt, 18 görsel doğrulamalı kupür) ve Devlet Arşivleri BOA/BCA (1.125 katalog kaydı).

Tüm veri seti, *"ilan edilen gösterim ≠ fiilî gösterim"*, *"editoryal övgü ≠ ölçülü olgu"*, *"erken varlık birleştirme yapmama"* ve *"açık `review: pending` veri kökeni (provenans) şeffaflığı"* ilkelerine bağlıdır.
