# XREF Layer (Cross Reference System)

## Overview

The XREF layer is the **identity backbone of the MDM system**.  
It maintains mappings between source records and golden records across all CTMS entities.

---

## Core Purpose

- Maintain source → golden identity mapping
- Resolve incoming records to existing identities
- Detect and fix identity conflicts
- Ensure cross-source consistency
- Provide audit-ready lineage of identity resolution

---

## Components

### 1. Entity Builders
- investigator_xref_builder
- site_xref_builder
- study_xref_builder

Responsible for generating entity-specific mappings.

---

### 2. Writer
Handles persistence into Delta tables:

- insert new mappings
- upsert existing mappings
- maintain idempotency

---

### 3. Resolver
Used during ingestion/runtime:

- resolves source_id → golden_id
- prevents duplicate cluster creation
- supports real-time lookup

---

### 4. Conflict Manager
Ensures data integrity:

- detects multiple golden mappings for same source
- resolves inconsistencies
- applies survivorship rules for identity

---

## Data Model
