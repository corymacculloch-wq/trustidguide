---
title: "Electronic Signature Technical Standards"
section: "Learn"
draft: false
---

# Electronic Signature Technical Standards

## 🌐 W3C / VC Data Model

### **Verifiable Credentials Data Model v2.0**

W3C does not redefine “electronic signature” legally; it provides **technical signature primitives**.

## 🏛 ETSI Norms

### **ETSI EN 319 102-1 / ETSI TS 119 102-2**

Signature formats for AdES and QES (XAdES, CAdES, PAdES).This standard operationalizes the eIDAS trust framework for signatures.

### **ETSI EN 319 401 / 411**

Requirements for QTSPs issuing qualified certificates. This standard operationalizes the eIDAS trust framework for signatures.

### **ETSI EN 319 412**

Certificate profiles for signatories. This standard operationalizes the eIDAS trust framework for signatures.

## 🔑 OpenID4VC / OpenID4VP

### OpenID4VC / OpenID4VP

Electronic signatures appear in:

- **Presentation signing** (holder uses private keys)
- **Credential issuance** (issuer signs VCs)
- **Challenge-response authentication**

The EUDI Wallet incorporates electronic signature capabilities for:

- Signing transactions
- Generating verifiable presentations
- Creating legally binding QES (through QTSP integration)

## 🧩 ISO Standards

- **ISO/IEC 14533** — Long-term signature profiles.
- **ISO/IEC 15408 (Common Criteria)** — Evaluation of secure signature creation devices.
- **ISO/IEC 18031 / 18033** — Cryptographic random generation & algorithms.