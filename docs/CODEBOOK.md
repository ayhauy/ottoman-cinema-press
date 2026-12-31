# Codebook — Ottoman Cinema Press (OCP) v1.0

Complete field-level documentation for all structured tables in `ottoman-cinema-press-release/data/`.

---

## 1. Pilot Critical Edition (`data/pilot_edition_sh67/`)

### 1.1 `blocks.csv` (20 rows)
Coordinate-anchored text blocks for *Sinema Haberleri* No. 67 (9 Dec 1914 / 26 Teşrîn-i sânî 1330).
- `issue`: Issue identifier (`SH-1-67`).
- `pdf`: Scan sequence index (`1` = front editorial page, `2` = programme & advertisement page). Note: printed pagination and completeness of the physical copy are unverified.
- `id`: Stable block identifier (`A01`–`A08` on scan 1; `B01`–`B12` on scan 2).
- `xyxy`: Bounding box `x1,y1,x2,y2` in pixels on the `1435 × 1900` reference scan. Overlapping boxes may occur where sentences share lines.
- `title`: Concise descriptive heading (TR).
- `translit`: Selective scholarly transliteration from Ottoman script (`/` = typographic break; `[…]` = illegible; `[?]` = tentative reading; brackets in `B09` are printed in the original).
- `tr`: Modern Turkish rendering (interpretive; original script remains authoritative in scan).
- `en`: English translation (interpretive).
- `note`: Source-critical, philological, and cross-reference note (e.g., citing `OCP-001`, `OCP-009`).
- `review`: Verification state (`pending` = awaiting specialist human sign-off).

### 1.2 `pages.csv` (2 rows)
- `issue`, `year`, `number`, `date_print`, `date_iso`: Bibliographic coordinates of `SH-1-67`.
- `source`: Data provenance code (`D173`, private research copy).
- `pdf`, `printed_page`, `file`, `sha256`, `blocks`: Scan index, unverified printed page slot, source filename, SHA-256 digest of source PDF, and block count.

### 1.3 `programme.csv` (11 rows)
- `no`: Sequence number (`1`–`11`) as advertised for 9–10 Dec 1914 (10-minute intervals follow items 3 and 7).
- `bolum`: Programme section (`1`, `2`, `3`).
- `kalem`: Item label (music/film title as printed, preserving unresolved `[…]` and `[?]`).
- `tur`: Stated genre/type (`müzik`, `manzara`, `komedi`, `dram`, `devam (5?)`, `komik`).
- `blok`: Anchor block ID (`B05`, `B06`).

### 1.4 `prices.csv` (4 rows)
- `tarife`: Tariff group (`Genel` vs. `Öğrenci ve çocuk`).
- `mevki`: Seating class (`1` = first class, `2` = second class).
- `kurus`, `para`: Ottoman currency units (`para` is additive to `kurus`; 40 para = 1 kuruş).
- `blok`: Anchor block ID (`B08`).

### 1.5 `entities.csv` (16 rows) & `contexts.csv` (17 rows)
- `entities.csv`: `ad` (entity string as attested), `tur` (entity type), `rol` (contextual role — explicitly preserving ambiguity such as *"yazarın kimliği açık"* or *"özgün film kimliği açık"*), `blok`.
- `contexts.csv`: `issue`, `source`, `location`, `form`, `context`, `layer`, `ocv` (link to OCV vocabulary ID), `review`, `excerpt`, `locator`, `block`.

### 1.6 `ocv_homer_alignment.csv` (58 rows; companion to verbatim `prior_candidates.csv`)
- `ocv_id`: Ottoman Cinema Vocabulary candidate ID (`OCV-0010`–`OCV-0224`).
- `attested_form_translit`, `ottoman_script`, `modern_turkish`, `english_gloss`: Multilingual lexical forms.
- `corpus_sigla`: Attested pilot sigla (`SK67`, `F57`, `SY18`, `SM1`).
- `linked_ocp_ids`: Cross-reference to `OCP-001`–`OCP-015` where lexical reading directly affects claim validity.
- `etymology_status_en`, `etymology_note_tr`: Lexicographic verification state.
- `prior_homer_proposal`, `homer_defined_in_vocab`: Initial HoMER mapping proposed before review and whether that concept existed in the HoMER Vocabulary.
- `alignment_decision_tr` / `alignment_decision_en`: Reviewed alignment decision:
  - `Broader` (`Üst kavram`): Map to a higher-level HoMER concept to avoid false specificity (e.g., `temâşâhâne → venues:Venue`).
  - `Contextual` (`Bağlama bağlı`): Conditional mapping depending on sense in context (`sinema → venues:Venue` only when designating a physical hall).
  - `Withdraw` (`Geri çek`): Reject mismatched HoMER concept (`operatör ↛ roles:Projectionist`; `halk ↛ audiences:Audience`; `müessis ↛ roles:Owner`).
  - `Local record` (`Yerel kayıt`) / `Local role` (`Yerel rol`): Retain in local Ottoman vocabulary without forcing an external HoMER match.
  - `Proper name` (`Özel ad`): Route to authority files rather than concept vocabulary.
- `reviewed_homer_concept`, `homer_uri`, `rationale_tr`, `page_links`, `review_status`.

### 1.7 `ocp_extraction_review_en.csv` (15 rows; companion to verbatim `prior_review.csv`)
- `ocp_id`: Verification record ID (`OCP-001`–`OCP-015`).
- `model_subject`, `model_predicate`, `model_object`, `model_confidence`, `model_proposed_type`: Original LLM-extracted claim from `Sinema_Haberleri_67_V1-A_Output_v1.0_04052026.json`.
- `review_decision_tr` / `review_decision_en`: One of `Keep` (`Koru`), `Correct` (`Düzelt`), `Scope` (`Sınırla`), or `Withdraw` (`Geri çek`).
- `reviewed_category_en`: Source-critically bounded claim category (e.g., `Reported screening`, `Promised screening`, `Editorial appraisal`, `Competition rhetoric`, `Laboratory dispatch`, `Business partnership`).
- `review_rationale_en`, `review_rationale_tr`, `visual_verification_batch`, `human_review` (`pending`).

---

## 2. Periodicals Corpus & Spatial Gazetteer (`data/corpus/`)

### 2.1 `periodicals.csv` (16 rows)
- `periodical_id`: Stable OCP identifier (`OCP-PER-01`–`OCP-PER-16`).
- `title_ottoman_tr`, `title_french_alt`: Primary Ottoman Turkish title and French companion title where bilingual.
- `year_start`, `year_end`, `first_known_issue_date`, `frequency_stated`.
- `languages`, `scripts`, `place_of_publication`, `associated_venue_or_org`, `editor_or_proprietor`.
- `holding_institutions`, `call_numbers`, `known_surviving_issues_lit`.
- `local_availability_status`: `present_in_local_collection` (13) or `missing_in_local_collection` (3).
- `local_file_count`, `local_unique_issue_count`, `pilot_critical_edition`, `secondary_refs`, `source_notes`, `review_status`.

### 2.2 `issues.csv` (216 rows)
- `inventory_id` (`OCP-FILE-001`–`OCP-FILE-216`), `record_type` (`periodical_issue_pdf`, `periodical_page_scan`, `periodical_photo_scan`, `archival_photo_misc`, `reference_literature`).
- `periodical_id`, `periodical_title`, `issue_label`, `date_resolved`, `language_or_half`.
- `holding_institution`, `call_number`, `local_relative_path`, `file_ext`, `file_bytes`, `sha256`.
- `exact_duplicate_of`: Relative path of first occurrence when SHA-256 matches identically (4 duplicates flagged).
- `public_pdf_redistributed`: Always `false` in public release.
- `verification_note`, `review_status`.

### 2.3 `istanbul_venues_master.csv` & `istanbul_venues.geojson` (45 rows / features)
- `venue_id` (`IST-VEN-01`–`IST-VEN-45`), `venue_name_canonical`, `multilingual_variants`.
- `district`, `neighborhood_or_street`, `venue_category` (`dedicated_cinema`, `mixed_venue_or_theater`, `palace_or_institutional`, `open_air_or_garden`).
- `first_attested_year`, `last_attested_year`, `source_layers`.
- `lat`, `lon`, `coord_precision` (`street_approx` or `district_centroid`).
- `source_note`, `review_status`.

### 2.4 `OCP_Holdings.csv` (67 rows; companion `OCP_Holdings_README.md`)
Standardized issue-level holdings registry spanning 12 periodical series (65 reference issues + 2 additional visual witnesses `SP-1-01` and `OS-2-02`), cross-checked against Çimen, Alanka & Değirmenci (2022, DOI `10.29228/kesit.57266`) and Yılmaz (2021).
- `id`: Canonical issue join key (e.g., `SH-1-67`, `F-1-57`, `S-1-62`, `SY-1-01`..`04`, `SP-1-02`/`06`/`08`).
- `title`, `series`, `year` (publication year number *sene*, not calendar year), `number`, `date` (Gregorian ISO or blank if unresolved).
- `status`: `PDF var` (50), `Bulunamadı` (15 unlocated *Film* issues), or `Ek görsel` (2). A PDF match does not establish physical completeness or full transcription.
- `reference`, `files` (internal `D`/`J` scan index codes), `locator`, `date_basis`, `note`, `context_count`, `lexicon_ids` (explicit OCV links only).

### 2.5 `OCV_Issue_Links.csv` (25 rows)
Provisional cross-issue source-line crosswalk linking 4 core pilot issues (`SH-1-67`, `F-1-57`, `SY-1-03`, `SM-1-01`) to OCV lexical IDs (`OCV-0004`–`OCV-0215`, including *Ferah 57* gendered audience addresses `beg efendilere` [`OCV-0017`] and `ḫânım efendilere maḫṣûṣ` [`OCV-0018`]).
- `issue_id`, `periodical`, `issue_no`, `source`, `location` (PDF & line locator), `observed_form`, `ocv_id`, `lexicon_form`, `review`.

---

## 3. Multi-Venue Programme Sample (`data/samples/`)

### 3.1 `sinema_rehberi_1924_programmes.csv` (138 rows)
- `programme_row_id`, `periodical_id` (`OCP-PER-08`), `issue_id` (`SR-1-14`..`SR-1-20`), `issue_number`, `date_iso`, `date_print`.
- `cover_section` (`Sinemalar` vs. `Tiyatrolar (Cinema Night)`).
- `venue_id` (foreign key to `istanbul_venues_master.csv`), `venue_name_printed`, `district_approx`.
- `programme_text_tr`, `stated_parts_or_format`.
- `claim_type` (always `reported_programme`), `actual_screening_verified` (always `false`), `uncertain_reading` (`true`/`false`), `source_note`.
- `source_institution` (`Millî Kütüphane`), `source_call_number` (`1974 SB 284`), `source_scan_file`, `review_status` (`pending`).

---

## 4. Macro Archival Catalogs (`data/archives/`)

### 4.1 `gallica_francophone_press_1896_1928.csv` (552 rows)
- `record_id` (`OCP-GAL-0001`–`0552`), `category_code`, `category_label_tr`, `date`, `title`, `creator`, `document_type`, `subject`, `gallica_ark_url`, `iiif_thumbnail_url`, `iiif_highres_url`, `folio`, `note`, `source_archive`, `rights_note`, `visually_verified`, `review_status`.

### 4.2 `la_turquie_1908_1911.csv` (90 rows)
- `record_id` (`OCP-LT-001`–`090`), `visually_verified` (`true` for 18 verified clippings, `false` for 72 OCR hits), `date`, `gallica_ark_id`, `folio`, `venue_or_subject`, `topic_tr`, `gallica_page_url`, `iiif_thumbnail_url`, `iiif_highres_url`, `excerpt_or_ocr_quote`, `periodical_ark` (`cb32882325b`), `source_archive`, `claim_type`, `review_status`.

### 4.3 `state_archives_boa_bca_1896_1928.csv` (1,125 rows)
- `record_id` (`OCP-ARC-0001`–`1125`), `archive_code` (`BOA` or `BCA`), `geographic_scope_tr`, `geographic_scope_en`, `gregorian_year_est`, `original_date`, `calendar_type` (`Hicri`, `Rumi`, `Miladi`), `fonds`, `box_kutu`, `folder_gomlek`, `item_sira`, `catalog_abstract_tr`, `matched_queries`, `source_archive`, `claim_type` (`archival_catalog_abstract`), `full_document_inspected` (`false`), `review_status` (`pending`).
