# Methodology: Epistemic Auditing & HoMER Vocabulary Alignment in Ottoman Cinema Press (OCP)

## 1. Why Epistemic Auditing Matters for Ottoman Film History

Digital Film Historiography increasingly relies on structured databases, automated OCR/HTR, and Large Language Models (LLMs) to transform historical press archives into queryable knowledge graphs. When applied to **Arabic-script Ottoman Turkish** and **multilingual Levant sources (1896–1928)**, standard extraction pipelines introduce two compounding distortions:

1. **Source-Level Epistemic Inflation:** Early cinema press texts are overwhelmingly promotional, partisan, or anticipatory. Converting a newspaper puff piece into a flat relational triple (`Venue — screens — Film`, `Venue — competes_with — All Cinemas`) erases the boundary between *what a periodical announced or praised* and *what can be historically corroborated*.
2. **Model-Level Hallucination on Low-Resource Scripts:** Vision-language and text models operating on Ottoman lithography/typesetting frequently fabricate plausible-sounding Ottoman place names, misread single Arabic-script dots (*nuqta*), or over-infer institutional relationships from ambiguous syntax.

**Ottoman Cinema Press (OCP) v1.0** responds by treating **epistemic provenance and error auditing as first-class data layers** rather than informal footnotes.

---

## 2. Five Foundational Epistemic Principles

1. **Advertised / Promised ≠ Actual Screening**
   - *Empirical warrant inside the source itself:* Block `B07` of *Sinema Haberleri* No. 67 (9 Dec 1914) prints: *"Müdîriyet lede'l-îcâb programı kâmilen veya kısmen tebdîl itmek hak ve salâhiyetine mâlikdir"* ("Management reserves the right to change the programme in whole or in part if necessary").
   - Consequently, both `SH-1-67` (`programme.csv`) and the 138 venue-day entries from *Sinema Rehberi* (`sinema_rehberi_1924_programmes.csv`) are explicitly coded as `reported_programme` with `actual_screening_verified=false`.
   - Similarly, the famous *Sinema Haberleri* No. 67 announcement of the Ayastefanos Russian monument demolition film (`A06`–`A08`) is coded as `promised_screening` (`OCP-004`): 9 December 1914 is the date the newspaper announced that reels sent to Budapest *would arrive within a few days*, NOT a verified screening date.

2. **Editorial Appraisal ≠ Measured Fact**
   - Evaluative rhetoric (*"millî bir temâşâhâne"*, *"bütün sinemalar ile rekâbet iden ve onların hepsine tefevvuk eyleyen"*, *"salonu erkenden doluyor"*) is classified as `appraisal` (`OCP-002`) or `competition_rhetoric` (`OCP-005`). No attendance counts, box-office metrics, or network competition edges are emitted from laudatory prose.

3. **Anti-Premature Entity Resolution**
   - Initials are never silently expanded (`M. Kemâl` in `A01` is preserved as printed in `SH-1-67`, while secondary-literature identification as *M. Kemal Seden* is isolated in bibliographic notes).
   - Phonetic variants (`Mösyö Mordo` / `Murdo`, `OCP-007`) and dual roles (`Ali Efendi Sineması` as physical venue vs. business partnership) are kept separate until independent authority files corroborate identity.
   - Multi-venue homonyms across Istanbul (e.g., Beyoğlu *Palas* vs. Divanyolu *Sinema Palas*; Kadıköy *Apollon* vs. Şişhane *Apollon*) are never auto-merged.

4. **Explicit Cartographic & Philological Uncertainty**
   - Unclear readings keep bracketed markers (`[…]`, `[?]`) and boolean `uncertain_reading` flags.
   - Every coordinate pair in `istanbul_venues.geojson` carries an explicit `coord_precision` field (`street_approx` or `district_centroid`) — never spurious pinpoint coordinates.

5. **Open `review: pending` Transparency**
   - AI-assisted visual checks (`AI_visual_2026-12-24`) are explicitly distinguished from final specialist sign-off (`human_review=pending`). Nothing is misrepresented as gold-standard finalized truth before human scholarly verification.

---

## 3. Dual Audit Framework: OCP + OCV–HoMER

### 3.1 Axis A — OCP AI-Extraction Audit (`Keep / Correct / Scope / Withdraw`)
In `data/pilot_edition_sh67/prior_review.csv` and `ocp_epistemic_audit_en.csv`, 15 relations originally extracted by an LLM (`Sinema_Haberleri_67_V1-A_Output_v1.0_04052026.json`) from *Sinema Haberleri* No. 67 were audited line-by-line against the page scan (`D173`):

| Decision | Count | Meaning | Concrete `SH-1-67` Examples |
|---|---:|---|---|
| **Keep** (`Koru`) | 7 | Supported by source scan within its explicit epistemic framing | `OCP-002` (editorial appraisal), `OCP-003` (reported screening), `OCP-004` (promised screening), `OCP-006`/`007` (filming attribution), `OCP-010` (newspaper address), `OCP-011` (masthead role) |
| **Scope** (`Sınırla`) | 5 | Over-generalized or rhetorically inflated; must be narrowed | `OCP-005` (competition rhetoric), `OCP-008` (co-mention ≠ independent collaboration proof), `OCP-009` (praise ≠ paid ad/subscription), `OCP-014` (Fatih Mosque courtyard only), `OCP-015` (near Ayastefanos — no pinpoint coords) |
| **Correct** (`Düzelt`) | 3 | Concrete OCR/LLM hallucination or lexical misreading fixed via visual check | **`OCP-001`:** Hallucinated *"Bahçekapı"* (actual text reads *"Pâyitahtımızda, sevgili İstanbulumuzda"*; Bâbıâli address is on p. 2).<br>**`OCP-012`:** Hallucinated *"Vodayna (?)"* (actual scan reads **Budapeşte** for film developing).<br>**`OCP-013`:** Single-dot Ottoman misread of ***şerîki*** ("partner") as ***şerîti*** ("reel"), which caused the LLM to fabricate a commissioning claim! |
| **Withdraw** (`Geri çek`) | 0 (in `SH-1-67`; active in schema) | Unsupported claim removed entirely | Reserved for unrecoverable hallucinations with zero textual anchor. |

> **Why `OCP-013` matters for DH:** Confusing شريكى (*şerîki*, "partner of Ali Efendi Cinema") with شريطى (*şerîti*, "reel of Ali Efendi Cinema") is a classic one-letter Ottoman-script failure mode that flips the entire economic history of Ottoman film production (co-partnership vs. institutional commissioning). Documenting this audit trail turns a failure into reusable training and teaching data.

---

### 3.2 Axis B — OCV ↔ HoMER Network Vocabulary Alignment (`ocv_homer_alignment.csv`)
To ensure interoperability with the **HoMER Network** (History of Moviegoing, Exhibition and Reception) while resisting conceptual Eurocentrism, OCP audits `58` Ottoman lexical candidates (`OCV-0010`–`OCV-0224`) against the HoMER Controlled Vocabulary (`https://homernetwork.github.io/vocabulary/`):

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

OCP deliberately bridges three archival ecologies that are rarely queried together:
1. **Ottoman-script & Bilingual Cinema Press (1914–1928):** Fine-grained programming, pricing, and local cultural discourse (`SH-1-67`, *Sinema Rehberi* 1924, 16 catalogued titles).
2. **Francophone Levant Press in BnF Gallica (1896–1928):** Earliest verified public projections (*Le Stamboul*, 12 Dec 1896, Salle Sponeck), early permanent halls and audience protests (*La Turquie*, 22 Sep 1908, Cinémathéâtre de Péra), and IIIF-linked visual evidence.
3. **Ottoman & Early Republican State Archives (BOA / BCA, 1896–1928):** Administrative licensing, fire/electrical safety, Darülaceze charity taxes, censorship, and corporate charters queried simultaneously across Hijri (`1313–1347`), Rumi (`1311–1344`), and Gregorian (`1896–1928`) date systems.

By linking all three through `istanbul_venues_master.csv` while preserving each archive's distinct evidentiary status (`claim_type`), OCP enables multi-scale historical inquiry without collapsing disparate archival realities into illusory uniformity.
