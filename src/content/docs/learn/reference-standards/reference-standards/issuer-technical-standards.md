---
title: "Issuer Technical Standards"
section: "Learn"
draft: false
---

# Issuer Technical Standards

### 🌐 W3C / VC Data Model

The Issuer is:

> The entity that creates a verifiable credential and signs it.
> 

Key responsibilities:

- sign with controlled private keys
- expose public keys via DID Documents or JWKs
- maintain credential schemas
- maintain revocation mechanisms

### 🏛 ETSI Norms

Issuers (especially PID Issuers and QTSPs) must follow:

- **EN 319 401:** trust service baseline
- **EN 319 411-1:** identity proofing and credential issuance
- **EN 319 412-x:** attribute profiles

### 🔑 OpenID4VC / OpenID4VP

Defines how issuers:

- authenticate holders
- deliver credentials
- publish metadata
- coordinate with wallets

### 🧩 ISO Standards (If applicable)

ISO/IEC 24760 and ISO/IEC 29115 provide vocabulary and assurance definitions for issuer responsibilities.