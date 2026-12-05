---
title: "EUDI Wallet Technical Standards"
section: "Learn"
draft: false
---

# EUDI Wallet Technical Standards

## 🌐 **W3C / VC Data Model**

Defines the underlying data structures for PID, attributes, and QEAAs that the Wallet stores and presents.

---

## 🏛 **ETSI Norms**

- **ETSI TS 119 462** — Security and technical requirements for Wallet implementations.

These norms connect legal assurance with technical behavior.

---

## 🔑 **OpenID4VC / OpenID4VP**

EUDI Wallets adopt:

- **OpenID4VCI** for credential issuance (PID, QEAA, diplomas).
- **OpenID4VP** for verifiable presentations.
- **SIOPv2** for authentication flows.

Wallets must support **presentation definitions**, **selective disclosure**, and **cryptographic proof formats** (SD-JWT VC, JSON-LD ZKPs).

---

## 🧩 **ISO Standards**

Relevant supporting standards include:

- **ISO/IEC 18013-5 (mDL)** is the foundational **mobile document standard (mdoc)** explicitly referenced for the technical specification of the EUDI Wallet's core data model, secure transport protocols (NFC/QR), and the implementation of **selective disclosure** (a key legal requirement for privacy).
- **ISO/IEC 23220 (Parts 1-4, specifically) (mobile document architectures)** provides standards for the **Digital Certificate** structure and revocation mechanisms integral to a robust **Credential Lifecycle Management (CLM)** within the Wallet ecosystem. This is critical for ensuring the ongoing trustworthiness and validity of stored credentials.
- **ISO/IEC 24760 (Identity Management)** defines the high-level **Identity and Attribute Management (IAM)** principles and vocabulary that underpin the Wallet's architecture, especially those related to the binding of a single **PID** to a set of verifiable attributes (QEAA)