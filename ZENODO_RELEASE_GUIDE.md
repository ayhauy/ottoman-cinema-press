# Release & Zenodo Deposit Guide — Ottoman Cinema Press (OCP) v1.0.0

- **Author / Maintainer:** Aynülhayat Uybadın (`[FILL IN ORCID: 0000-000X-XXXX-XXXX]`)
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
  Ottoman Cinema Press (OCP): A Multi-Scale, Epistemically Audited Resource Dataset and Open Agentic Workflow (1896–1928)
  ```
- **Creator:** `Uybadın, Aynülhayat` · **Affiliation:** `Sakarya University, Faculty of Communication` · **Email:** `auybadin@sakarya.edu.tr` · **ORCID:** `0000-0001-6564-7241`
- **Version:** `1.0.0`
- **License:** `Creative Commons Attribution 4.0 International (CC BY 4.0)` *(code, portal, and protocol templates under MIT)*
- **Languages:** `English`, `Turkish`, `Ottoman Turkish (1500–1928)`, `French`
- **Keywords:** `Digital Humanities`, `New Cinema History`, `Ottoman Cinema`, `Istanbul`, `Epistemic Auditing`, `HoMER Network Vocabulary`, `Historical Periodicals`, `LLM Hallucination Audit`, `Multilingual Archives`, `Frictionless Data`, `Open Protocols`, `BnF Gallica`, `Ottoman State Archives`
- **Related Identifiers (Add BOTH):**
  1. **Relation:** `Is supplement to` (`isSupplementTo`) → `https://github.com/ayhauy/ottoman-cinema-press` (`URL`)
  2. **Relation:** `Is supplement to` (`isSupplementTo`) → `https://ayhauy.github.io/ottoman-cinema-press/` (`URL`)

- **Description (Copy/Paste into Zenodo):**

  > **Ottoman Cinema Press (OCP) v1.0** is an open, multi-scale, and **epistemically audited** Digital Humanities dataset and reusable methodological toolkit documenting early cinema exhibition, spectatorship, periodicals, controlled vocabularies, and archival records in Istanbul and the late Ottoman Empire / early Republic of Turkey (**1896–1928**).
  >
  > Developed as part of the research program *"Method at the Periphery: Digital Cinema Historiography in Turkey"* in critical dialogue with international New Cinema History infrastructures (*Cinema Context*, *Cinema Belgica*, and the **HoMER Network Vocabulary**), OCP v1.0 integrates **2,415 structured rows** across four evidentiary scales plus open agentic reading/archival protocols:
  >
  > 1. **Micro — Pilot Critical Edition & Dual Epistemic Audit (`SH-1-67`):** Coordinate-anchored (`xyxy`) critical edition of *Sinema Haberleri* No. 67 (9 December 1914, private copy `D173`) with 20 text blocks, 11 announced programme items, 4 ticket tariff tiers, **58 OCV-to-HoMER Network Vocabulary alignment candidates** (`Broader` / `Contextual` / `Withdraw` / `Local`), and **15 OCP LLM-extraction audit decisions** (`Keep` / `Scope` / `Correct`).
  > 2. **Meso — Ottoman Cinema Periodicals Corpus (1914–1928) & Multi-Venue Programming:** Bibliographic registry of **16** Ottoman/bilingual cinema periodicals (including 3 documented archival gaps such as 7 May 1914 *Türk Sineması / Cinéma-Turc*), standardized **67-issue holdings registry (`OCP_Holdings.csv`)** + **25 cross-issue OCV term links (`OCV_Issue_Links.csv`)**, a SHA-256 inventory of 216 local archival files (4 exact duplicates flagged; **zero institutional PDFs redistributed**), **138** venue-day entries from *Sinema Rehberi* (19–25 April 1924, 23 venues, strictly tagged `reported_programme`), and **45 cross-linked Istanbul venues** (`istanbul_venues.geojson`, explicitly tagged `street_approx` / `district_centroid`).
  > 3. **Macro — Tri-Archival Discovery Catalogs (1896–1928):** **552** BnF Gallica Francophone press records (with IIIF links), **90** *La Turquie* (1908–1911) entries (**18** visually verified clippings), and **1,125** Turkish State Archives abstracts (1,073 BOA + 52 BCA spanning Hijri, Rumi, and Gregorian calendars).
  > 4. **Open Protocols, Errata & Collaborative Infrastructure (`skills/`, `agents/`, `errata/`, `CONTRIBUTING.md`):** Reproducible three-layer Ottoman periodical protocols (`V3-S` → `V3-T` → `V1-A` v1.1), Glossary v1.1 with `external_reference` discipline, 9 historical distinctions & 20-question audit tables (`data/protocols/`), Gallica SRU/IIIF and BOA/BCA multi-calendar agent protocols, an open errata log (*Vizyon Sineması*, `OCP-001`, `OCP-012`, `OCP-013`), and an *"Adopt an Issue / Adopt a Fonds / Adopt a Term"* collaboration framework.
  >
  > Interactive GitHub Pages portal: https://ayhauy.github.io/ottoman-cinema-press/

---

## 2. Publication Sequence (GitHub Public + Pages + Zenodo `25715652`)

1. **CRITICAL — Protect Private Vault Before Publishing (`OCP_Private_Source.zip`):** Your existing private `ayhauy/ottoman-cinema-press` repo currently contains `OCP_Private_Source.zip` and `OCP_Sayi_Envanteri.xlsx` (which includes selected source images). Simply deleting them in a new commit would leave them in Git history!
   - **Safe Approach:** Rename your existing private repo to **`ayhauy/ottoman-cinema-press-private`** (keep Private forever), then create a fresh empty **`ayhauy/ottoman-cinema-press`** repo before pushing clean `v1.0.0`.
   - Also remember to upgrade `ayhauy/sinemarsiv` (`V1-A` v1.0 → `v1.1` without the old *Vizyon Sineması* example) before making `sinemarsiv` public.
2. **Push to GitHub & enable Pages (`/docs`):**
   ```bash
   cd "/Users/ayhauy/Documents/ottoman cinema press/ottoman-cinema-press-release"
   find . -iname "*.pdf"   # must return empty
   git init -b main
   git add .
   git commit -m "Release Ottoman Cinema Press (OCP) v1.0.0 (DOI: 10.5281/zenodo.25715652)"
   git tag -a v1.0.0 -m "Ottoman Cinema Press (OCP) v1.0.0"
   git remote add origin https://github.com/ayhauy/ottoman-cinema-press.git
   git push -u origin main --tags
   ```
   - Settings → **Make Public** → **Pages**: Branch `main`, Folder `/docs` → **Save**.
   - Verify **https://ayhauy.github.io/ottoman-cinema-press/** loads cleanly.
3. **Publish Zenodo Draft `25715652`:**
   - Open `https://zenodo.org/uploads/25715652` → upload `ottoman-cinema-press-v1.0.0.zip` → paste metadata above → click **Publish** (`https://doi.org/10.5281/zenodo.25715652` becomes active for citation in Article 1, Data Paper, and Article 2!).
