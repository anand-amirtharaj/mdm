# Blocking Layer

## Overview
The Blocking Layer is responsible for reducing the search space for entity matching in the MDM system.

Instead of comparing every record with every other record (O(N²)), blocking generates a filtered set of candidate pairs that are likely matches.

---

## Purpose
- Reduce computational complexity
- Improve matching efficiency
- Eliminate clearly irrelevant comparisons
- Support CTMS-scale datasets

---

## Supported Strategies

### 1. Exact Blocking
Matches on exact field equality.

Example:
- source_id
- investigator_id

---

### 2. Prefix Blocking
Matches based on prefix similarity.

Example:
- first 3 characters of name

---

### 3. Soundex Blocking
Phonetic similarity matching for names.

Useful for:
- investigator names
- site names

---

### 4. Geo Blocking
Spatial proximity-based matching using latitude/longitude.

Example:
- within 10 km radius

---

## Input
Canonical entity DataFrame

## Output
Candidate pairs DataFrame

---

## Key Design Principle
Blocking does NOT decide matches — it only generates candidates for downstream ML + rule-based scoring.

---

## Configuration Driven
All blocking logic is controlled via:
- blocking_config table

No hardcoded business logic allowed.