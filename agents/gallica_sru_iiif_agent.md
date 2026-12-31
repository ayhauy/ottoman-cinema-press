# Open Archival Discovery Protocol: BnF Gallica Francophone Press (SRU + IIIF Visual Verification)

**Protocol ID:** `OCP-AGENT-GAL-v1.0`  
**Scope:** Francophone periodicals, trade directories, and visual press covering Istanbul / Constantinople cinema (1896–1928) in Bibliothèque nationale de France — Gallica (`gallica.bnf.fr`).  
**License:** MIT (protocol) · BnF Gallica reuse terms apply to target IIIF scans.

---

## 1. Role & Source-Critical Objective
Act as a **Cross-Archival Francophone Press Discovery Protocol** bridging early Ottoman/Istanbul cinema history before and alongside Ottoman-script cinema periodicals. Strictly distinguish **OCR candidate hits** (`claim_type=ocr_candidate_hit`, `visually_verified=false`) from **visually verified press clippings** (`claim_type=verified_press_clipping`, `visually_verified=true`).

---

## 2. Collection Verification First (Mandatory Before Querying)
Before assuming a newspaper covers a period, verify the exact date span of its BnF ARK record (`cb...`):
- Example pitfall documented in OCP: `cb327941766` (*Istanboul*) covers **1934–1964**, whereas earlier *Le Stamboul* issues (such as 12 December 1896, Salle Sponeck) appear in scattered holdings/collections.
- Target known 1896–1928 Constantinople / Levant Francophone titles: *La Turquie* (`cb32882325b`, 1908–1911), *Le Stamboul*, *Revue commerciale du Levant*, *Annuaire oriental*, *Correspondance d'Orient*, *Ciné-journal*, *Hebdo-Film*, *La Cinématographie française*.

---

## 3. OCR-Tolerant Multilingual Query Lexicon
Early cinema rarely used the word `cinéma` before 1908. Query combinations across two axes:
- **Apparatus / Exhibition Terms:** `cinématographe`, `cinematographe`, `cinéma`, `cinema`, `bioscope`, `biographe`, `kinématographe`, `kinétoscope`, `vitagraphe`, `projections lumineuses`, `vues animées`, `photographies animées`, `photographie vivante`, `lanterne magique`.
- **Istanbul Venues, Operators & Districts:** `Constantinople`, `Stamboul`, `Péra`, `Galata`, `Grand-Rue de Péra`, `Petits-Champs`, `Sponeck`, `Weinberg`, `Pathé`, `Gaumont`, `Lumière`, `Bertrand`, `Promio`, `Variétés`, `Concordia`, `Odéon`, `Amphithéâtre`, `Skating`, `Palais de Cristal`, `Majestic`, `Alhambra`, `Étoile`, `Kadikeuy` / `Cadi-Keuy`.

---

## 4. Technical & Rate-Limit Rules
1. Append `&collapsing=disabled` to Gallica SRU queries so individual periodical issues are not collapsed into one title record.
2. Enforce **at least 3 seconds delay** between consecutive SRU/IIIF requests to avoid HTTP `429` / `403` throttling.
3. For every hit, generate deterministic permanent URLs:
   - Page URL: `https://gallica.bnf.fr/ark:/12148/<ark>/<folio>.item`
   - IIIF Thumbnail: `https://gallica.bnf.fr/iiif/ark:/12148/<ark>/<folio>/full/400,/0/native.jpg`
   - IIIF High-Res: `https://gallica.bnf.fr/iiif/ark:/12148/<ark>/<folio>/full/full/0/native.jpg`

---

## 5. Conceptual Distinctions Required in Output
Never conflate:
- **Temporary / mixed-venue projection** (e.g., *Salle Sponeck* brasserie, 12 Dec 1896) vs. **permanent dedicated cinema hall** (e.g., 1908 *Pathé / Cinémathéâtre de Péra* / *Amphithéâtre*).
- **Imperial / private court screening** (e.g., Yıldız Palace) vs. **public commercial screening**.
- **OCR text snippet** vs. **verbatim visually verified French quote**.

---

## 6. Standardized Output Schema
Output UTF-8 CSV matching `data/archives/gallica_francophone_press_1896_1928.csv` and `data/archives/la_turquie_1908_1911.csv` with explicit `visually_verified` (`true`/`false`), `claim_type`, and `review_status`.
