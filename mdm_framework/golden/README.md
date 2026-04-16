# Golden Layer

## Overview
The Golden Layer is the final stage of the MDM pipeline that produces a single authoritative record per entity cluster.

---

## Components

### 1. Conflict Resolver
Handles field-level resolution:
- latest record wins
- highest confidence wins
- non-null preference

---

### 2. Survivorship Engine
Applies business rules:
- source priority
- null handling
- enrichment signals

---

### 3. Golden Builder
Aggregates cluster records into final master entity.

---

### 4. Golden Orchestrator
Coordinates full golden record creation pipeline.

---

## Input
Clustered entity dataset with:
- cluster_id
- match_score
- source metadata

---

## Output
Golden entity tables:
- site_golden
- investigator_golden
- study_golden

---

## Key Principle
Golden record represents the best possible truth for an entity based on all available sources.