# Open Errata & Verification Log (`errata/ERRATA_LOG.md`)

**Principle:** *Uncertainty is data, not failure — and documented error is digital tool criticism.*  
In low-resource Perso-Arabic / Ottoman Turkish Digital Humanities, silently overwriting OCR or LLM misreadings destroys critical methodological evidence. Following the principles of **digital source criticism** (Fickers & Tatarinov, 2022) and **digital tool criticism** (Koolen, van Gorp, & van Ossenbruggen, 2019), every major misreading discovered during visual and philological review of the Ottoman Cinema Press (OCP) workflow is logged permanently here, preserving what went wrong, how it was caught, and how the schema evolved in response.

---

## ERR-001 — Phantom Venue: "Vizyon / Vision Sineması (Kadıköy)" (*Sinema Yıldızı* 18-3)
- **Date Logged:** 13 November 2026 (full Turkish documentation in `errata/Duzeltme_Notu_Vizyon_Sinemasi_v1.0_13112026.md`)
- **Affected Prior Artifacts:** `Sinema_Yildizi_Issue_18-3_V3-T_Output_v1.0_10042026`, `Sinema_Yildizi_Test_V3T_Output_v1.0_23042026.md`, `ottoman_cinema_periodicals_glossary_v1.0.json`, `V1-A` v1.0.
- **What Went Wrong:** Early `V3-T` / `V1-A` runs interpreted parenthesized `(vîzyon)` next to `Ḳâḍıköy` as a cinema hall named *"Vizyon / Vision Cinema (Kadıköy)"*.
- **Correction:** Re-reading the original scan shows: `olan (Mâjîḳ Sînemâsı) Ḳâḍıköy (vîzyon)una / yeni diye yüksek bir fiyât ṭaleb etmekdedir.` Here *vizyon* is the French distribution-run term (*première / seconde vision* — the film's run in the Kadıköy zone), NOT a venue name. Four converging proofs confirm this: (1) possessive suffix `-na` (نه), (2) absence of ablative `-den`, (3) article topic (regional first-run pricing), and (4) absence from Gökmen's 210-venue Istanbul directory.
- **Secondary Capture Error Caught:** In the 23.04.2026 `V3-S` run, two columns interleaved line-by-line, corrupting `Mâjîḳ` (ماژيق) into `Mâjrîḳ` (مأزريق).
- **Schema Evolution Triggered:**
  1. Glossary upgraded to `v1.1` (`skills/ottoman_cinema_periodicals_glossary_v1.1_13112026.json`): *vizyon* moved from `venues` to `commerce_distribution`; `Fer'` → `Feraḥ` fixed.
  2. New mandatory **`external_reference`** field added to separate textually printed data from external scholarly knowledge.
  3. `V1-A` upgraded to `v1.1`: parentheses in Ottoman print explicitly flagged as marking foreign loanwords as well as proper names.

---

## ERR-002 — Fabricated Venue District: "Bahçekapı" (`OCP-001`, *Sinema Haberleri* No. 67)
- **Date Logged:** 24 December 2026 (`data/pilot_edition_sh67/prior_review.csv` & `ocp_extraction_review_en.csv`)
- **What Went Wrong:** LLM extraction (`V1-A`) emitted `Ali Efendi Sineması — located_in — Bahçekapı` with `strong` confidence, fabricating quote `'Bâġçeḳapı'da... millî bir temâşâ-ḫâne'`.
- **Correction:** Visual inspection of `SH-1-67` Block `A02` confirms the opening praise actually reads: `Pâyitaḫtımızda, sevgili İstanbulumuzda... millî bir temâşâḫâne vardır.` The actual venue address (*Bâb-ı Âlî Caddesinde Sabâh Matbaası karşısında*) appears separately on scan 2 (Block `B01`).
- **Decision:** `Correct` (`Düzelt`).

---

## ERR-003 — Misread Laboratory City: "Vodayna (?)" → Budapest (`OCP-012`, *Sinema Haberleri* No. 67)
- **Date Logged:** 24 December 2026 (`data/pilot_edition_sh67/prior_review.csv`)
- **What Went Wrong:** Initial transcription rendered the destination city for developing the Ayastefanos monument film reels as unidentified `"Vodayna (?)"`.
- **Correction:** Visual check of Block `A08` confirms **Budapeşte** (Budapest) for film developing (*[Devolopman?] idilmek üzere Budapeşte'ye gönderilen meẕkûr şerîṭler*). Completion of developing, return shipment, and actual screening remain separately unverified.
- **Decision:** `Correct` (`Düzelt`).

---

## ERR-004 — Single-Dot Ottoman Lexical Flip: *şerîti* ("reel") vs. *şerîki* ("partner") (`OCP-013`, *Sinema Haberleri* No. 67)
- **Date Logged:** 24 December 2026 (`data/pilot_edition_sh67/prior_review.csv`)
- **What Went Wrong:** Model read `(Ali Efendi Sinemâsı) şerîṭi` ("the Ali Efendi Cinema reel") and inferred an institutional commissioning relation (`Ali Efendi Sineması — commissions_production_of — Ayastefanos film`).
- **Correction:** Visual check of Block `A07` confirms **şerîki** (شريكى, "partner"): `(ʿAlî Efendi Sineması) şerîki operatör ʿAlî Fuʾâd Beg`, attesting a **business partnership** between camera operator Ali Fuad Bey and Ali Efendi Cinema rather than a commissioning contract.
- **Decision:** `Correct` (`Düzelt`); cross-linked to `OCV-0010` (`şerîṭ`) and `OCV-0224` (`şerîk`).

---

## ERR-005 — Over-Specific HoMER Ontology Mappings (`OCV-0011`, `OCV-0012`, `OCV-0019`, `OCV-0030`)
- **Date Logged:** December 2026 (`data/pilot_edition_sh67/ocv_homer_alignment.csv`)
- **Corrections Applied:**
  - `operatör` (`OCV-0012`): Withdrawn from `roles:Projectionist` (in `SH-1-67`, Ali Fuad Bey is filming outdoors, not projecting).
  - `ḫalḳ` (`OCV-0019`): Withdrawn from `audiences:cinema_audience` (discursive nationalist public ≠ measurable ticket-buying audience).
  - `mü'essis` (`OCV-0030`): Withdrawn from `roles:Owner` (founder ≠ legal proprietor/operator).
  - `temâşâḫâne` (`OCV-0011`, `OCV-0101`): Broadened from `venues:Cinema_theatre` → `venues:Venue`.
