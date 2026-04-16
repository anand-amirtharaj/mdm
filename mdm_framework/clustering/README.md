# Clustering Layer

## Overview
The Clustering Layer groups matched entity pairs into unified clusters representing the same real-world entity.

---

## Purpose
- Convert pairwise matches into entity groups
- Resolve transitive relationships
- Prepare input for golden record generation

---

## Input
Matched pairs from Matching Layer:
- source_id A
- source_id B
- match_score
- match_type

---

## Output
Clusters:
- cluster_id
- node (source_id)

---

## Core Concept

If:
- A matches B
- B matches C

Then:
- A, B, C belong to same cluster

---

## Techniques Used

### 1. Graph-Based Clustering
- Nodes = source records
- Edges = matches
- Connected components form clusters

---

### 2. Union-Find (optional alternative)
Efficient for smaller datasets or streaming use cases

---

## Key Responsibilities
- Build entity relationship graph
- Resolve indirect matches
- Assign cluster IDs
- Feed golden record builder

---

## What it does NOT do
- No ML scoring
- No feature generation
- No survivorship logic

---

## Downstream Dependency
Feeds:
- Golden Record Engine