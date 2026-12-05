---
title: "Identification Technical Standards"
section: "Learn"
draft: false
---

# Identification Technical Standards

### W3C / VC Data Model

W3C does not define identification directly but supports it through:

- Subject identifiers
- Credentials containing identifying attributes
- Verification relationships enabling presenters to prove attribute validity

Identification emerges as a workflow implemented on top of these primitives

## 🏛 ETSI Norms

Not defined directly; however, ETSI EN 319 401 and certificate standards specify how identity must be verified for certificate issuance, mapping identification to mandatory identity proofing steps.

## 🔑 OpenID4VC / OpenID4VP

Identification occurs when:

- The wallet presents attributes that allow a relying party to determine identity.
- A verifier requests PID or attributes sufficient for identification.

Protocols do not define “identification,” but they *implement it* by transporting verifiable data enabling identification.

## 🧩 ISO Standards

### **ISO/IEC 24760-1:2019**

"The process of determining the **identity** (or identities) that an **entity** has within a **domain**."