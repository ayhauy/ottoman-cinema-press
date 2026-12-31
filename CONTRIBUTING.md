# Contributing to Ottoman Cinema Press (OCP)

**Ottoman Cinema Press (OCP)** is designed as a sustainable, international open-science commons for late Ottoman and early Republican cinema history (1896–1928) — explicitly built to move beyond single-scholar burnout by inviting philologists, film historians, archivists, and Digital Humanities researchers to collaborate in modular units.

---

## 1. Three Ways to Contribute: *"Adopt a Unit"*

### A. Adopt an Issue (*Bir Sayı Sahiplen*)
Pick any standardized issue ID directly from **`data/corpus/OCP_Holdings.csv`** (67 tracked issues across 12 series: 50 `PDF var`, 15 `Bulunamadı` unlocated *Film* issues, 2 `Ek görsel`) or `data/corpus/periodicals.csv` (priority queue: **`F-1-57`** *Ferah* No. 57, **`SY-1-01`–`04`** *Sinema Yıldızı*, **`SM-1-01`** *Sinema Mihveri* No. 1, **`SP-1-02`/`06`/`08`** *Sinema Postası*, **`OS-1-03`** *Opera-Sine*, *Artistik-Sine*, *Film Mecmuası / Le Film*).
- Process pages through the three-layer protocol in `skills/` (`V3-S` → `V3-T` → `V1-A` v1.1).
- Submit coordinate-anchored blocks (`blocks.csv`) or structured programme/entity tables via Pull Request or GitHub Issue.
- All new contributions start with `review: pending` until a second specialist reviews the reading against the scan.

### B. Adopt a Fonds (*Bir Fon Sahiplen*)
Pick a fonds or chronological slice in `data/archives/state_archives_boa_bca_1896_1928.csv` (e.g., `DH.EUM.5.Şb`, `ZB`, `Y.PRK`, `030.18.01`) or an unverified OCR candidate in `data/archives/la_turquie_1908_1911.csv` / `gallica_francophone_press_1896_1928.csv`.
- Visually inspect the original dossier or Gallica IIIF folio.
- Upgrade `full_document_inspected=false` → `true` (or `visually_verified=false` → `true`) with exact archival locator, brief summary, and provenance note.

### C. Adopt a Term or Venue (*Bir Terim veya Mekân Sahiplen*)
Pick a candidate in `data/pilot_edition_sh67/ocv_homer_alignment.csv`, `skills/ottoman_cinema_periodicals_glossary_v1.1_13112026.json`, or `data/corpus/istanbul_venues_master.csv`.
- Verify etymology, Ottoman script orthography, or critical alignment with the **HoMER Network Vocabulary** (`Broader` / `Contextual` / `Withdraw` / `Local`).
- Improve venue address provenance — **always separating what is printed in a primary source from external scholarly knowledge using `external_reference`**.

---

## 2. Five Non-Negotiable Epistemic & Legal Ground Rules

Every Pull Request or Issue contribution MUST respect these five rules:
1. **Never redistribute institutional PDFs or raw copyrighted scans.** Submit only open structured CSV/JSON/GeoJSON metadata, call numbers, SHA-256 digests, and public-domain IIIF links.
2. **Never conflate advertised/promised screenings with verified screenings.** Keep `claim_type=reported_programme` or `promised_screening` and `actual_screening_verified=false` unless independent proof exists.
3. **Never hide uncertainty or errors.** Preserve `[…]` and `[?]` markers, keep `review: pending` until specialist sign-off, and log discovered errors transparently in `errata/ERRATA_LOG.md` rather than silently deleting history.
4. **Never prematurely merge ambiguous entities or fake pinpoint coordinates.** Keep initials unexpanded (`M. Kemâl`), phonetic variants distinct (`Mösyö Mordo`), and spatial coordinates tagged (`street_approx` or `district_centroid`).
5. **Credit & Licensing:** Contributors are credited in release notes, `CITATION.cff` (for substantive dataset versions), and Zenodo version metadata. Data/docs contributions are licensed under **CC BY 4.0**; code/protocols under **MIT**.

---

## Türkçe Özet — Katkı ve İşbirliği Rehberi (*Bir Sayı / Bir Fon / Bir Terim Sahiplen*)

**Ottoman Cinema Press (OCP)**, Osmanlıca ve çok dilli erken dönem sinema arşivlerini tek bir araştırmacının omzundan alıp ulusal ve uluslararası işbirliğine açmak üzere tasarlanmıştır:
- **Bir Sayı Sahiplen:** `F57`, `SY18`, `SM1` veya diğer 1914–1928 süreli yayın sayılarından birini `skills/` klasöründeki `V3-S → V3-T → V1-A` protokolüyle okuyup `review: pending` etiketiyle katkı sunun.
- **Bir Fon Sahiplen:** BOA/BCA katalog özetlerinden (`state_archives_boa_bca_1896_1928.csv`) veya Gallica/*La Turquie* OCR adaylarından bir grubu özgün belge/IIIF görüntüsüyle doğrulayın.
- **Bir Terim / Mekân Sahiplen:** `OCV`–HoMER sözlük hizalamalarına veya 45 maddelik İstanbul sinema mekânları listesine kaynaklı (`external_reference` ayrımlı) düzeltme önerin.
- **Temel Kurallar:** Kurum PDF'leri **kesinlikle yüklenmez**; ilan edilen program ile fiilî gösterim karıştırılmaz; saptanan tüm okuma hataları gizlenmeden `errata/ERRATA_LOG.md` dosyasına kaydedilir.
