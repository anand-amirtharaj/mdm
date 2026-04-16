# Data Model

## Core Layers

---

## 1. RAW LAYER
Stores unmodified source data.

Tables:
- raw_site
- raw_investigator
- raw_study

---

## 2. CANONICAL LAYER
Standardized entity representation.

Tables:
- site
- investigator
- study

---

## 3. XREF LAYER
Links source records to golden records.

Tables:
- site_xref
- investigator_xref
- study_xref

Fields:
- source_id
- source_system
- golden_id
- match_confidence

---

## 4. GOLDEN LAYER
Final deduplicated entity.

Tables:
- site_golden
- investigator_golden
- study_golden

---

## 5. CONFIG LAYER
Controls system behavior:
- blocking_config
- feature_config
- model_config
- threshold_config
- survivorship_config
- source_registry