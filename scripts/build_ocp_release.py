#!/usr/bin/env python3
"""
Build script for Ottoman Cinema Press (OCP) v1.0 Release Package.
Produces all structured datasets under ottoman-cinema-press-release/data/
without modifying any source files and without redistributing institutional PDFs.
"""

import csv
import hashlib
import json
import os
import re
import shutil
import unicodedata
from pathlib import Path

WS = Path("/Users/ayhauy/Documents/ottoman cinema press")
SRC_OCP = Path("/Users/ayhauy/.gemini/antigravity/brain/213eb803-4892-4698-bc72-49b2885308e6/scratch/ocp_sh67")
SRC_PERIODICALS = Path("/Users/ayhauy/Documents/osmanlı sinema sürelileri")
REL = WS / "ottoman-cinema-press-release"
DATA = REL / "data"

for sub in [
    DATA / "pilot_edition_sh67",
    DATA / "corpus",
    DATA / "samples",
    DATA / "archives",
    REL / "docs",
    REL / "scripts",
]:
    sub.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ============================================================================
# 1. PILOT CRITICAL EDITION SH-1-67 (VERBATIM COPY + EN-GLOSSED AUDIT SUMMARIES)
# ============================================================================
PILOT_FILES = [
    "edition.json",
    "pages.csv",
    "blocks.csv",
    "programme.csv",
    "prices.csv",
    "entities.csv",
    "contexts.csv",
    "prior_candidates.csv",
    "prior_review.csv",
    "README.txt",
]

pilot_out = DATA / "pilot_edition_sh67"
for fn in PILOT_FILES:
    src = SRC_OCP / fn
    dst = pilot_out / fn
    shutil.copy2(src, dst)
    assert sha256_file(src) == sha256_file(dst), f"Integrity mismatch for {fn}"

# Build English-glossed OCV <-> HoMER alignment table (derived from prior_candidates.csv)
DECISION_EN = {
    "Üst kavram": "Broader",
    "Bağlama bağlı": "Contextual",
    "Geri çek": "Withdraw",
    "Yerel kayıt": "Local record",
    "Yerel rol": "Local role",
    "Özel ad": "Proper name",
    "Koru": "Keep",
}

STATUS_EN = {
    "Sözlük dayanağı": "Dictionary-attested",
    "Bileşen analizi": "Morphological component analysis",
    "İkinci kontrol": "Needs secondary verification",
    "Kısmi": "Partial etymological coverage",
    "Kaynak aranıyor": "Lexicographic source pending",
    "Özel ad": "Proper name / authority candidate",
}

ocv_rows = []
with open(pilot_out / "prior_candidates.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        ocv_rows.append({
            "ocv_id": row["id"],
            "attested_form_translit": row["bicim"],
            "ottoman_script": row["script"],
            "modern_turkish": row["modern"] or row["tr_hint"],
            "english_gloss": row["english"],
            "corpus_sigla": row["kayit"],
            "linked_ocp_ids": row["ocp"],
            "etymology_status_en": STATUS_EN.get(row["durum"], row["durum"]),
            "etymology_note_tr": row["inceleme"],
            "prior_homer_proposal": row["eski_homer"],
            "homer_defined_in_vocab": "yes" if row["tanimli"] == "evet" else ("no" if row["tanimli"] == "hayır" else ""),
            "alignment_decision_tr": row["karar"],
            "alignment_decision_en": DECISION_EN.get(row["karar"], row["karar"]),
            "audited_homer_concept": row["incelenen"],
            "homer_uri": row["uri"],
            "rationale_tr": row["gerekce"],
            "page_links": row["page_links"],
            "review_status": "pending",
        })

with open(pilot_out / "ocv_homer_alignment.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ocv_rows[0].keys()))
    w.writeheader()
    w.writerows(ocv_rows)

# Build English-glossed OCP Epistemic AI-Audit table (derived from prior_review.csv)
OCP_DECISION_EN = {
    "Koru": "Keep",
    "Düzelt": "Correct",
    "Sınırla": "Scope",
    "Geri çek": "Withdraw",
}

OCP_NOTES_EN = {
    "OCP-001": "Hallucinated location 'Bahçekapı' rejected: opening praise reads 'Pâyitahtımızda, sevgili İstanbulumuzda'. Actual Bâbıâli Caddesi / opposite Sabah Matbaası address appears separately on PDF p. 2 (block B01).",
    "OCP-002": "Keep as editorial appraisal: 'millî bir temâşâhâne' is the writer's evaluative characterization of Ali Efendi Cinema, not an objective institutional taxonomy.",
    "OCP-003": "Keep as reported screening: writer reports weekly Great War newsreels and early-filling hall, but provides no measurable attendance figure or independent verification.",
    "OCP-004": "Keep strictly as promised future screening: lower notice announces reels will arrive and premiere soon; 9 December 1914 is the announcement date, not a verified screening date.",
    "OCP-005": "Scope as competition rhetoric: claim of 'surpassing all cinemas' belongs to editorial praise; do not emit measured market-competition edges between venues.",
    "OCP-006": "Keep as reported filming attribution: camera operator Ali Fuad Bey is named across two events without disaggregating who shot which sequence.",
    "OCP-007": "Keep as reported filming attribution: Monsieur Mordo (variant Murdo in Odabaşı 2018, p. 101) co-named; do not prematurely merge into a single authority record.",
    "OCP-008": "Scope as co-mention: joint naming via 'ile' (with) is derived from OCP-006/007 and does not constitute independent third-party testimony of division of labor.",
    "OCP-009": "Scope as editorial praise/promotion: 'Âferin' praises the hall; later block A05 reassessment notes 'bize iştirâk' means joining the praise, not explicit subscription or paid advertising.",
    "OCP-010": "Keep as periodical office address: Bâb-ı Âlî Caddesi on upper-left masthead belongs to the newspaper office; keep distinct from the cinema venue address on PDF p. 2.",
    "OCP-011": "Keep as masthead role: M. Kemal named proprietor and director ('ṣâḥib ve müdîri'); open separate role fields and do not expand the initial 'M.' without external evidence.",
    "OCP-012": "Correct OCR/LLM misreading: model hallucinated 'Vodayna (?)' for destination lab; visual inspection confirms 'Budapeşte' (Budapest) for developing plural reels; completion/return remains unverified.",
    "OCP-013": "Correct lexical misreading: model read 'şerîti' (reel) and inferred commissioning; visual check confirms 'şerîki' (partner), indicating Ali Fuad Bey's partnership with Ali Efendi Cinema, not commissioning.",
    "OCP-014": "Scope event location: refers specifically to demonstrations organized in the Fatih Mosque courtyard; do not generalize to all ceremonies of the Jihad declaration.",
    "OCP-015": "Scope approximate location: preserve 'Ayastefanos civârında' (near Ayastefanos / San Stefano); do not assign spurious pinpoint coordinates to the monument.",
}

OCP_CAT_EN = {
    "Yer": "Place (corrected)",
    "Niteleme": "Editorial appraisal",
    "Bildirilen gösterim": "Reported screening",
    "Gelecek gösterim": "Promised screening",
    "Rekabet söylemi": "Competition rhetoric",
    "Çekim atfı": "Filming attribution",
    "Birlikte anılma": "Co-mention",
    "Tanıtım": "Editorial promotion",
    "Yayın adresi": "Periodical office address",
    "Künye": "Masthead role",
    "İşlem için gönderim": "Laboratory dispatch",
    "Ortaklık": "Business partnership",
    "Çekime konu olay": "Filmed event",
    "Yaklaşık yer": "Approximate location",
}

ocp_en_rows = []
with open(pilot_out / "prior_review.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        oid = row["id"]
        ocp_en_rows.append({
            "ocp_id": oid,
            "periodical": row["periodical"],
            "issue_id": "SH-1-67",
            "pdf_page": row["pdf_page"],
            "zone_tr": row["zone_tr"],
            "model_subject": row["subject"],
            "model_predicate": row["predicate"],
            "model_object": row["object"],
            "model_confidence": row["model_confidence"],
            "model_proposed_type": row["proposed_type"],
            "audit_decision_tr": row["decision"],
            "audit_decision_en": OCP_DECISION_EN.get(row["decision"], row["decision"]),
            "audited_category_en": OCP_CAT_EN.get(row["proposed_category_tr"], row["proposed_category_tr"]),
            "audit_rationale_en": OCP_NOTES_EN.get(oid, ""),
            "audit_rationale_tr": row["review_note_tr"],
            "ai_visual_audit_batch": row["review"],
            "human_review": row["human_review"],
        })

with open(pilot_out / "ocp_epistemic_audit_en.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ocp_en_rows[0].keys()))
    w.writeheader()
    w.writerows(ocp_en_rows)

print(f"Pilot SH-1-67 built: {len(PILOT_FILES)} verbatim files + 2 EN-glossed summaries.")


# ============================================================================
# 2. PERIODICALS CORPUS INVENTORY (periodicals.csv + issues.csv)
# ============================================================================
PERIODICALS = [
    {
        "periodical_id": "OCP-PER-01",
        "title_ottoman_tr": "Türk Sineması",
        "title_french_alt": "Cinéma-Turc",
        "year_start": 1914,
        "year_end": 1914,
        "first_known_issue_date": "1914-05-07",
        "frequency_stated": "Twice weekly (Mon & Thu)",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul (Sirkeci, Tramvay Caddesi)",
        "associated_venue_or_org": "Türk Sineması (adjacent to Alemdar Oteli, Sirkeci)",
        "editor_or_proprietor": "R. (Raif) Mehmet (concessionaire/director)",
        "holding_institutions": "Private collections / bibliography (Odabaşı 2019)",
        "call_numbers": "Unassigned (see Odabaşı 2019, Juhis 2(2): 317-350)",
        "known_surviving_issues_lit": "Nos. 1, 3, 4 (May 1914; note Yılmaz 2021 table typo '1919' for Rumi 1330)",
        "local_availability_status": "missing_in_local_collection",
        "local_file_count": 0,
        "local_unique_issue_count": 0,
        "pilot_critical_edition": "no",
        "secondary_refs": "Odabaşı (2019) Juhis 2(2):317-350; Yılmaz (2021) TALİD 19(37):314,316",
        "epistemic_notes": "Earliest surviving Turkish cinema periodical in the Ottoman Empire (concession 3 May 1914, No. 1 dated 24 Nisan 1330 / 7 May 1914). Distinct from 1927 Musavver Türk Sineması / Le Ciné-Turc.",
        "review_status": "verified_via_literature",
    },
    {
        "periodical_id": "OCP-PER-02",
        "title_ottoman_tr": "Sinematograf Ceridesi",
        "title_french_alt": "",
        "year_start": 1914,
        "year_end": 1914,
        "first_known_issue_date": "1914-05-07",
        "frequency_stated": "Unknown (concession attested)",
        "languages": "Ottoman Turkish (presumed)",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul",
        "associated_venue_or_org": "",
        "editor_or_proprietor": "Mesrob Efendi (concessionaire); Süleyman Tevfik [Özzorluoğlu] (responsible director)",
        "holding_institutions": "No surviving copy located",
        "call_numbers": "Archival concession record only (Odabaşı 2019)",
        "known_surviving_issues_lit": "None located to date",
        "local_availability_status": "missing_in_local_collection",
        "local_file_count": 0,
        "local_unique_issue_count": 0,
        "pilot_critical_edition": "no",
        "secondary_refs": "Odabaşı (2019) Juhis 2(2):317; Yılmaz (2021) TALİD 19(37):308,316",
        "epistemic_notes": "Concession granted 7 May 1914, but actual publication and survival remain unverified.",
        "review_status": "verified_via_literature",
    },
    {
        "periodical_id": "OCP-PER-03",
        "title_ottoman_tr": "Sinema Haberleri",
        "title_french_alt": "",
        "year_start": 1914,
        "year_end": 1914,
        "first_known_issue_date": "1914-07-15",
        "frequency_stated": "Three times weekly (5 para)",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Bâb-ı Âlî Caddesi)",
        "associated_venue_or_org": "Ali Efendi Sineması (Bâb-ı Âlî Caddesi, opposite Sabah Matbaası)",
        "editor_or_proprietor": "M. Kemâl (mastheads); identified as M. Kemal [Seden] in secondary literature",
        "holding_institutions": "Private research copy (D173)",
        "call_numbers": "D173 (private research copy)",
        "known_surviving_issues_lit": "Year 1 No. 67 (26 Teşrîn-i sânî 1330 / 9 Dec 1914)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 1,
        "local_unique_issue_count": 1,
        "pilot_critical_edition": "yes (SH-1-67)",
        "secondary_refs": "Odabaşı (2018) Müteferrika 53:99-104; Yılmaz (2021) TALİD 19(37):317",
        "epistemic_notes": "Anchor issue for OCP v1.0 pilot critical edition (SH-1-67). Contains primary testimony on Ayastefanos Russian monument demolition filming and Budapest lab dispatch.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-04",
        "title_ottoman_tr": "Sinema",
        "title_french_alt": "",
        "year_start": 1914,
        "year_end": 1915,
        "first_known_issue_date": "1914-07-15",
        "frequency_stated": "Three times weekly (10 para)",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Cağaloğlu)",
        "associated_venue_or_org": "Şehzadebaşı Müdafaa-i Milliye Cemiyeti Sineması",
        "editor_or_proprietor": "A. [Ayn] Cemil (responsible director)",
        "holding_institutions": "Millî Kütüphane (National Library of Turkey)",
        "call_numbers": "1974 SA 189",
        "known_surviving_issues_lit": "No. 32 (27 Nov 1914?, fragment); No. 62 (23 Kânûn-ı sânî 1330 / 5 Feb 1915)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 4,
        "local_unique_issue_count": 1,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Odabaşı (2018); Yılmaz (2021) TALİD 19(37):314,317",
        "epistemic_notes": "Local scan folder 1974 SA 189 holds 4 single-page PDFs of Year 1 No. 62 (5 Feb 1915).",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-05",
        "title_ottoman_tr": "Ferah",
        "title_french_alt": "Spacious",
        "year_start": 1914,
        "year_end": 1915,
        "first_known_issue_date": "1914",
        "frequency_stated": "Three times weekly (5 kuruş)",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Bâb-ı Âlî Caddesi, Sancakyan Matbaası)",
        "associated_venue_or_org": "Ferah Tiyatrosu (Şehzadebaşı)",
        "editor_or_proprietor": "Kevakibizade Selahaddin Bey (owner); İbrahim Halit (responsible director)",
        "holding_institutions": "Millî Kütüphane / institutional copy",
        "call_numbers": "F57 (local research siglum)",
        "known_surviving_issues_lit": "Year 1 No. 57 (29 Kânûn-ı sânî 1330 / 11 Feb 1915)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 1,
        "local_unique_issue_count": 1,
        "pilot_critical_edition": "planned (F57 partial OCV)",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):314,317",
        "epistemic_notes": "Long believed to be the earliest Ottoman cinema periodical prior to discovery of Sinema and Türk Sineması (1914). Cross-referenced in OCV candidates under siglum F57.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-06",
        "title_ottoman_tr": "Sinema Postası",
        "title_french_alt": "Le Courrier du Cinéma",
        "year_start": 1923,
        "year_end": 1924,
        "first_known_issue_date": "1923-12-08",
        "frequency_stated": "Weekly (10 kuruş; 8 pp. Ottoman + 8 pp. French)",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul (Ebüssuud Caddesi, Karabet Matbaası / Imp. Kéchichian Fils)",
        "associated_venue_or_org": "Independent illustrated cinema weekly",
        "editor_or_proprietor": "Hikmet Nâzım (proprietor); Vedat Örfî [Bengü] (editor-in-chief)",
        "holding_institutions": "Millî Kütüphane; İBB Atatürk Kitaplığı",
        "call_numbers": "1974 SB 249 (MK); 01920 / 1920A / No. 10.438/14 (İBB AK)",
        "known_surviving_issues_lit": "Nos. 2 (Dec 1923), 6 (17 Jan 1924), 8 (21 Feb 1924)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 20,
        "local_unique_issue_count": 3,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):314,317-318",
        "epistemic_notes": "Local collection resolves previously untitled files: Untitled-2.pdf (== Untitled-3.pdf duplicate) = No. 2 (19 Dec 1923); 6. sayı.pdf & 1974 SB 249 = No. 6 (17 Jan 1924); 01920/1920A = bilingual No. 8.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-07",
        "title_ottoman_tr": "Sinema Mecmuası",
        "title_french_alt": "",
        "year_start": 1924,
        "year_end": 1924,
        "first_known_issue_date": "1924",
        "frequency_stated": "Weekly (literature)",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul",
        "associated_venue_or_org": "Possible continuation of Sinema Postası (literature)",
        "editor_or_proprietor": "Hikmet Nâzım (owner); Vedat Örfî [Bengü] (editor-in-chief, per Evren 1993)",
        "holding_institutions": "Unlocated / bibliography only",
        "call_numbers": "Unassigned",
        "known_surviving_issues_lit": "No issue fully catalogued in local holdings",
        "local_availability_status": "missing_in_local_collection",
        "local_file_count": 0,
        "local_unique_issue_count": 0,
        "pilot_critical_edition": "no",
        "secondary_refs": "Evren (1993); Özuyar (2008):21; Yılmaz (2021) TALİD 19(37):314,318",
        "epistemic_notes": "Note archival discrepancy: a typewriter title card photographed in local WhatsApp images labels a 1915 periodical 'Sinema Mecmuası 1915' (likely referring to 1914-1915 Sinema), whereas Evren/Yılmaz date Sinema Mecmuası to 1924. Kept distinct pending primary inspection.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-08",
        "title_ottoman_tr": "Sinema Rehberi",
        "title_french_alt": "",
        "year_start": 1924,
        "year_end": 1924,
        "first_known_issue_date": "1924-04-19",
        "frequency_stated": "Daily during Ramadan (1 kuruş; 'Ramazan-ı Şerîfe Mahsus Gazete')",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Bâb-ı Âlî Caddesi, above Maarif Kütüphanesi)",
        "associated_venue_or_org": "City-wide daily Istanbul cinema & theater programme guide",
        "editor_or_proprietor": "Cemal Nadir (responsible director, per literature)",
        "holding_institutions": "Millî Kütüphane (acquired via Ozan Sağdıç, 1974)",
        "call_numbers": "1974 SB 284",
        "known_surviving_issues_lit": "Year 1 Nos. 14, 15, 16, 17, 18, 20 (19-25 April 1924; No. 19 missing)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 50,
        "local_unique_issue_count": 6,
        "pilot_critical_edition": "sample_programmes (data/samples/sinema_rehberi_1924_programmes.csv)",
        "secondary_refs": "Özuyar (2013); Yılmaz (2021) TALİD 19(37):314,318",
        "epistemic_notes": "Front covers of all 6 surviving issues systematically list daily programmes for 22 dedicated cinemas plus Kadıköy Mısırlıoğlu Halk Tiyatrosu (screening films) and 5-7 theaters. Transcribed into OCP v1.0 sample dataset.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-09",
        "title_ottoman_tr": "Sinema Yıldızı",
        "title_french_alt": "",
        "year_start": 1924,
        "year_end": 1924,
        "first_known_issue_date": "1924-06-12",
        "frequency_stated": "Weekly (5-10 kuruş)",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul (Âmedî Matbaası)",
        "associated_venue_or_org": "Independent illustrated cinema weekly",
        "editor_or_proprietor": "Mehmet Rauf (director)",
        "holding_institutions": "Millî Kütüphane; private/archive copies",
        "call_numbers": "1974 SB 279 (MK)",
        "known_surviving_issues_lit": "Nos. 1 (June 1924), 2, 3, 4 (31 July 1924)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 12,
        "local_unique_issue_count": 3,
        "pilot_critical_edition": "planned (SY18 partial OCV)",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):314,318-319",
        "epistemic_notes": "Cover of Untitled.pdf (identified as Year 1 No. 1) prints 20 Haziran 1340 (20 June 1924) and 10 kuruş, diverging from Yılmaz 2021 (12 June 1924, 5 kuruş) — preserved as open bibliographic check. Also referenced in OCV under siglum SY18.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-10",
        "title_ottoman_tr": "Opera-Sine",
        "title_french_alt": "Opera-Ciné",
        "year_start": 1924,
        "year_end": 1925,
        "first_known_issue_date": "1924-11-04",
        "frequency_stated": "Weekly (7.5 kuruş)",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul (Beyoğlu Opera Sineması / Galata Havyar Han 73)",
        "associated_venue_or_org": "Opera Sineması (Beyoğlu)",
        "editor_or_proprietor": "Osman Mazhar Bey (owner/director); Vedat Örfî [Bengü] (editor-in-chief)",
        "holding_institutions": "Millî Kütüphane",
        "call_numbers": "1962 SB 246",
        "known_surviving_issues_lit": "Year 1 Nos. 3, 6; Year 2 Nos. 1, 3, 6 (1924-1925)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 25,
        "local_unique_issue_count": 3,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):314,319",
        "epistemic_notes": "Local folder 1962 SB 246 contains 25 single-page PDFs covering Year 1 Nos. 3 & 6 and Year 2 No. 1.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-11",
        "title_ottoman_tr": "Müdhike",
        "title_french_alt": "",
        "year_start": 1924,
        "year_end": 1925,
        "first_known_issue_date": "1924-12-17",
        "frequency_stated": "Weekly (5 kuruş; 'Roman, Tiyatro ve Sinema Mecmuası')",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Yerebatan, Âmedî Matbaası)",
        "associated_venue_or_org": "Independent fiction, theater, and cinema magazine",
        "editor_or_proprietor": "Âmedî Matbaası (publisher)",
        "holding_institutions": "Hakkı Tarık Us Koleksiyonu (Beyazıt Devlet Kütüphanesi)",
        "call_numbers": "HTU Collection (Untitled-4.pdf + photo set)",
        "known_surviving_issues_lit": "Year 1 Nos. 1 (17 Dec 1924), 2 (24 Dec 1924), 3 (1 Jan 1925)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 13,
        "local_unique_issue_count": 2,
        "pilot_critical_edition": "no",
        "secondary_refs": "Yılmaz (2021) TALİD 19(37):314,319",
        "epistemic_notes": "Resolved Untitled-4.pdf as Year 1 No. 1 (17 Dec 1924, featuring Bağdad Hırsızı cinema story) and WhatsApp folder 15.40.34 as Year 1 No. 2 (24 Dec 1924; contains 3 exact duplicate JPEGs).",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-12",
        "title_ottoman_tr": "İstikbalin Hayali",
        "title_french_alt": "",
        "year_start": 1924,
        "year_end": 1926,
        "first_known_issue_date": "undated (c. 1924-1926)",
        "frequency_stated": "Serialized cinema-novel issues ('Hissî Sinema Romanı')",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul",
        "associated_venue_or_org": "Serialized cinema-novel publication",
        "editor_or_proprietor": "Pending title-page verification",
        "holding_institutions": "Millî Kütüphane (Feridun Fazıl Tülbentçi Collection)",
        "call_numbers": "1962 SA 117",
        "known_surviving_issues_lit": "Vol. 1 Nos. 1-3 (local scans)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 27,
        "local_unique_issue_count": 3,
        "pilot_critical_edition": "no",
        "secondary_refs": "Millî Kütüphane catalogue 1962 SA 117",
        "epistemic_notes": "Exact publication year unverified on inspected cover pages; dated provisionally to mid-1920s pending full colophon review.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-13",
        "title_ottoman_tr": "Film Mecmuası",
        "title_french_alt": "Le Film",
        "year_start": 1925,
        "year_end": 1928,
        "first_known_issue_date": "1925-12-20",
        "frequency_stated": "Weekly (5-10 kuruş)",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul (Şehzadebaşı Millî Sinema -> Beyoğlu Alkazar Sineması 2nd fl.)",
        "associated_venue_or_org": "Independent bilingual trade & fan magazine",
        "editor_or_proprietor": "E. Kemal (owner/responsible director); Ekrem Reşit (editor-in-chief)",
        "holding_institutions": "İBB Atatürk Kitaplığı",
        "call_numbers": "00590 (Ottoman) / 0590A (French)",
        "known_surviving_issues_lit": "20+ issues across 1925-1928 (3 series/years)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 12,
        "local_unique_issue_count": 6,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):315,319-320",
        "epistemic_notes": "Bilingual paired PDFs in İBB Atatürk Kitaplığı digital archive: 00590_* (Ottoman Turkish half) + 0590A_* (French Le Film half).",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-14",
        "title_ottoman_tr": "Sinema Mihveri",
        "title_french_alt": "",
        "year_start": 1926,
        "year_end": 1926,
        "first_known_issue_date": "1926-03-11",
        "frequency_stated": "Weekly (Thursdays; 10 kuruş)",
        "languages": "Ottoman Turkish",
        "scripts": "Arabic (Ottoman)",
        "place_of_publication": "Istanbul (Cağaloğlu Yokuşu 7, Metanet Matbaası)",
        "associated_venue_or_org": "Independent cinema & theater weekly",
        "editor_or_proprietor": "Cevat Rıza (owner); Necip Diri (responsible director)",
        "holding_institutions": "Archive photographic set (local folder)",
        "call_numbers": "SM1 (local research siglum)",
        "known_surviving_issues_lit": "Year 1 No. 1 (11 March 1926)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 14,
        "local_unique_issue_count": 1,
        "pilot_critical_edition": "planned (SM1 partial OCV)",
        "secondary_refs": "Yılmaz (2021) TALİD 19(37):315,320",
        "epistemic_notes": "Identified from WhatsApp folder 15.34.10 16 (cover: Mme Sandra Milovanoff, 11 Mart 1926, 10 kuruş). Cross-referenced in OCV under siglum SM1.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-15",
        "title_ottoman_tr": "Artistik-Sine",
        "title_french_alt": "Artistic-Ciné",
        "year_start": 1926,
        "year_end": 1928,
        "first_known_issue_date": "1926-11-04",
        "frequency_stated": "Weekly (Thursdays; 'Haftalık Şark ve Balkan Sinema Mecmuası')",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul",
        "associated_venue_or_org": "Regional Near Eastern & Balkan cinema weekly",
        "editor_or_proprietor": "Pierre Sanyan (director/owner); Leon Antonyan (resp. dir.); Antoine Paul (editor-in-chief); Ragıp Rıfkı (translator)",
        "holding_institutions": "İBB Atatürk Kitaplığı; Millî Kütüphane / institutional PDFs",
        "call_numbers": "01530 / 1530A (İBB AK); numbered issue PDFs",
        "known_surviving_issues_lit": "19+ issues across Year 1-2 (Nov 1926 - March 1928)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 20,
        "local_unique_issue_count": 18,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):315,320-321",
        "epistemic_notes": "Includes bilingual paired İBB scans 01530_00026_1928M0321 & 1530A_00026_1928M0321 (Year 2 No. 26, 21 March 1928) plus 17 issue PDFs and 1 WhatsApp cover photo of No. 8.",
        "review_status": "pending",
    },
    {
        "periodical_id": "OCP-PER-16",
        "title_ottoman_tr": "Musavver Türk Sineması",
        "title_french_alt": "Le Ciné-Turc",
        "year_start": 1927,
        "year_end": 1928,
        "first_known_issue_date": "1927-05-05",
        "frequency_stated": "Weekly / periodic bilingual illustrated magazine",
        "languages": "Ottoman Turkish; French",
        "scripts": "Arabic (Ottoman); Latin",
        "place_of_publication": "Istanbul",
        "associated_venue_or_org": "Independent illustrated bilingual cinema magazine",
        "editor_or_proprietor": "Pending full colophon transcription",
        "holding_institutions": "Institutional digital copies (local folder)",
        "call_numbers": "Local research scans (Year 1 Nos. 1, 3, 8)",
        "known_surviving_issues_lit": "Year 1 Nos. 1, 3, 8 (1927); Year 2 Nos. 5, 26, 27 (1928)",
        "local_availability_status": "present_in_local_collection",
        "local_file_count": 3,
        "local_unique_issue_count": 3,
        "pilot_critical_edition": "no",
        "secondary_refs": "Özuyar (2008); Yılmaz (2021) TALİD 19(37):308,315",
        "epistemic_notes": "Distinct from the 1914 Türk Sineması / Cinéma-Turc newspaper.",
        "review_status": "pending",
    },
]

# Scan SRC_PERIODICALS to build issues.csv with SHA-256 and exact duplicate tracking
def classify_local_file(rel_path: str):
    """Return (record_type, periodical_id, title_resolved, issue_label, date_resolved, language_part, institution, call_number, note)."""
    p = unicodedata.normalize("NFC", rel_path.replace("\\", "/"))
    fn = os.path.basename(p)
    parts = p.split("/")
    top = parts[0] if len(parts) > 1 else ""
    low = fn.lower()

    if "z 1002" in top.lower():
        return ("reference_literature", "", "Secondary Literature / Project Reference", "", "", "", "Local research folder", "z 1002", "Excluded from periodical issue counts; secondary literature or grant documentation.")

    if top == "1962 SA 117" or fn.startswith("1962 SA 117"):
        m_v = re.search(r"(\d+)\.\s*Cilt-(\d+)\.\s*Say[ıi]", fn, re.I)
        iss = f"Vol. {m_v.group(1)} No. {m_v.group(2)} (page scan)" if m_v else "Vol. 1 Nos. 1-3 (page scan)"
        return ("periodical_page_scan", "OCP-PER-12", "İstikbalin Hayali", iss, "c. 1924-1926", "Ottoman Turkish", "Millî Kütüphane (Feridun Fazıl Tülbentçi)", "1962 SA 117", "Single-page institutional scan.")
    if top == "1962 SB 246" or fn.startswith("1962 SB 246"):
        m_y = re.search(r"246-([^-]+)-(\d+)\.\s*Say[ıi]", fn, re.I)
        iss = f"{m_y.group(1)} No. {m_y.group(2)} (page scan)" if m_y else "Year 1 Nos. 3 & 6; Year 2 No. 1 (page scan)"
        return ("periodical_page_scan", "OCP-PER-10", "Opera-Sine / Opera-Ciné", iss, "1924-1925", "Ottoman Turkish / French", "Millî Kütüphane", "1962 SB 246", "Single-page institutional scan.")
    if top == "1974 SA 189" or fn.startswith("1974 SA 189"):
        return ("periodical_page_scan", "OCP-PER-04", "Sinema", "Year 1 No. 62 (page scan)", "1915-02-05", "Ottoman Turkish", "Millî Kütüphane", "1974 SA 189", "Single-page institutional scan of No. 62 (23 Kânûn-ı sânî 1330).")
    if top == "1974 SB 249" or fn.startswith("1974 SB 249"):
        return ("periodical_page_scan", "OCP-PER-06", "Sinema Postası / Le Courrier du Cinéma", "Year 1 No. 6 (page scan)", "1924-01-17", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 249", "Single-page institutional scan of No. 6.")
    if top == "1974 SB 279" or fn.startswith("1974 SB 279"):
        return ("periodical_page_scan", "OCP-PER-09", "Sinema Yıldızı", "Year 1 No. 1 (page scan)", "1924-06", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 279", "Single-page institutional scan of No. 1.")
    if top == "1974 SB 284" or fn.startswith("1974 SB 284"):
        m = re.search(r"[-_](\d+)\.pdf$", fn, re.I)
        idx = int(m.group(1)) if m else 0
        if 1 <= idx <= 8:
            iss, dt = "Year 1 No. 14", "1924-04-19"
        elif 9 <= idx <= 16:
            iss, dt = "Year 1 No. 15", "1924-04-20"
        elif 17 <= idx <= 24:
            iss, dt = "Year 1 No. 16", "1924-04-21"
        elif 25 <= idx <= 32:
            iss, dt = "Year 1 No. 17", "1924-04-22"
        elif 33 <= idx <= 40:
            iss, dt = "Year 1 No. 18", "1924-04-23"
        elif 41 <= idx <= 50:
            iss, dt = "Year 1 No. 20", "1924-04-25"
        else:
            iss, dt = "Year 1 (page scan)", "1924-04"
        return ("periodical_page_scan", "OCP-PER-08", "Sinema Rehberi", f"{iss} (p. idx {idx})", dt, "Ottoman Turkish", "Millî Kütüphane (Ozan Sağdıç)", "1974 SB 284", "Issue No. 19 absent from scan sequence.")
    if "15.34.10" in top:
        return ("periodical_photo_scan", "OCP-PER-14", "Sinema Mihveri", "Year 1 No. 1 (photo)", "1926-03-11", "Ottoman Turkish", "Archive photographic copy", "SM1", "Visually identified from cover: 11 Mart 1926, Mme Sandra Milovanoff.")
    if "15.40.34" in top:
        return ("periodical_photo_scan", "OCP-PER-11", "Müdhike", "Year 1 No. 2 (photo)", "1924-12-24", "Ottoman Turkish", "Archive photographic copy", "HTU / photo set", "Visually identified from cover: 24 Kânûn-ı evvel 1340.")

    # Root files
    if low == "mudhike.pdf":
        return ("periodical_issue_pdf", "OCP-PER-11", "Müdhike", "Year 1 (compiled PDF)", "1924-12", "Ottoman Turkish", "Hakkı Tarık Us Koleksiyonu", "HTU Collection", "Compiled PDF of Müdhike.")
    if low == "sinema haberleri 1. sene numara 67.pdf":
        return ("periodical_issue_pdf", "OCP-PER-03", "Sinema Haberleri", "Year 1 No. 67", "1914-12-09", "Ottoman Turkish", "Private research copy", "D173", "Source scan for OCP Pilot Critical Edition SH-1-67.")
    if fn == "ferah 1. sene numara 57.pdf":
        return ("periodical_issue_pdf", "OCP-PER-05", "Ferah / Spacious", "Year 1 No. 57", "1915-02-11", "Ottoman Turkish", "Institutional copy", "F57", "29 Kânûn-ı sânî 1330 / 11 Feb 1915.")
    if fn == "Untitled.pdf":
        return ("periodical_issue_pdf", "OCP-PER-09", "Sinema Yıldızı", "Year 1 No. 1 (resolved from Untitled.pdf)", "1924-06-20", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 279", "Visually identified from cover: 20 Haziran 1340, 10 kuruş, 28 pp.")
    if fn in ("Untitled-2.pdf", "Untitled-3.pdf"):
        return ("periodical_issue_pdf", "OCP-PER-06", "Sinema Postası / Le Courrier du Cinéma", "Year 1 No. 2 (resolved from Untitled-2/3)", "1923-12-19", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 249", "Visually identified from cover: No. 2, 19 Kânûn-ı evvel 1339, 16 pp.; Untitled-3.pdf is byte-identical duplicate.")
    if fn == "Untitled-4.pdf":
        return ("periodical_issue_pdf", "OCP-PER-11", "Müdhike", "Year 1 No. 1 (resolved from Untitled-4.pdf)", "1924-12-17", "Ottoman Turkish", "Hakkı Tarık Us Koleksiyonu", "HTU Collection", "Visually identified from cover: Year 1 No. 1, 17 Kânûn-ı evvel 1340, 25 pp.")
    if fn == "6. sayı.pdf":
        return ("periodical_issue_pdf", "OCP-PER-06", "Sinema Postası / Le Courrier du Cinéma", "Year 1 No. 6 (resolved from 6. sayı.pdf)", "1924-01-17", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 249", "Visually identified from cover: No. 6, 17 Kânûn-ı sânî 1339 [1340], 14 pp.")
    if fn.startswith("01920_") or fn.startswith("1920A_"):
        lang = "Ottoman Turkish half" if fn.startswith("01920_") else "French half (Le Courrier du Cinéma)"
        return ("periodical_issue_pdf", "OCP-PER-06", "Sinema Postası / Le Courrier du Cinéma", "Year 1 No. 8", "1924-02-21", lang, "İBB Atatürk Kitaplığı", "01920 / 1920A (No. 10.438/14)", "Bilingual paired PDF from İBB Atatürk Kitaplığı.")
    if fn.startswith("00590_") or fn.startswith("0590A_"):
        lang = "Ottoman Turkish half (Film Mecmuası)" if fn.startswith("00590_") else "French half (Le Film)"
        m_iss = re.search(r"_(\d{5})_([0-9A-Z]+)_", fn)
        iss_no = str(int(m_iss.group(1))) if m_iss else "?"
        dt_raw = m_iss.group(2) if m_iss else ""
        dt_iso = dt_raw
        m_dt = re.match(r"(\d{4})M(\d{2})(\d{2})", dt_raw)
        if m_dt:
            dt_iso = f"{m_dt.group(1)}-{m_dt.group(2)}-{m_dt.group(3)}"
        return ("periodical_issue_pdf", "OCP-PER-13", "Film Mecmuası / Le Film", f"No. {iss_no} ({dt_raw})", dt_iso, lang, "İBB Atatürk Kitaplığı", "00590 / 0590A", "Bilingual paired PDF from İBB Atatürk Kitaplığı.")
    if fn.startswith("01530_") or fn.startswith("1530A_"):
        lang = "Ottoman Turkish half (Artistik-Sine)" if fn.startswith("01530_") else "French half (Artistic-Ciné)"
        return ("periodical_issue_pdf", "OCP-PER-15", "Artistik-Sine / Artistic-Ciné", "Year 2 No. 26", "1928-03-21", lang, "İBB Atatürk Kitaplığı", "01530 / 1530A", "Bilingual paired PDF from İBB Atatürk Kitaplığı.")
    if "musavver" in low or "cine turk" in low:
        m = re.search(r"say[ıi]\s*(\d+)", low)
        n = m.group(1) if m else "?"
        return ("periodical_issue_pdf", "OCP-PER-16", "Musavver Türk Sineması / Le Ciné-Turc", f"Year 1 No. {n}", "1927", "Ottoman Turkish / French", "Institutional digital copy", "Local collection", "Bilingual 1927 periodical.")
    if "sinema yıldızı" in low or "sinema yildizi" in low:
        return ("periodical_issue_pdf", "OCP-PER-09", "Sinema Yıldızı", "Year 1 No. 1 (compiled PDF)", "1924-06", "Ottoman Turkish / French", "Millî Kütüphane", "1974 SB 279", "Compiled issue PDF.")
    if any(k in low for k in ["1. sene", "2. sene", "birinci sene", "ikinci sene"]):
        yr = "Year 1" if ("1. sene" in low or "birinci" in low) else "Year 2"
        m = re.search(r"(?:say[ıi]|numara)\s*(\d+)", low)
        n = m.group(1) if m else "?"
        dt = "1926-1927" if yr == "Year 1" else "1927-1928"
        if "birinci sene numara 8" in low:
            dt = "1926-12-30"
        return ("periodical_issue_pdf", "OCP-PER-15", "Artistik-Sine / Artistic-Ciné", f"{yr} No. {n}", dt, "Ottoman Turkish / French", "Institutional digital copy", "Local collection", "Visually verified as Artistik-Sine / Artistic-Ciné.")
    if fn.startswith("WhatsApp Image"):
        # Root WhatsApp images inspected earlier
        if "14.08.56.jpeg" in fn:
            return ("periodical_photo_scan", "OCP-PER-11", "Müdhike", "Year 1 No. 2 (cover photo)", "1924-12-24", "Ottoman Turkish", "Archive photographic copy", "HTU / photo set", "Exact SHA-256 duplicate of WhatsApp 15.40.34 / (3).jpeg.")
        return ("archival_photo_misc", "", "Archival Cover / Index Card Photo (Mixed)", fn, "1915-1927", "Ottoman Turkish / Turkish", "Archive photographic copy", "Local WhatsApp photo", "Includes Sinema Yıldızı No. 4 (31 July 1924), Artistik-Sine No. 8 cover, and typewriter title cards (Sinema Mecmuası 1915, Sinema Postası 1923, Musavver Türk Sineması 1927).")

    return ("unclassified", "", fn, "", "", "", "", "", "Pending manual review.")


issue_rows = []
seen_sha = {}
per_file_counts = {}

for root, dirs, files in os.walk(SRC_PERIODICALS):
    dirs.sort()
    for fn in sorted(files):
        if fn == ".DS_Store":
            continue
        fp = Path(root) / fn
        rel = fp.relative_to(SRC_PERIODICALS).as_posix()
        sz = fp.stat().st_size
        digest = sha256_file(fp)
        dup_of = seen_sha.get(digest, "")
        if not dup_of:
            seen_sha[digest] = rel

        rtype, pid, title, iss_lbl, dt_res, lang_part, inst, call_no, note = classify_local_file(rel)
        if pid:
            per_file_counts[pid] = per_file_counts.get(pid, 0) + 1

        issue_rows.append({
            "inventory_id": f"OCP-FILE-{len(issue_rows)+1:03d}",
            "record_type": rtype,
            "periodical_id": pid,
            "periodical_title": title,
            "issue_label": iss_lbl,
            "date_resolved": dt_res,
            "language_or_half": lang_part,
            "holding_institution": inst,
            "call_number": call_no,
            "local_relative_path": rel,
            "file_ext": fp.suffix.lower().lstrip("."),
            "file_bytes": sz,
            "sha256": digest,
            "exact_duplicate_of": dup_of,
            "public_pdf_redistributed": "false",
            "audit_note": note,
            "review_status": "pending",
        })

# Sync exact local_file_count into PERIODICALS
for p in PERIODICALS:
    pid = p["periodical_id"]
    if pid in per_file_counts:
        p["local_file_count"] = per_file_counts[pid]

with open(DATA / "corpus" / "periodicals.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(PERIODICALS[0].keys()))
    w.writeheader()
    w.writerows(PERIODICALS)

with open(DATA / "corpus" / "issues.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(issue_rows[0].keys()))
    w.writeheader()
    w.writerows(issue_rows)

dup_count = sum(1 for r in issue_rows if r["exact_duplicate_of"])
print(f"Corpus built: {len(PERIODICALS)} periodicals, {len(issue_rows)} inventoried files ({dup_count} exact SHA-256 duplicates flagged).")


# ============================================================================
# 3. SINEMA REHBERI (APRIL 1924) PROGRAMME SAMPLE (data/samples/)
# ============================================================================
# Visually transcribed from Millî Kütüphane 1974 SB 284 covers:
# No. 14 (1924-04-19), No. 15 (1924-04-20), No. 16 (1924-04-21),
# No. 17 (1924-04-22), No. 18 (1924-04-23), No. 20 (1924-04-25). (No. 19 missing)

SR_ISSUES = [
    ("SR-1-14", 14, "1924-04-19", "19 Nisan 1340 Cumartesi / 15 Ramazan 1342", "1974 SB 284_1.pdf"),
    ("SR-1-15", 15, "1924-04-20", "20 Nisan 1340 Pazar / 16 Ramazan 1342", "1974 SB 284_9.pdf"),
    ("SR-1-16", 16, "1924-04-21", "21 Nisan 1340 Pazartesi / 17 Ramazan 1342", "1974 SB 284_17.pdf"),
    ("SR-1-17", 17, "1924-04-22", "22 Nisan 1340 Salı / 18 Ramazan 1342", "1974 SB 284_25.pdf"),
    ("SR-1-18", 18, "1924-04-23", "23 Nisan 1340 Çarşamba / 19 Ramazan 1342", "1974 SB 284_33.pdf"),
    ("SR-1-20", 20, "1924-04-25", "25 Nisan 1340 Cuma / 21 Ramazan 1342", "1974 SB 284_41.pdf"),
]

# Format: (venue_id, printed_venue_name, section, district, {issue_num: (programme_tr, parts_or_format, genre_or_note, uncertain)})
SR_MATRIX = [
    ("IST-VEN-01", "Pangaltı", "Sinemalar", "Şişli / Pangaltı", {
        14: ("[Program satırı boş / basılmamış]", "", "Blank line on printed cover", False),
        15: ("[Program satırı boş / basılmamış]", "", "Blank line on printed cover", False),
        16: ("Minarenin Sesi", "5 kısım", "Film programme", False),
        17: ("Minarenin Sesi", "5 kısım", "Film programme", False),
        18: ("Mihracenin Meşahiri", "6 kısım", "Film programme", True),
        20: ("Sihir (İstanbul Operet Heyeti tarafından)", "2 perde", "Live operetta at cinema venue", False),
    }),
    ("IST-VEN-02", "Majik", "Sinemalar", "Taksim / Beyoğlu", {
        14: ("İki Yetime", "2'nci safhası", "Serial / multi-part feature (Orphans of the Storm? unverified)", False),
        15: ("İki Yetime", "İki safhası birden", "Double-part screening announced", False),
        16: ("İki Yetime", "İki safhası birden", "Double-part screening announced", False),
        17: ("İki Yetime", "İki safhası birden", "Double-part screening announced", False),
        18: ("İki Yetime", "İki safhası birden", "Double-part screening announced", False),
        20: ("İki Yetime", "İki safhası birden", "Double-part screening announced", False),
    }),
    ("IST-VEN-03", "Etual", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Literary adaptation; promotional appraisal 'şaheser'", False),
        15: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Promotional appraisal 'şaheser'", False),
        16: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Promotional appraisal 'şaheser'", False),
        17: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Promotional appraisal 'şaheser'", False),
        18: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Promotional appraisal 'şaheser'", False),
        20: ("Katil Kim (Claude Farrère'in şaheseri); yakında: Ekmekçi Kadın", "", "Includes upcoming promised title (Ekmekçi Kadın)", False),
    }),
    ("IST-VEN-04", "Kozmograf", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial (15 episodes/parts); promotional appraisal", False),
        15: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
        16: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
        17: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
        18: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
        20: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
    }),
    ("IST-VEN-05", "Rus Amerikan", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Kaplan Dişleri", "5 kısım", "Dram", False),
        15: ("Kaplan Dişleri", "5 kısım", "Dram", False),
        16: ("Gaib Olan Ada", "", "Film programme", False),
        17: ("Gaib Olan Ada", "", "Film programme", False),
        18: ("Gaib Olan Ada", "", "Film programme", False),
        20: ("Gaib Olan Ada", "", "Film programme", False),
    }),
    ("IST-VEN-06", "Elektra", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Bohem", "", "Film programme", False),
        15: ("Bohem", "", "Film programme", False),
        16: ("Bohem", "", "Film programme", False),
        17: ("Bohem", "", "Film programme", False),
        18: ("Bohem", "", "Film programme", False),
        20: ("Şarlo ve Lui; ilaveten Deniz Banyoları", "6 kısım", "Comedy (Chaplin/Lui attribution as printed)", False),
    }),
    ("IST-VEN-07", "Lüksemburg", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Vidok", "Büyük film", "Feature film (Vidocq? original ID open)", False),
        15: ("Vidok", "Büyük film", "Feature film", False),
        16: ("Vidok", "Büyük film", "Feature film", False),
        17: ("Vidok", "Büyük film", "Feature film", False),
        18: ("Vidok", "Büyük film", "Feature film", False),
        20: ("Vidok", "Büyük film", "Feature film", False),
    }),
    ("IST-VEN-08", "Ekler", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Jeneviyev", "8 kısım", "Dram (Geneviève? original ID open)", False),
        15: ("Jeneviyev", "8 kısım", "Dram", False),
        16: ("Montavanta [?]", "", "Foreign title orthography uncertain", True),
        17: ("Montavanta [?]", "", "Foreign title orthography uncertain", True),
        18: ("Montavanta [?]", "", "Foreign title orthography uncertain", True),
        20: ("Montavanta [?]", "", "Foreign title orthography uncertain", True),
    }),
    ("IST-VEN-09", "Şark", "Sinemalar", "Şehzadebaşı / Fatih", {
        14: ("Gecenin Esrarı", "8 kısım", "Dram", False),
        15: ("Gecenin Esrarı", "8 kısım", "Dram", False),
        16: ("İsimsiz Ada", "", "Film programme", False),
        17: ("İsimsiz Ada", "", "Film programme", False),
        18: ("İsimsiz Ada", "", "Film programme", False),
        20: ("İsimsiz Ada", "", "Film programme", False),
    }),
    ("IST-VEN-10", "Palas", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
        15: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
        16: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
        17: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
        18: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
        20: ("Her Şey Namus İçin", "6 kısım", "Dram", False),
    }),
    ("IST-VEN-11", "Anfi", "Sinemalar", "Beyoğlu (Tepebaşı)", {
        14: ("Sokak Kahramanı", "5 kısım", "Dram", False),
        15: ("Sokak Kahramanı", "5 kısım", "Dram", False),
        16: ("Küçük Jak", "5 kısım", "Dram", False),
        17: ("Küçük Jak", "5 kısım", "Dram", False),
        18: ("Küçük Jak", "5 kısım", "Dram", False),
        20: ("Küçük Jak", "5 kısım", "Dram", False),
    }),
    ("IST-VEN-12", "Majestik", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
        15: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
        16: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
        17: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
        18: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
        20: ("Büyük Şehir Haydutları", "5 kısım", "Dram", False),
    }),
    ("IST-VEN-13", "Elhamra", "Sinemalar", "Beyoğlu (Pera)", {
        14: ("Talihsiz Kadın", "", "Hissî şaheser (sentimental drama; appraisal)", False),
        15: ("Talihsiz Kadın", "", "Hissî şaheser", False),
        16: ("Talihsiz Kadın", "", "Hissî şaheser", False),
        17: ("Talihsiz Kadın", "", "Hissî şaheser", False),
        18: ("Sobinari [?]", "", "Title reading uncertain; verify Ottoman orthography", True),
        20: ("Sobinari [?]; Lui'nin yeni bir komedisi", "", "Main title uncertain + short comedy", True),
    }),
    ("IST-VEN-14", "Şehbal", "Sinemalar", "Şehzadebaşı / Fatih", {
        14: ("Parizet", "", "Film programme (Parisette? original ID open)", False),
        15: ("Parizet", "", "Film programme", False),
        16: ("Bülbül (tiyatro; nakili: Cemal Sahir Bey)", "", "Live theater event inside cinema column", False),
        17: ("Bülbül (tiyatro; nakili: Cemal Sahir Bey)", "", "Live theater event inside cinema column", False),
        18: ("Bülbül (tiyatro; nakili: Cemal Sahir Bey)", "", "Live theater event inside cinema column", False),
        20: ("Parizet; ayrıca Fedakâr Kadın", "5 kısım", "Double bill", False),
    }),
    ("IST-VEN-15", "Hale", "Sinemalar", "Kadıköy", {
        14: ("Cennete Bir Seyahat ve Tilki Avı", "", "Double bill", False),
        15: ("Koenigsmark", "", "Feature film (Koenigsmark, 1923? original ID open)", False),
        16: ("Koenigsmark", "", "Feature film", False),
        17: ("Koenigsmark", "", "Feature film", False),
        18: ("Koenigsmark", "", "Feature film", False),
        20: ("Koenigsmark (ikinci ve son devresi)", "2nd & final cycle", "Continuation of multi-part feature", False),
    }),
    ("IST-VEN-16", "Ali Efendi", "Sinemalar", "Sirkeci / Bâbıâli", {
        14: ("Kaplan Dişleri", "6 kısım", "Müthiş dram (same title as Rus Amerikan but listed as 6 parts)", False),
        15: ("Kaplan Dişleri", "6 kısım", "Müthiş dram", False),
        16: ("Kaplan Dişleri", "6 kısım", "Müthiş dram", False),
        17: ("Kaplan Dişleri", "6 kısım", "Müthiş dram", False),
        18: ("Kaplan Dişleri", "6 kısım", "Müthiş dram", False),
        20: ("Canavarlara Karşı (24 kısım); Şarlo Kişizade (2 kısım komik)", "24 kısım + 2 kısım", "Serial marathon + Chaplin comedy", False),
    }),
    ("IST-VEN-17", "Kemal Bey", "Sinemalar", "Sirkeci / Bâbıâli", {
        14: ("Boğaziçi Esrarı: Millî Facia", "5 kısım", "Domestic Turkish production (Muhsin Ertuğrul / Kemal Film context, unmerged)", False),
        15: ("Boğaziçi Esrarı: Millî Facia", "5 kısım", "Domestic Turkish production", False),
        16: ("Boğaziçi Esrarı: Millî Facia", "5 kısım", "Domestic Turkish production", False),
        17: ("Leblebici Horhor; Kasırga Kızı", "", "Double bill (domestic + feature)", False),
        18: ("Leblebici Horhor; Kasırga Kızı", "", "Double bill", False),
        20: ("Kasırga Kızı (6 kısım); Şarlo Gece Âlemlerinde (2 kısım komik); Şarlo Vur Patlasın (2 kısım komik)", "6 + 2 + 2 kısım", "Feature + two Chaplin shorts", False),
    }),
    ("IST-VEN-18", "Alemdar", "Sinemalar", "Sirkeci / Alemdar", {
        14: ("Kavm-i Lut", "3 safhada 15 kısım hep birden", "All 15 parts announced in one sitting", False),
        15: ("Esrarengiz Hane", "28 kısım birden", "28-part serial announced in one sitting", False),
        16: ("Esrarengiz Hane", "28 kısım birden", "Serial", False),
        17: ("Esrarengiz Hane", "28 kısım birden", "Serial", False),
        18: ("Harp ve Zavallı Viyoletta", "", "Double feature", False),
        20: ("Harp (8 kısım); Zavallı Viyoletta (6 kısım)", "8 + 6 kısım", "Double feature", False),
    }),
    ("IST-VEN-19", "Millî", "Sinemalar", "Şehzadebaşı / Fatih", {
        14: ("İkinci Madam [Tankore?] ([Permon/Paramount?] fabrikasının muhteşem kurdelalarından)", "", "Studio/title reading partially uncertain", True),
        15: ("La Garçonne (Victor Margueritte'in şaheseri: birden)", "", "French literary adaptation; appraisal 'şaheser'", False),
        16: ("La Garçonne (Victor Margueritte'in şaheseri: birden)", "", "French literary adaptation", False),
        17: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Circulating concurrently with Etual", False),
        18: ("Katil Kim (Claude Farrère'in şaheseri)", "", "Circulating concurrently with Etual", False),
        20: ("Ecel Köprüsü", "2 safha", "Two-part feature", False),
    }),
    ("IST-VEN-20", "Felek", "Sinemalar", "Şehzadebaşı / Fatih", {
        14: ("Zorro'nun İşareti (6 kısım); Piç Kurusu (Jackie Coogan tarafından, 5 kısım)", "6 + 5 kısım", "Double feature (The Mark of Zorro / The Kid? original IDs open)", False),
        15: ("Zorro'nun İşareti (6 kısım); Piç Kurusu (Jackie Coogan tarafından, 5 kısım)", "6 + 5 kısım", "Double feature", False),
        16: ("Zorro'nun İşareti (6 kısım); Piç Kurusu (Jackie Coogan tarafından, 5 kısım)", "6 + 5 kısım", "Double feature", False),
        17: ("Arslan Yürekli Jak (15 devrelik muazzam film); Piç Kurusu (Jackie Coogan tarafından, 5 kısım)", "15 devre + 5 kısım", "Circulating concurrently with Kozmograf", False),
        18: ("Arslan Yürekli Jak (15 devrelik muazzam film); Piç Kurusu (Jackie Coogan tarafından, 5 kısım)", "15 devre + 5 kısım", "Double feature", False),
        20: ("Arslan Yürekli Jak", "15 devrelik muazzam film", "Serial", False),
    }),
    ("IST-VEN-21", "Müze-i Askerî", "Sinemalar", "Sultanahmet (Aya İrini)", {
        14: ("Saint-Maurice'de Bir Facia", "Müstesna film", "Institutional military museum cinema", True),
        15: ("Aşkın Elifbası", "Müstesna film", "Institutional military museum cinema", False),
        16: ("Aşkın Elifbası", "Müstesna film", "Institutional military museum cinema", False),
        17: ("Aşkın Elifbası", "Müstesna film", "Institutional military museum cinema", False),
        18: ("Nişanlılar", "Müstesna film", "Institutional military museum cinema", False),
        20: ("Nişanlılar", "Müstesna film", "Institutional military museum cinema", False),
    }),
    ("IST-VEN-22", "Zuhal Sineması [Divanyolu'nda yeni açıldı]", "Sinemalar", "Divanyolu / Fatih", {
        14: ("Harp Zengini", "", "Newly opened venue explicitly noted on cover", False),
        15: ("Şehir Haydutları", "", "Film programme", False),
        16: ("Şehir Haydutları", "", "Film programme", False),
        17: ("Şehir Haydutları", "", "Film programme", False),
        18: ("Şehir Haydutları", "", "Film programme", False),
        20: ("Granel Sokağı Cinayeti (dram 6 kısım); ilave 2 kısım komik, 1 manzara", "6 + 2 + 1 kısım", "Mixed programme (drama + comedy + scenic)", True),
    }),
    ("IST-VEN-23", "Kadıköy — Mısırlıoğlu Halk Tiyatrosu", "Tiyatrolar (Cinema Night)", "Kadıköy", {
        14: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim", "", "Hybrid theater operating as cinema on listed evening", False),
        15: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim", "", "Hybrid theater operating as cinema", False),
        16: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim", "", "Hybrid theater operating as cinema", False),
        17: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim", "", "Hybrid theater operating as cinema", False),
        18: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim", "", "Hybrid theater operating as cinema", False),
        20: ("Bu gece sinemadır: Oğluma Nasıl Söyleyeceğim; Ölüm Çiftliği", "", "Hybrid theater double cinema bill", False),
    }),
]

sr_rows = []
for issue_id, iss_num, iso_dt, print_dt, scan_fn in SR_ISSUES:
    for venue_id, venue_printed, section, district, prog_map in SR_MATRIX:
        prog_tr, fmt, note, unc = prog_map[iss_num]
        sr_rows.append({
            "programme_row_id": f"SR24-{iss_num:02d}-{venue_id.split('-')[-1]}",
            "periodical_id": "OCP-PER-08",
            "issue_id": issue_id,
            "issue_number": iss_num,
            "date_iso": iso_dt,
            "date_print": print_dt,
            "cover_section": section,
            "venue_id": venue_id,
            "venue_name_printed": venue_printed,
            "district_approx": district,
            "programme_text_tr": prog_tr,
            "stated_parts_or_format": fmt,
            "claim_type": "reported_programme",
            "actual_screening_verified": "false",
            "uncertain_reading": "true" if unc else "false",
            "epistemic_note": note,
            "source_institution": "Millî Kütüphane",
            "source_call_number": "1974 SB 284",
            "source_scan_file": scan_fn,
            "review_status": "pending",
        })

with open(DATA / "samples" / "sinema_rehberi_1924_programmes.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(sr_rows[0].keys()))
    w.writeheader()
    w.writerows(sr_rows)

print(f"Sinema Rehberi 1924 sample built: {len(sr_rows)} venue-day programme rows across {len(SR_MATRIX)} venues & 6 issues.")


# ============================================================================
# 4. ISTANBUL VENUES MASTER CSV & GEOJSON (CROSS-LINKED ACROSS ALL 5 LAYERS)
# ============================================================================
# Note: Coordinates are STRICTLY street_approx or district_centroid, never fake pinpoint claims!
VENUES = [
    # Sinema Rehberi 1924 + cross-linked layers
    ("IST-VEN-01", "Pangaltı Sineması", "Pangaltı; Cinéma Pangalti", "Şişli / Pangaltı", "Pangaltı", "dedicated_cinema", 1924, 1924, "SR-1924", 41.0525, 28.9850, "district_centroid", "Listed first in Sinema Rehberi April 1924; hosted both films and Istanbul Operet Heyeti."),
    ("IST-VEN-02", "Majik (Magic) Sineması", "Majik; Magic; Ciné Magic; Yeni Melek context unmerged", "Beyoğlu", "Taksim / Sıraselviler", "dedicated_cinema", 1920, 1928, "SR-1924; BOA/BCA; Gallica", 41.0365, 28.9845, "street_approx", "Prominent Taksim/Beyoğlu cinema attested across Sinema Rehberi 1924, BOA/BCA, and Francophone press."),
    ("IST-VEN-03", "Etual (Étoile) Sineması", "Etual; Ciné Étoile; Étoile", "Beyoğlu", "Grand-Rue de Péra (İstiklal Cad.)", "dedicated_cinema", 1919, 1928, "SR-1924; Gallica; BOA/BCA", 41.0338, 28.9785, "street_approx", "Pera cinema attested in Sinema Rehberi 1924, Gallica (Ciné-journal / French press), and state archives."),
    ("IST-VEN-04", "Kozmograf (Cosmographe) Sineması", "Kozmograf; Cosmographe", "Beyoğlu", "Grand-Rue de Péra", "dedicated_cinema", 1914, 1924, "SR-1924; Gallica", 41.0330, 28.9775, "street_approx", "Listed in Sinema Rehberi 1924 screening 15-part serial Arslan Yürekli Jak."),
    ("IST-VEN-05", "Rus Amerikan Sineması", "Rus Amerikan; Ciné Russe-Américain", "Beyoğlu", "Pera / Beyoğlu", "dedicated_cinema", 1920, 1924, "SR-1924; BOA/BCA", 41.0342, 28.9790, "district_centroid", "Attested in Sinema Rehberi 1924 and early 1920s Beyoğlu listings."),
    ("IST-VEN-06", "Elektra (Électra) Sineması", "Elektra; Électra", "Beyoğlu", "Pera / Beyoğlu", "dedicated_cinema", 1922, 1926, "SR-1924; Gallica", 41.0322, 28.9765, "district_centroid", "Listed in Sinema Rehberi April 1924."),
    ("IST-VEN-07", "Lüksemburg (Luxembourg) Sineması", "Lüksemburg; Cinéma Luxembourg", "Beyoğlu", "Grand-Rue de Péra", "dedicated_cinema", 1914, 1926, "SR-1924; BOA/BCA; Gallica", 41.0348, 28.9800, "street_approx", "Major Pera cinema attested in Sinema Rehberi 1924 and BOA/BCA."),
    ("IST-VEN-08", "Ekler (Éclair) Sineması", "Ekler; Ciné Éclair; Éclair", "Beyoğlu", "Grand-Rue de Péra", "dedicated_cinema", 1911, 1926, "SR-1924; Gallica; BOA/BCA", 41.0335, 28.9780, "street_approx", "Attested in Francophone press, BOA/BCA, and Sinema Rehberi 1924."),
    ("IST-VEN-09", "Şark Sineması", "Şark; Şark Sineması", "Fatih", "Şehzadebaşı / Direklerarası", "dedicated_cinema", 1914, 1928, "SR-1924; BOA/BCA", 41.0138, 28.9585, "street_approx", "Historic peninsula cinema attested in Sinema Rehberi 1924 and BOA/BCA."),
    ("IST-VEN-10", "Palas (Palace) Sineması", "Palas; Sinema Palas; Ciné-Palace", "Beyoğlu", "Pera / Beyoğlu", "dedicated_cinema", 1914, 1928, "SR-1924; BOA/BCA; Gallica", 41.0352, 28.9805, "street_approx", "Note: multiple Istanbul venues bore 'Palas/Palace' (incl. Divanyolu Sinema Palas 1914); keep Pera and Divanyolu records distinct pending deed audit."),
    ("IST-VEN-11", "Anfi (Amphithéâtre / Pathé) Sineması", "Anfi; Pathé-Théâtre; Cinéma Pathé; Amphithéâtre de Péra; Cinémathéâtre de Péra (context)", "Beyoğlu", "Tepebaşı (Petits-Champs)", "dedicated_cinema", 1908, 1928, "La Turquie; Gallica; SR-1924; BOA/BCA", 41.0312, 28.9742, "street_approx", "Direct continuity with the landmark 1908 Tepebaşı Pathé / Amphithéâtre permanent cinema hall; verified in La Turquie 1908-1911 and Sinema Rehberi 1924."),
    ("IST-VEN-12", "Majestik (Majestic) Sineması", "Majestik; Ciné Majestic; Majestic", "Beyoğlu", "Grand-Rue de Péra", "dedicated_cinema", 1914, 1928, "SR-1924; Gallica; BOA/BCA", 41.0345, 28.9795, "street_approx", "Prominent Beyoğlu cinema attested across Sinema Rehberi 1924, Gallica, and BOA/BCA."),
    ("IST-VEN-13", "Elhamra (Alhambra) Sineması", "Elhamra; Ciné Alhambra; Alhambra", "Beyoğlu", "Grand-Rue de Péra (İstiklal Cad.)", "dedicated_cinema", 1922, 1928, "SR-1924; Gallica; BOA/BCA", 41.0332, 28.9772, "street_approx", "Flagship Beyoğlu cinema (İpekçi context) attested across Sinema Rehberi 1924, Gallica, and BCA."),
    ("IST-VEN-14", "Şehbal Sineması", "Şehbal; Şehbal Sineması", "Fatih", "Şehzadebaşı / Historic Peninsula", "dedicated_cinema", 1922, 1925, "SR-1924", 41.0132, 28.9592, "district_centroid", "Listed in Sinema Rehberi 1924; alternated film screenings (Parizet) with live theater (Bülbül)."),
    ("IST-VEN-15", "Hale Sineması", "Hale; Hale Sineması (Kadıköy)", "Kadıköy", "Kadıköy (Bahariye / Altıyol area)", "dedicated_cinema", 1919, 1928, "SR-1924; BOA/BCA", 40.9885, 29.0285, "district_centroid", "Key Anatolian-side cinema listed in Sinema Rehberi April 1924."),
    ("IST-VEN-16", "Ali Efendi Sineması", "Ali Efendi; ʿAlî Efendi Sineması", "Fatih", "Bâb-ı Âlî Caddesi (opposite Sabah Matbaası), Sirkeci/Cağaloğlu", "dedicated_cinema", 1914, 1926, "SH-1-67; SR-1924; BOA/BCA", 41.0132, 28.9752, "street_approx", "Primary subject of OCP Pilot Critical Edition SH-1-67 (9 Dec 1914); still operating actively in Sinema Rehberi April 1924."),
    ("IST-VEN-17", "Kemal Bey Sineması", "Kemal Bey; Kemal Bey Sineması", "Fatih", "Sirkeci / Bâbıâli", "dedicated_cinema", 1914, 1926, "SR-1924; BOA/BCA", 41.0140, 28.9760, "street_approx", "Listed in Sinema Rehberi April 1924 screening domestic feature Boğaziçi Esrarı (Millî Facia)."),
    ("IST-VEN-18", "Alemdar Sineması", "Alemdar; Alemdar Sineması", "Fatih", "Sirkeci / Alemdar Caddesi", "dedicated_cinema", 1914, 1926, "SR-1924; BOA/BCA", 41.0118, 28.9772, "street_approx", "Historic peninsula cinema in Sirkeci/Alemdar; listed in Sinema Rehberi 1924."),
    ("IST-VEN-19", "Millî Sinema", "Millî; Millî Sinema (Şehzadebaşı)", "Fatih", "Şehzadebaşı / Direklerarası", "dedicated_cinema", 1914, 1928, "SR-1924; Periodicals (Film Mecmuası); BOA/BCA", 41.0142, 28.9578, "street_approx", "Major Şehzadebaşı cinema; also housed Year 1 editorial office of Film Mecmuası / Le Film (1925)."),
    ("IST-VEN-20", "Felek Sineması", "Felek; Felek Sineması", "Fatih", "Şehzadebaşı / Historic Peninsula", "dedicated_cinema", 1922, 1925, "SR-1924", 41.0135, 28.9565, "district_centroid", "Listed in Sinema Rehberi April 1924 screening Zorro'nun İşareti and Jackie Coogan's Piç Kurusu."),
    ("IST-VEN-21", "Müze-i Askerî (Askerî Müze) Sineması", "Müze-i Askerî; Askerî Müze Sineması; Cinéma du Musée Militaire", "Fatih", "Sultanahmet (Aya İrini / Topkapı outer courtyard)", "palace_or_institutional", 1914, 1926, "SR-1924; Gallica; BOA/BCA", 41.0095, 28.9810, "street_approx", "Military Museum cinema attested in Tasvir-i Efkâr (1914), BOA, Gallica, and Sinema Rehberi April 1924."),
    ("IST-VEN-22", "Zuhal Sineması", "Zuhal Sineması (Divanyolu'nda yeni açıldı)", "Fatih", "Divanyolu", "dedicated_cinema", 1924, 1924, "SR-1924", 41.0082, 28.9725, "street_approx", "Explicitly marked 'Divanyolu'nda yeni açıldı' (newly opened on Divanyolu) on April 1924 Sinema Rehberi covers."),
    ("IST-VEN-23", "Mısırlıoğlu Halk Tiyatrosu / Sineması", "Mısırlıoğlu Halk Tiyatrosu; Mısırlıoğlu Halk Sineması", "Kadıköy", "Kadıköy (Mısırlıoğlu)", "mixed_venue_or_theater", 1924, 1924, "SR-1924", 40.9905, 29.0265, "district_centroid", "Hybrid Kadıköy theater listed under Tiyatrolar in Sinema Rehberi 1924 with explicit note 'Bu gece sinemadır'."),
    # Landmark Early Venues from Gallica, La Turquie, Periodicals, and BOA/BCA
    ("IST-VEN-24", "Salle Sponeck (Brasserie Sponeck)", "Salle Sponeck; İsponek Salonu; Brasserie Sponeck", "Beyoğlu", "Grand-Rue de Péra (Galatasaray)", "mixed_venue_or_theater", 1896, 1897, "Gallica (Le Stamboul 12 Dec 1896)", 41.0328, 28.9778, "street_approx", "Site of the earliest verified public cinematograph screenings in Istanbul (Le Stamboul, 12 Dec 1896: 'Photographie vivante. Projections animées de grandeur naturelle')."),
    ("IST-VEN-25", "Cinémathéâtre de Péra (Weinberg & Pappadopoulos)", "Cinémathéâtre de Péra; Pathé Péra (1908)", "Beyoğlu", "Pera / Tepebaşı", "dedicated_cinema", 1908, 1908, "La Turquie (22 Sep 1908)", 41.0315, 28.9748, "street_approx", "Front-page La Turquie (22 Sep 1908) documents audience protest & ticket refund dispute involving Sigmund Weinberg & Stavro Pappadopoulos. Kept distinct from later Anfi until property continuity is fully audited."),
    ("IST-VEN-26", "Cinéma de Rome (Kadıköy)", "Cinéma de Rome; Roma Sineması (Kadıköy)", "Kadıköy", "Kadıköy", "dedicated_cinema", 1908, 1911, "La Turquie (1908-1911)", 40.9895, 29.0270, "district_centroid", "Early Anatolian-side cinema visually verified in La Turquie (1908-1911)."),
    ("IST-VEN-27", "Théâtre Odéon (Pera)", "Odéon; Odeon; Théâtre Odéon", "Beyoğlu", "Grand-Rue de Péra", "mixed_venue_or_theater", 1897, 1914, "La Turquie; Gallica; BOA/BCA", 41.0340, 28.9788, "street_approx", "Major Pera theater hosting early cinematograph/projected entertainments; attested in La Turquie, Gallica, and BOA."),
    ("IST-VEN-28", "Théâtre des Variétés (Pera)", "Variétés; Théâtre des Variétés", "Beyoğlu", "Grand-Rue de Péra", "mixed_venue_or_theater", 1897, 1914, "La Turquie; Gallica; BOA/BCA", 41.0320, 28.9760, "street_approx", "Pera variety theater hosting cinematograph programmes and charity galas."),
    ("IST-VEN-29", "Théâtre d'Abdul-Hamid / Yıldız Sarayı", "Yıldız Sarayı Tiyatrosu; Théâtre d'Abdul-Hamid", "Beşiktaş", "Yıldız Palace", "palace_or_institutional", 1896, 1909, "La Turquie; Gallica; BOA", 41.0498, 29.0112, "street_approx", "Imperial palace screenings (Bertrand / court projections) and post-1909 reporting in La Turquie & BOA Y.PRK./Y.MTV. fonds."),
    ("IST-VEN-30", "Jardin Réchadié / Taksim Bahçesi", "Jardin Réchadié; Taksim Bahçesi", "Beyoğlu", "Taksim", "open_air_or_garden", 1909, 1914, "La Turquie; BOA/BCA", 41.0372, 28.9858, "district_centroid", "Open-air garden screenings attested in La Turquie (1909-1911) and BOA."),
    ("IST-VEN-31", "Nouveau-Cirque (Pera)", "Nouveau-Cirque; Pera Sirki", "Beyoğlu", "Pera / Tepebaşı", "mixed_venue_or_theater", 1908, 1914, "La Turquie; Gallica", 41.0308, 28.9735, "district_centroid", "Circus/variety arena attested with cinematograph attractions in La Turquie (1908-1911)."),
    ("IST-VEN-32", "Opera Sineması (Ciné-Opéra)", "Opera Sineması; Ciné-Opéra", "Beyoğlu", "Grand-Rue de Péra (İstiklal Cad.)", "dedicated_cinema", 1924, 1928, "Periodicals (Opera-Sine); Gallica; BOA/BCA", 41.0355, 28.9812, "street_approx", "Publisher of bilingual weekly Opera-Sine / Opera-Ciné (1924-1925); attested in Gallica and BCA."),
    ("IST-VEN-33", "Alkazar (Alcazar) Sineması", "Alkazar; Ciné Alcazar; Alcazar", "Beyoğlu", "Grand-Rue de Péra (İstiklal Cad.)", "dedicated_cinema", 1920, 1928, "Periodicals (Film Mecmuası); Gallica; BOA/BCA", 41.0341, 28.9789, "street_approx", "Beyoğlu cinema; its second floor housed the editorial office of Film Mecmuası / Le Film from Year 2 onward."),
    ("IST-VEN-34", "Melek Sineması", "Melek; Beyoğlu Melek Sineması; Emek (post-period)", "Beyoğlu", "Beyoğlu (Yeşilçam Sokağı / Pera)", "dedicated_cinema", 1924, 1928, "BCA (030.0.010, 85-567-1); Literature", 41.0350, 28.9792, "street_approx", "Attested in 1926 BCA censorship dossier (030.0.010, 85-567-1, Yakub'un Kuyusu ban)."),
    ("IST-VEN-35", "Ferah Tiyatrosu / Sineması", "Ferah; Ferah Tiyatrosu; Şehzadebaşı Ferah", "Fatih", "Şehzadebaşı / Direklerarası", "mixed_venue_or_theater", 1914, 1928, "Periodicals (Ferah F57); SR-1924; BOA/BCA", 41.0139, 28.9582, "street_approx", "Publisher of Ferah / Spacious (1914-1915); hosted Darülbedayi in Sinema Rehberi April 1924."),
    ("IST-VEN-36", "Müdafaa-i Milliye Cemiyeti Sineması", "Müdafaa-i Milliye Sineması; Şehzadebaşı Müdafaa-i Milliye", "Fatih", "Şehzadebaşı", "palace_or_institutional", 1914, 1918, "Periodicals (Sinema 1974 SA 189); BOA", 41.0144, 28.9574, "district_centroid", "Associated with Sinema periodical (1914-1915); documented in BOA Dahiliye/Harbiye files."),
    ("IST-VEN-37", "Türk Sineması (Sirkeci, 1914)", "Türk Sineması (Alemdar Oteli bitişiği)", "Fatih", "Sirkeci, Tramvay Caddesi (adjacent to Alemdar Oteli)", "dedicated_cinema", 1914, 1914, "Periodicals (Türk Sineması 1914); Literature", 41.0124, 28.9770, "street_approx", "Issuer of the earliest surviving Turkish cinema newspaper (7 May 1914); first proceeds donated to Donanma Cemiyeti."),
    ("IST-VEN-38", "Apollon Tiyatrosu / Sineması (Kadıköy)", "Apollon; Kadıköy Apollon; Rexx (post-period)", "Kadıköy", "Kadıköy (Bahariye)", "mixed_venue_or_theater", 1909, 1928, "BOA/BCA; Gallica", 40.9890, 29.0290, "street_approx", "Key Kadıköy theater and cinema venue; keep distinct from Şişhane/Pera Apollon records in BOA."),
    ("IST-VEN-39", "Makriköy (Bakırköy) Belediye Bahçesi & Sinema TAŞ", "Makriköy Belediye Bahçesi; Makriköy Sinema Türk Anonim Şirketi", "Bakırköy", "Bakırköy (Makriköy)", "open_air_or_garden", 1915, 1928, "BOA/BCA", 40.9780, 28.8740, "district_centroid", "Documented across BOA (municipal garden cinema) and BCA corporate/decree files (Makriköy Sinema TAŞ)."),
    ("IST-VEN-40", "Halep Çarşısı Tiyatrosu / Sineması", "Halep Çarşısı; Passage d'Alep; Théâtre du Passage d'Alep", "Beyoğlu", "Grand-Rue de Péra (Halep Pasajı)", "mixed_venue_or_theater", 1909, 1928, "SR-1924; BOA/BCA; Gallica", 41.0337, 28.9781, "street_approx", "Attested in BOA licensing/safety records and Sinema Rehberi 1924 (hosting Italian Opera / French Operetta)."),
    ("IST-VEN-41", "Osmanbey Gazinosu ve Sineması", "Osmanbey Gazinosu; Osmanbey Sineması", "Şişli", "Osmanbey", "mixed_venue_or_theater", 1914, 1928, "BOA/BCA", 41.0538, 28.9875, "district_centroid", "Attested in BOA/BCA licensing, tax, and public-order dossiers."),
    ("IST-VEN-42", "Büyükada Otel Dö Plaj / Prinkipo Sineması", "Otel Dö Plaj; Büyükada Sineması; Prinkipo", "Adalar", "Büyükada (Prinkipo)", "open_air_or_garden", 1912, 1928, "BOA/BCA; Gallica", 40.8715, 29.1285, "district_centroid", "Princes' Islands seasonal cinema screenings attested in BOA/BCA dossiers."),
    ("IST-VEN-43", "Fevziye Kıraathanesi Bahçesi (Şehzadebaşı)", "Fevziye Kıraathanesi; Direklerarası Fevziye", "Fatih", "Şehzadebaşı / Direklerarası", "open_air_or_garden", 1897, 1908, "Literature (Sabah 9 Feb 1897); BOA", 41.0136, 28.9588, "street_approx", "Earliest historic-peninsula Ramadan public 'canlı fotoğraf' venue moved from Sponeck (Sabah, 28 Kânûn-ı sânî 1312 / 9 Feb 1897)."),
    ("IST-VEN-44", "Olympia / Olimpiya (Beyoğlu)", "Olympia; Olimpiya", "Beyoğlu", "Pera / Beyoğlu", "mixed_venue_or_theater", 1910, 1926, "BOA/BCA; Gallica", 41.0334, 28.9776, "district_centroid", "Pera music-hall/cinema attested in BOA police/licensing files and Gallica Francophone press."),
    ("IST-VEN-45", "Türk Ocağı Sineması / Salonu", "Türk Ocağı; Dârülfünun / Türk Ocağı gösterimleri", "Fatih", "Divanyolu / Cağaloğlu", "palace_or_institutional", 1914, 1928, "BOA/BCA; Literature", 41.0092, 28.9742, "district_centroid", "Institutional venue hosting educational, nationalist, and women-only screenings attested in BOA/BCA."),
]

venue_fieldnames = [
    "venue_id", "venue_name_canonical", "multilingual_variants", "district", "neighborhood_or_street",
    "venue_category", "first_attested_year", "last_attested_year", "source_layers",
    "lat", "lon", "coord_precision", "epistemic_note", "review_status"
]
venue_rows = []
geojson_features = []

for v in VENUES:
    vid, name, variants, dist, street, cat, y1, y2, layers, lat, lon, prec, note = v
    row = {
        "venue_id": vid,
        "venue_name_canonical": name,
        "multilingual_variants": variants,
        "district": dist,
        "neighborhood_or_street": street,
        "venue_category": cat,
        "first_attested_year": y1,
        "last_attested_year": y2,
        "source_layers": layers,
        "lat": lat,
        "lon": lon,
        "coord_precision": prec,
        "epistemic_note": note,
        "review_status": "pending",
    }
    venue_rows.append(row)
    geojson_features.append({
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [lon, lat]},
        "properties": {k: val for k, val in row.items() if k not in ("lat", "lon")},
    })

with open(DATA / "corpus" / "istanbul_venues_master.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=venue_fieldnames)
    w.writeheader()
    w.writerows(venue_rows)

geojson_obj = {
    "type": "FeatureCollection",
    "name": "ottoman_cinema_press_istanbul_venues_1896_1928",
    "metadata": {
        "epistemic_warning": "All coordinates are street_approx or district_centroid approximations. Exact cadastral parcel mapping is pending archival blueprint verification.",
        "source": "Ottoman Cinema Press (OCP) v1.0",
        "repository": "https://github.com/ayhauy/ottoman-cinema-press",
    },
    "features": geojson_features,
}
with open(DATA / "corpus" / "istanbul_venues.geojson", "w", encoding="utf-8") as f:
    json.dump(geojson_obj, f, ensure_ascii=False, indent=2)

print(f"Venues master & GeoJSON built: {len(venue_rows)} cross-linked Istanbul venues.")


# ============================================================================
# 5. MACRO ARCHIVAL DATASETS (data/archives/)
# ============================================================================
# 5a. Gallica Francophone Press (552 rows)
gal_in = WS / "gallica_istanbul_cinema_catalog.csv"
gal_out = []
with open(gal_in, encoding="utf-8-sig") as f:
    for idx, row in enumerate(csv.DictReader(f), 1):
        verified = row["category"] == "highlight_verified"
        gal_out.append({
            "record_id": f"OCP-GAL-{idx:04d}",
            "category_code": row["category"],
            "category_label_tr": row["cat_label"],
            "date": row["date"],
            "title": row["title"],
            "creator": row["creator"],
            "document_type": row["type"],
            "subject": row["subject"],
            "gallica_ark_url": row["url"],
            "iiif_thumbnail_url": row["thumbnail_url"],
            "iiif_highres_url": row["highres_image_url"],
            "folio": row["folio"],
            "note": row["note"],
            "source_archive": "BnF Gallica",
            "rights_note": "Public domain / BnF Gallica non-commercial reuse terms",
            "visually_verified": "true" if verified else "false",
            "review_status": "verified_clipping" if verified else "pending",
        })

with open(DATA / "archives" / "gallica_francophone_press_1896_1928.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(gal_out[0].keys()))
    w.writeheader()
    w.writerows(gal_out)

# 5b. La Turquie 1908-1911 (90 rows)
lt_in = WS / "la_turquie_istanbul_sinema_katalog.csv"
lt_out = []
with open(lt_in, encoding="utf-8-sig") as f:
    for idx, row in enumerate(csv.DictReader(f), 1):
        ver = row["verified"].strip().lower() in ("evet", "true", "yes")
        lt_out.append({
            "record_id": f"OCP-LT-{idx:03d}",
            "visually_verified": "true" if ver else "false",
            "date": row["date"],
            "gallica_ark_id": row["ark"],
            "folio": row["folio"],
            "venue_or_subject": row["venue"],
            "topic_tr": row["topic"],
            "gallica_page_url": row["url"],
            "iiif_thumbnail_url": row["thumbnail_url"],
            "iiif_highres_url": row["highres_url"],
            "excerpt_or_ocr_quote": row["quote"],
            "periodical_ark": "cb32882325b",
            "source_archive": "BnF Gallica (La Turquie)",
            "claim_type": "verified_press_clipping" if ver else "ocr_candidate_hit",
            "review_status": "verified_clipping" if ver else "pending",
        })

with open(DATA / "archives" / "la_turquie_1908_1911.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(lt_out[0].keys()))
    w.writeheader()
    w.writerows(lt_out)

# 5c. State Archives BOA/BCA 1896-1928 (1,125 rows)
boa_in = WS / "osmanli_cumhuriyet_arsivi_sinema_1896_1928.csv"
SCOPE_EN = {
    "İstanbul / Merkezî": "Istanbul / Central Administration",
    "Taşra / Dış": "Provincial / External",
    "Belirsiz / Genel": "Unspecified / General",
}
boa_out = []
with open(boa_in, encoding="utf-8-sig") as f:
    for idx, row in enumerate(csv.DictReader(f), 1):
        boa_out.append({
            "record_id": f"OCP-ARC-{idx:04d}",
            "archive_code": row["arsiv"],
            "geographic_scope_tr": row["scope"],
            "geographic_scope_en": SCOPE_EN.get(row["scope"], row["scope"]),
            "gregorian_year_est": row["miladi_yil_tahmini"],
            "original_date": row["tarih_orijinal"],
            "calendar_type": row["takvim"],
            "fonds": row["fon"],
            "box_kutu": row["kutu"],
            "folder_gomlek": row["gomlek"],
            "item_sira": row["sira"],
            "catalog_abstract_tr": row["ozet"],
            "matched_queries": row["sorgular"],
            "source_archive": "Presidency of the Republic of Turkey, Directorate of State Archives (BOA / BCA)",
            "claim_type": "archival_catalog_abstract",
            "full_document_inspected": "false",
            "review_status": "pending",
        })

with open(DATA / "archives" / "state_archives_boa_bca_1896_1928.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(boa_out[0].keys()))
    w.writeheader()
    w.writerows(boa_out)

print(f"Archives built: Gallica={len(gal_out)}, La Turquie={len(lt_out)}, BOA/BCA={len(boa_out)}.")

# Copy build script into release scripts/ for full reproducibility
shutil.copy2(__file__, REL / "scripts" / "build_ocp_release.py")

# Summary JSON for portal KPIs
summary = {
    "dataset_version": "1.0.0",
    "repository_url": "https://github.com/ayhauy/ottoman-cinema-press",
    "portal_url": "https://ayhauy.github.io/ottoman-cinema-press/",
    "temporal_coverage": "1896-1928",
    "counts": {
        "pilot_blocks": 20,
        "pilot_programme_items": 11,
        "pilot_ocv_homer_candidates": len(ocv_rows),
        "pilot_ocp_audit_decisions": len(ocp_en_rows),
        "periodicals_catalogued": len(PERIODICALS),
        "periodicals_present_locally": sum(1 for p in PERIODICALS if p["local_availability_status"] == "present_in_local_collection"),
        "periodicals_missing_locally": sum(1 for p in PERIODICALS if p["local_availability_status"] == "missing_in_local_collection"),
        "local_files_audited": len(issue_rows),
        "exact_sha256_duplicates_flagged": dup_count,
        "sinema_rehberi_1924_programme_rows": len(sr_rows),
        "istanbul_venues_master": len(venue_rows),
        "gallica_francophone_records": len(gal_out),
        "la_turquie_records": len(lt_out),
        "la_turquie_verified_clippings": sum(1 for r in lt_out if r["visually_verified"] == "true"),
        "state_archives_boa_bca_records": len(boa_out),
        "state_archives_boa": sum(1 for r in boa_out if r["archive_code"] == "BOA"),
        "state_archives_bca": sum(1 for r in boa_out if r["archive_code"] == "BCA"),
        "total_structured_rows": (
            20 + 11 + 4 + 16 + 17 + len(ocv_rows) + len(ocp_en_rows)
            + len(PERIODICALS) + len(issue_rows) + len(sr_rows) + len(venue_rows)
            + len(gal_out) + len(lt_out) + len(boa_out)
        ),
    },
}
with open(DATA / "dataset_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print("TOTAL STRUCTURED ROWS:", summary["counts"]["total_structured_rows"])
print("Done!")
