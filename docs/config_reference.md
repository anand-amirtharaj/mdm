# Configuration Reference

## Purpose
Defines all runtime behavior of MDM system.

---

## 1. Blocking Config
Controls candidate generation logic.

Types:
- exact
- prefix
- jaro
- soundex
- geo

---

## 2. Feature Config
Defines similarity features:
- name similarity
- address similarity
- geo distance
- embeddings

---

## 3. Threshold Config
Controls decision bands:
- match
- review
- reject

Rule:
reject ≤ review ≤ match

---

## 4. Model Config
Defines ML model behavior:
- xgboost
- lightgbm
- logistic regression

---

## 5. Survivorship Config
Defines golden record selection rules:
- latest
- source priority
- highest confidence
- non-null preference