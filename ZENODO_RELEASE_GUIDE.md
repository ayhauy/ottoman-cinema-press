# Release & Zenodo Deposit Guide — Ottoman Cinema Press (OCP) v1.0.0

- **Author / Maintainer:** Aynülhayat Uybadın (ORCID: `0000-0001-6564-7241`)
- **GitHub Repository:** https://github.com/ayhauy/ottoman-cinema-press
- **Live Interactive Portal:** https://ayhauy.github.io/ottoman-cinema-press/
- **Zenodo Draft URL:** https://zenodo.org/uploads/25715652
- **Reserved / Primary Archival DOI:** `10.5281/zenodo.25715652` (https://doi.org/10.5281/zenodo.25715652)

> **CRITICAL — Single Canonical DOI (No Duplicate Webhook):** Do **NOT** enable the automatic GitHub–Zenodo webhook for `ayhauy/ottoman-cinema-press`. Publish directly through existing Zenodo draft `25715652` by uploading `ottoman-cinema-press-v1.0.0.zip` and adding the GitHub repository and GitHub Pages portal under **Related Identifiers**.

---

## 1. Ready-to-Copy Zenodo Form Metadata (`https://zenodo.org/uploads/25715652`)

- **Upload File:** `ottoman-cinema-press-v1.0.0.zip` (clean archive; zero institutional PDFs)
- **Resource Type:** `Dataset`
- **Title:**
  ```text
  Ottoman Cinema Press (OCP): A Source-Critical, Multi-Scale Dataset for Early Cinema History in Istanbul (1896–1928)
  ```
- **Creator:** `Uybadın, Aynülhayat` · **Affiliation:** `Sakarya University, Faculty of Communication` · **Email:** `auybadin@sakarya.edu.tr` · **ORCID:** `0000-0001-6564-7241`
- **Version:** `1.0.0`
- **License:** `Creative Commons Attribution 4.0 International (CC BY 4.0)` *(code, portal, and protocol templates under MIT)*
- **Languages:** `English`, `Turkish`, `Ottoman Turkish (1500–1928)`, `French`
- **Keywords:** `Digital Humanities`, `New Cinema History`, `Ottoman Cinema`, `Istanbul`, `Digital Source Criticism`, `Tool Criticism`, `Data Provenance`, `Corpus Criticism`, `HoMER Network Vocabulary`, `Historical Periodicals`, `Multilingual Archives`, `Frictionless Data`, `BnF Gallica`, `Ottoman State Archives`
- **Related Identifiers (Add BOTH):**
  1. **Relation:** `Is supplement to` (`isSupplementTo`) → `https://github.com/ayhauy/ottoman-cinema-press` (`URL`)
  2. **Relation:** `Is supplement to` (`isSupplementTo`) → `https://ayhauy.github.io/ottoman-cinema-press/` (`URL`)

- **Description (Copy/Paste into Zenodo):**

  > **Ottoman Cinema Press (OCP) v1.0** is an open, source-critical, multi-scale Digital Humanities dataset and reusable research workflow documenting early cinema exhibition, spectatorship, periodicals, controlled vocabularies, and archival records in Istanbul and the late Ottoman Empire / early Republic of Turkey (**1896–1928**).
  >
  > Developed in dialogue with international New Cinema History infrastructures (*Cinema Context*, *Cinema Belgica*, and the **HoMER Network Vocabulary**) and grounded in **digital source criticism** (Fickers & Tatarinov, 2022), **digital tool criticism** (Koolen, van Gorp, & van Ossenbruggen, 2019), **corpus criticism** (Bode, 2019, 2020), and **capta / uncertainty documentation** (Drucker, 2011; Gebru et al., 2021), OCP v1.0 integrates **2,415 structured rows** across four evidentiary scales plus open reading and archival discovery protocols:
  >
  > 1. **Micro — Pilot Critical Edition & Source/Tool-Criticism Review (`SH-1-67`):** Coordinate-anchored (`xyxy`) critical edition of *Sinema Haberleri* No. 67 (9 December 1914, private copy `D173`) with 20 text blocks, 11 announced programme items, 4 ticket tariff tiers, **58 OCV-to-HoMER Network Vocabulary alignment candidates** (`Broader` / `Contextual` / `Withdraw` / `Local`), and **15 OCP LLM/OCR extraction review decisions** (`Keep` / `Scope` / `Correct`).
  > 2. **Meso — Ottoman Cinema Periodicals Corpus (1914–1928) & Multi-Venue Programming:** Bibliographic registry of **16** Ottoman/bilingual cinema periodicals (including 3 documented archival gaps such as 7 May 1914 *Türk Sineması / Cinéma-Turc*), standardized **67-issue holdings registry (`OCP_Holdings.csv`)** + **25 cross-issue OCV term links (`OCV_Issue_Links.csv`)**, a SHA-256 verified inventory of 216 local archival files (4 exact duplicates flagged; **zero institutional PDFs redistributed**), **138** venue-day entries from *Sinema Rehberi* (19–25 April 1924, 23 venues, strictly tagged `reported_programme`), and **45 cross-linked Istanbul venues** (`istanbul_venues.geojson`, explicitly tagged `street_approx` / `district_centroid`).
  > 3. **Macro — Tri-Archival Discovery Catalogs (1896–1928):** **552** BnF Gallica Francophone press records (with IIIF links), **90** *La Turquie* (1908–1911) entries (**18** visually verified clippings), and **1,125** Turkish State Archives abstracts (1,089 BOA + 36 BCA spanning Hijri, Rumi, and Gregorian calendars).
  > 4. **Open Protocols, Errata & Collaborative Infrastructure (`skills/`, `agents/`, `errata/`, `CONTRIBUTING.md`):** Reproducible three-layer Ottoman periodical protocols (`V3-S` → `V3-T` → `V1-A` v1.1), Glossary v1.1 with `external_reference` discipline, 9 source-critical distinctions & 20-question inventory tables (`data/protocols/`), Gallica SRU/IIIF and BOA/BCA multi-calendar discovery protocols, an open errata & verification log (*Vizyon Sineması*, `OCP-001`, `OCP-012`, `OCP-013`), and an *"Adopt an Issue / Adopt a Fonds / Adopt a Term"* collaboration framework.
  >
  > Interactive GitHub Pages portal: https://ayhauy.github.io/ottoman-cinema-press/

---

## 2. Publication Sequence (GitHub Public + Pages + Zenodo `25715652`)

1. **Private Vault Preserved:** The original private repository has been renamed to **`ayhauy/ottoman-cinema-press-private`** (keeping `OCP_Private_Source.zip` and `OCP_Sayi_Envanteri.xlsx` permanently private). The clean public repository **`https://github.com/ayhauy/ottoman-cinema-press`** and GitHub Pages portal **`https://ayhauy.github.io/ottoman-cinema-press/`** are live.
2. **Sync Updated Release Files to GitHub:** Upload or push the cleaned release files (`README.md`, `CITATION.cff`, `datapackage.json`, `docs/`, `data/`, `errata/`, `CONTRIBUTING.md`, `LICENSE`, `ZENODO_RELEASE_GUIDE.md`) and remove any deprecated pre-cleanup methodology or CSV filenames from earlier uploads.
3. **Publish Zenodo Draft `25715652`:**
   - Open `https://zenodo.org/uploads/25715652` → upload the rebuilt `ottoman-cinema-press-v1.0.0.zip` → paste metadata above → click **Publish** (`https://doi.org/10.5281/zenodo.25715652` becomes active for citation across all manuscripts).
