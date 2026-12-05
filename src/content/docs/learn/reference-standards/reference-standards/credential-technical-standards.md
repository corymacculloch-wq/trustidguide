---
title: "Credential Technical Standards"
section: "Learn"
draft: false
---

# Credential Technical Standards

### 🌐 W3C / VC Data Model

**Definition of verifiable credential**

A tamper-evident [credential](https://www.w3.org/TR/vc-data-model-2.0/#dfn-credential) whose authorship can be cryptographically verified. Verifiable credentials can be used to build [verifiable presentations](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-presentation), which can also be cryptographically verifiable.

### 🏛 ETSI Norms

- EN 319 411-1 defines requirements for identity proofing prior to credential issuance.
- EN 319 412-x defines attribute profiles.
- EN 319 411-2 applies to qualified certificates (specialized credentials).

### 🔑 OpenID4VC / OpenID4VP

Uses credentials as payload objects transported between:

- Issuer → Wallet → Verifier
    
    Protocols do not define credentials themselves—they define how they are requested, issued, and presented.
    

Key concepts include:

- Credential Issuance Request
- Credential Offer
- Presentation Definition
- Selectively disclosed credentials

### 🧩 ISO Standards

- ISO/IEC 24760 defines credential within identity management.
- ISO/IEC 29003 describes credential issuance after identity proofing.

### 📝 Version Notes

- eIDAS 2.0 introduces PID credential and QEAA structures.
- Delegated acts will specify exact attribute structures and verification requirements.