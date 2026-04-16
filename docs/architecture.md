# UBIX MDM Platform Architecture

## Overview
This platform is a metadata-driven Master Data Management (MDM) system designed for entity resolution across CTMS-like data sources.

It supports:
- Multi-source ingestion
- Canonical entity modeling (Site, Investigator, Study)
- Hybrid matching (ML + rules)
- Graph-based clustering
- Golden record generation
- Full auditability

---

## Core Layers

### 1. Source Layer
Raw data from CTMS, CROs, hospitals, APIs.

### 2. Raw Layer
Immutable ingestion layer preserving original records.

### 3. Canonical Layer
Standardized entity representation:
- site
- investigator
- study

### 4. Feature Layer
Similarity and embedding features for matching.

### 5. Matching Layer
Hybrid system:
- rule-based matching
- ML scoring model

### 6. Blocking Layer
Candidate generation to reduce O(N²) comparisons.

### 7. Clustering Layer
Graph-based connected components for entity grouping.

### 8. Golden Layer
Survivorship-based final entity record.

### 9. XREF Layer
Mapping between source records and golden records.

---

## Execution Flow

Source → Raw → Canonical → Blocking → Matching → Clustering → Golden → XREF

---

## Key Principles
- Config-driven execution
- No hardcoded business logic
- Scalable to millions of records
- Multi-source aware entity resolution