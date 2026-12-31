# Open Archival Discovery Agent Protocol: Turkish State Archives (BOA & BCA) Multi-Calendar Sweep (1896–1928)

**Protocol ID:** `OCP-AGENT-BOABCA-v1.0`  
**Scope:** Presidency of the Republic of Turkey, Directorate of State Archives (`katalog.devletarsivleri.gov.tr`) — Ottoman Archives (BOA) & Republican Archives (BCA), 1896–1928.  
**License:** MIT (protocol) · Archival abstracts remain governed by the Directorate of State Archives.

---

## 1. Human-in-the-Loop Access & Ethics Rule
- Never automate authentication, bypass e-Devlet login, or defeat CAPTCHA / session checks.
- The human researcher logs into `katalog.devletarsivleri.gov.tr` in their own browser session; the agent operates strictly within that authenticated session with polite delays between queries.
- Never redistribute full institutional dossier scans; store only **catalog abstracts and archival locators** (`fon / kutu / gomlek / sira`) explicitly tagged `claim_type=archival_catalog_abstract` and `full_document_inspected=false`.

---

## 2. Mandatory Three-Calendar Window (1896–1928)
State archive dates span three overlapping calendar systems. Always verify which calendar filter is active and cover all three ranges:
- **Gregorian (Miladi):** `1896–1928`
- **Hijri (Hicri):** `1313–1347`
- **Rumi (Mali):** `1311–1344`

Record the raw `original_date`, `calendar_type` (`Hicri`, `Rumi`, `Miladi`), and estimated `gregorian_year_est` separately; never overwrite the original archival date string.

---

## 3. Systematic Fonds & Lexicon Traversal
Query both general keyword sweeps and targeted fonds checks to catch regulatory, tax, fire/electrical, censorship, and public-order files:
- **Ottoman Archives (BOA):**
  - **Dahiliye (`DH.`):** `DH.MKT`, `DH.İD`, `DH.EUM` (and sub-fonds `MEM`, `KLU`, `MH`, `5.Şb`, `6.Şb`, `VRK`), `DH.KMS`, `DH.TMIK`, `DH.SYS`, `DH.İ.UM`
  - **Zaptiye (`ZB.`):** Pre-1909 police reports, screening permits, safety
  - **Yıldız (`Y.`):** `Y.PRK`, `Y.MTV`, `Y.EE`, `Y.A.HUS` (court screenings, surveillance)
  - **Hariciye (`HR.`), Maarif (`MF.`), Bab-ı Âli (`BEO`), İrade (`İ.`), Hazine-i Hassa (`HH.İ`)**
- **Republican Archives (BCA, 1923–1928):** `030.10` (Muamelat), `030.18.01` (Bakanlar Kurulu Kararları), `030.01`
- **Lexicon Axes:**
  - *Cinema/Spectacle:* `sinema`, `sinematograf`, `sinemahane`, `biyograf`, `biyoskop`, `film`, `şerit`, `projeksiyon`, `fener-i hayal`, `temaşa`, `tiyatro`, `varyete`, `kafe-şantan`, `baloz`, `eğlence`, `afiş`
  - *Districts & Venues:* `İstanbul`, `Dersaadet`, `Beyoğlu`, `Pera`, `Cadde-i Kebir`, `Tepebaşı`, `Taksim`, `Şehzadebaşı`, `Direklerarası`, `Kadıköy`, `Makriköy`, `Büyükada`, `Sponeck`, `Weinberg`, `Pathé`, `Majik`, `Elhamra`, `Melek`, `Apollon`, `Halep Çarşısı`, `Osmanbey`, `Darülaceze`, `Müdafaa-i Milliye`, `Merkez Ordu Sinema Dairesi`

---

## 4. Deduplication & Geographic Scoping
1. Deduplicate strictly on `(archive_code, fonds, box_kutu, folder_gomlek, item_sira)` while concatenating `matched_queries`.
2. Separate `Istanbul / Central Administration` from `Provincial / External` and `Unspecified / General` so provincial Ottoman cinema files remain discoverable without distorting Istanbul venue counts.
3. Retain `review_status=pending` and `full_document_inspected=false` until a historian inspects the original Ottoman/Republican document image.
