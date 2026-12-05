---
title: "Wallet Technical Standards"
section: "Learn"
draft: false
---

# Wallet Technical Standards

### 🌐 W3C / VC Data Model

Wallets rely on W3C identity standards:

- **Verifiable Credentials Data Model 2.0**
- **Verifiable Presentations**
- **Decentralized Identifiers (optional)**
- JSON-LD or JWT credential formats

Wallets present claims in standardized, verifiable structures.

### 🏛 ETSI Norms

Relevant documents include:

- **EN 319 401** — requirements for trust services
- **EN 319 411-1** — identity proofing rules for credential issuance
- **EN 319 412-x** — attribute and identifier profiles
- **TS 119 495** — wallet trust-list interactions (emerging)

ETSI standards shape how wallets use trust anchors, attribute profiles, and assurance levels.

### 🔑 OpenID4VC / OpenID4VP

Wallets must implement:

- **credential issuance** (OID4VC)
- **credential presentation** (OID4VP)
- **session negotiation**
- **authorization-style consent**
- **verifier-request specifications**

These protocols govern how wallets communicate with verifiers securely and interactively.

### 🧩 ISO Standards

Relevant ISO references:

- **ISO/IEC 24760 series** — identity management and vocabulary
- **ISO/IEC 29003** — identity proofing
- **ISO/IEC 18013-5** — mobile driver’s license (conceptual parallel, not identical)

ISO standards provide internationally harmonized identity terminology and assurance levels.