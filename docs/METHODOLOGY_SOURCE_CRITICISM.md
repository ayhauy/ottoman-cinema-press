# Methodology: Digital Source Criticism, Tool Criticism, and HoMER Vocabulary Alignment in Ottoman Cinema Press (OCP)

## 1. Theoretical Grounding: Digital Source, Tool, and Corpus Criticism

Digital Film Historiography increasingly relies on structured databases, optical character / handwritten text recognition (OCR/HTR), and Large Language Models (LLMs) to transform historical press archives into queryable research datasets. When applied to **Arabic-script Ottoman Turkish** and **multilingual Levant sources (1896–1928)**, standard extraction pipelines introduce two compounding distortions:

1. **Source-Level Flattening:** Early cinema press texts are overwhelmingly promotional, partisan, or anticipatory. Converting a newspaper puff piece into a flat relational triple (`Venue — screens — Film`, `Venue — competes_with — All Cinemas`) erases the boundary between *what a periodical announced or praised* and *what can be historically corroborated*.
2. **Tool-Level Misreadings on Low-Resource Scripts:** Vision-language and text models operating on Ottoman lithography or worn metal type frequently fabricate plausible-sounding Ottoman place names, misread single Perso-Arabic diacritical dots (*nuqta*), or over-infer institutional relationships from ambiguous syntax.

**Ottoman Cinema Press (OCP) v1.0** responds by grounding its data model in five established traditions of Digital Humanities and Digital History scholarship:
- **Digital Source Criticism & Digital Hermeneutics** (Fickers & Tatarinov, 2022; Fickers & Clavert, 2022, *Journal of Digital History*): documenting every step of how historical documents are digitized, transcribed, and transformed into structured records.
- **Digital Tool Criticism & Data Criticism** (Koolen, van Gorp, & van Ossenbruggen, 2019, *Digital Scholarship in the Humanities*): systematically examining how computational tools (HTR/OCR engines, LLMs, search interfaces) shape, bias, or distort historical outputs.
- **Corpus Criticism** (Bode, 2019, 2020): treating archival survival gaps, digitization absences, and collection boundaries as explicit structural properties of the corpus rather than invisible omissions.
- **Capta and Uncertainty** (Drucker, 2011, *Digital Humanities Quarterly*): recognizing historical data as situated *capta* (taken, not given) where ambiguity and provisional readings must remain legible in the data structure itself.
- **Data Provenance & Datasheets for Datasets** (Gebru et al., 2021, *Communications of the ACM*): preserving full source provenance, checksums, rights boundaries, and misuse warnings across every released table.

---

## 2. Five Foundational Source-Critical Principles

1. **Advertised / Promised ≠ Verified Screening**
   - *Empirical warrant inside the source itself:* Block `B07` of *Sinema Haberleri* No. 67 (9 Dec 1914) prints: *"Müdîriyet lede'l-îcâb programı kâmilen veya kısmen tebdîl itmek hak ve salâhiyetine mâlikdir"* ("Management reserves the right to change the programme in whole or in part if necessary").
   - Consequently, both `SH-1-67` (`programme.csv`) and the 138 venue-day entries from *Sinema Rehberi* (`sinema_rehberi_1924_programmes.csv`) are explicitly coded as `reported_programme` with `actual_screening_verified=false`.
   - Similarly, the *Sinema Haberleri* No. 67 announcement of the Ayastefanos Russian monument demolition film (`A06`–`A08`) is coded as `promised_screening` (`OCP-004`): 9 December 1914 is the date the newspaper announced that reels sent to Budapest *would arrive within a few days*, NOT a verified screening date.

2. **Editorial Appraisal ≠ Measured Fact**
   - Evaluative rhetoric (*"millî bir temâşâhâne"*, *"bütün sinemalar ile rekâbet iden ve onların hepsine tefevvuk eyleyen"*, *"salonu erkenden doluyor"*) is classified as `appraisal` (`OCP-002`) or `competition_rhetoric` (`OCP-005`). No attendance counts, box-office metrics, or market-competition edges are generated from laudatory prose.

3. **No Premature Entity Resolution**
   - Initials are never silently expanded (`M. Kemâl` in `A01` is preserved as printed in `SH-1-67`, while secondary-literature identification as *M. Kemal Seden* is isolated in bibliographic notes).
   - Phonetic variants (`Mösyö Mordo` / `Murdo`, `OCP-007`) and dual roles (`Ali Efendi Sineması` as physical venue vs. business partnership) are kept separate until independent authority files corroborate identity.
   - Multi-venue homonyms across Istanbul (e.g., Beyoğlu *Palas* vs. Divanyolu *Sinema Palas*; Kadıköy *Apollon* vs. Şişhane *Apollon*) are never auto-merged.

4. **Explicit Cartographic & Philological Uncertainty**
   - Unclear readings retain bracketed markers (`[…]`, `[?]`) and boolean `uncertain_reading` flags.
   - Every coordinate pair in `istanbul_venues.geojson` carries an explicit `coord_precision` field (`street_approx` or `district_centroid`) — avoiding spurious cadastral precision.

5. **Transparent Review Status (`review: pending`)**
   - AI-assisted visual checks (`AI_visual_2026-12-24`) are explicitly distinguished from final specialist sign-off (`human_review=pending`). Nothing is presented as finalized gold-standard text prior to specialist philological verification.

---

## 3. Dual Verification Workflow: Tool Criticism + Vocabulary Alignment

### 3.1 Axis A — Tool Criticism of LLM/OCR Extractions (`Keep / Correct / Scope / Withdraw`)
In `data/pilot_edition_sh67/prior_review.csv` and `ocp_extraction_review_en.csv`, 15 relations originally extracted by an LLM (`Sinema_Haberleri_67_V1-A_Output_v1.0_04052026.json`) from *Sinema Haberleri* No. 67 were verified line-by-line against the page scan (`D173`):

| Decision | Count | Meaning | Concrete `SH-1-67` Examples |
|---|---:|---|---|
| **Keep** (`Koru`) | 7 | Supported by source scan within its explicit claim boundary | `OCP-002` (editorial appraisal), `OCP-003` (reported screening), `OCP-004` (promised screening), `OCP-006`/`007` (filming attribution), `OCP-010` (newspaper address), `OCP-011` (masthead role) |
| **Scope** (`Sınırla`) | 5 | Over-generalized or rhetorically inflated; must be narrowed | `OCP-005` (competition rhetoric), `OCP-008` (co-mention ≠ independent collaboration proof), `OCP-009` (praise ≠ paid ad/subscription), `OCP-014` (Fatih Mosque courtyard only), `OCP-015` (near Ayastefanos — no pinpoint coords) |
| **Correct** (`Düzelt`) | 3 | Concrete OCR/LLM hallucination or lexical misreading fixed via visual check | **`OCP-001`:** Fabricated *"Bahçekapı"* (actual text reads *"Pâyitahtımızda, sevgili İstanbulumuzda"*; Bâbıâli address is on p. 2).<br>**`OCP-012`:** Misread *"Vodayna (?)"* (actual scan reads **Budapeşte** for film developing).<br>**`OCP-013`:** Single-dot Ottoman misread of ***şerîki*** ("partner") as ***şerîti*** ("reel"), which caused the LLM to fabricate a commissioning claim. |
| **Withdraw** (`Geri çek`) | 0 (in `SH-1-67`; active in schema) | Unsupported claim removed entirely | Reserved for unrecoverable fabrications with zero textual anchor. |

> **Why `OCP-013` matters for digital tool criticism:** Confusing شريكى (*şerîki*, "partner of Ali Efendi Cinema") with شريطى (*şerîti*, "reel of Ali Efendi Cinema") is a one-letter Ottoman-script failure mode that reverses the economic history of early Ottoman film production (co-partnership vs. institutional commissioning). Preserving this verification record in `errata/ERRATA_LOG.md` turns a tool error into reusable evaluation and pedagogical material.

---

### 3.2 Axis B — OCV ↔ HoMER Network Vocabulary Alignment (`ocv_homer_alignment.csv`)
To support interoperability with the **HoMER Network** (History of Moviegoing, Exhibition and Reception) without flattening historical Ottoman semantics into Eurocentric defaults, OCP reviews `58` Ottoman lexical candidates (`OCV-0010`–`OCV-0224`) against the HoMER Controlled Vocabulary (`https://homernetwork.github.io/vocabulary/`):

| Alignment Decision | Count | Methodological Rationale & Key Examples |
|---|---:|---|
| **Broader** (`Üst kavram`) | 2 | `temâşâḫâne` (`OCV-0011`, `OCV-0101`): Broadened from `venues:Cinema_theatre` → `venues:Venue` because an Ottoman *temâşâhâne* ("house of spectacle") hosted multiple performative forms and cannot be collapsed into a dedicated cinema hall. |
| **Contextual** (`Bağlama bağlı`) | 1 | `sinema` (`OCV-0118`): Maps to `venues:Venue` **only** in spatial contexts; must NOT map when referring to the art form, apparatus, or commercial enterprise. |
| **Withdraw** (`Geri çek`) | 3 | `operatör` (`OCV-0012` ↛ `roles:Projectionist` — in `SH-1-67` Ali Fuad Bey is filming outdoors, not projecting); `ḫalḳ` (`OCV-0019` ↛ `audiences:cinema_audience` — discursive "the public", not ticket-buying audience); `mü'essis` (`OCV-0030` ↛ `roles:Owner` — founder ≠ legal owner/operator). |
| **Proper name** (`Özel ad`) | 5 | `Ali Efendi Sînemâsı`, `Bâġçeḳapu`, `Bâb-ı 'Âlî`, `Taḳdîrci`, `Müjdeci`: Routed to historical authority files rather than conceptual taxonomies. |
| **Local role** (`Yerel rol`) | 3 | `ṣâḥib ve müdîr`, `müteşebbis`, `şerîk`: Periodical masthead or Ottoman partnership roles preserved locally without forcing misaligned film-industry roles. |
| **Local record** (`Yerel kayıt`) | 44 | Period Ottoman calendar terms (`Rûmî`, `Teşrîn-i S̱ânî`), technical borrowings (`développement`), and discourse lexemes retained in the Ottoman Cinema Vocabulary (OCV). |

---

## 4. Multi-Scale Cross-Archival Triangulation (1896–1928)

OCP bridges three archival ecologies that are rarely queried together:
1. **Ottoman-script & Bilingual Cinema Press (1914–1928):** Fine-grained programming, pricing, and local cultural discourse (`SH-1-67`, *Sinema Rehberi* 1924, 16 catalogued titles).
2. **Francophone Levant Press in BnF Gallica (1896–1928):** Earliest verified public projections (*Le Stamboul*, 12 Dec 1896, Salle Sponeck), early permanent halls and audience protests (*La Turquie*, 22 Sep 1908, Cinémathéâtre de Péra), and IIIF-linked visual evidence.
3. **Ottoman & Early Republican State Archives (BOA / BCA, 1896–1928):** Administrative licensing, fire/electrical safety, Darülaceze charity taxes, censorship, and corporate charters queried simultaneously across Hijri (`1313–1347`), Rumi (`1311–1344`), and Gregorian (`1896–1928`) date systems.

By linking all three through `istanbul_venues_master.csv` while preserving each archive's distinct data provenance and claim status (`claim_type`), OCP enables multi-scale historical inquiry without collapsing disparate archival realities into illusory uniformity.

---

## 5. Key Methodological References

- Bode, K. (2019). *A World of Fiction: Digital Collections and the Future of Literary History*. University of Michigan Press. https://doi.org/10.3998/mpub.8784777
- Bode, K. (2020). Why you can't model away bias. *Modern Language Quarterly*, 81(1), 95–124. https://doi.org/10.1215/00267929-7933102
- Drucker, J. (2011). Humanities approaches to graphical display. *Digital Humanities Quarterly*, 5(1).
- Fickers, A., & Clavert, F. (2022). Publishing digital history scholarship in the era of updatism. *Journal of Digital History*. https://doi.org/10.1515/JDH-2022-0003
- Fickers, A., & Tatarinov, J. (Eds.). (2022). *Digital History and Hermeneutics: Between Theory and Practice*. De Gruyter Oldenbourg. https://doi.org/10.1515/9783110723991
- Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM*, 64(12), 86–92. https://doi.org/10.1145/3458723
- Koolen, M., van Gorp, J., & van Ossenbruggen, J. (2019). Toward a model for digital tool criticism: Reflection as integrative practice. *Digital Scholarship in the Humanities*, 34(2), 368–385. https://doi.org/10.1093/llc/fqy048
