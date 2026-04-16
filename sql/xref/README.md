# XREF Layer (Cross-Reference / Identity Resolution)

## Overview

The XREF layer maps:
- source records
- canonical entities
- golden records

It forms the **identity resolution backbone** of the MDM system.

---

## Purpose

- Resolve duplicates across sources
- Maintain identity graph
- Track match decisions
- Store cross-source mappings

---

## Tables

### 1. site_xref / investigator_xref / study_xref
Maps:
- source → canonical → golden

---

### 2. xref_conflicts
Stores:
- unresolved matches
- conflicting records
- manual review cases

---

### 3. xref_graph_edges
Represents:
- entity relationships
- graph-based clustering
- identity network

---

## Architecture Role
