Purpose of this layer
Normalize raw CTMS + external source data
Convert heterogeneous source schemas → unified entity models
Prepare clean inputs for blocking + matching
Ensure consistency across:
Site
Investigator
Study# Canonical Layer

## Overview
The Canonical Layer standardizes raw ingestion data into unified entity models for Site, Investigator, and Study.

---

## Purpose
- Normalize multi-source CTMS data
- Enforce consistent schema across systems
- Prepare data for blocking and matching layers

---

## Entities

### 1. Site
Standard representation of clinical sites.

Key fields:
- site_id
- site_name
- address
- location fields

---

### 2. Investigator
Represents clinical investigators.

Key fields:
- investigator_id
- first_name
- last_name
- contact details

---

### 3. Study
Represents clinical trials or studies.

Key fields:
- study_id
- study_code
- therapeutic_area
- sponsor

---

## Input
Standardized ingestion output (post ingestion layer)

## Output
Clean canonical entity tables

---

## Key Responsibilities
- Case normalization (lowercasing names)
- Field standardization
- Schema alignment across sources
- Removing source-specific formatting

---

## What it does NOT do
- No deduplication
- No scoring
- No clustering

---

## Importance in Pipeline
Canonical layer is the foundation for:
- Blocking
- Feature generation
- ML matching
- Golden record creation