---
title: "Claim Technical Standards"
section: "Learn"
draft: false
---

# Claim Technical Standards

## 🌐 W3C / VC Data Model

### **W3C Verifiable Credentials Data Model 2.0**

**Definition**

> An assertion made about a [subject](https://www.w3.org/TR/vc-data-model-2.0/#dfn-subjects).
> 

**Commentary**

- W3C treats claims at the level of **semantic meaning**, encoded inside the `credentialSubject` section of a VC. Claims can be complex structures (nested JSON).
- Claims support selective disclosure and cryptographic presentation.

### 🏛 ETSI Norms

- EN 319 412-x defines attribute profiles that appear as claims inside credentials.
- Identity proofing norms determine how claims must be validated for assurance.

### 🔑 OpenID4VC / OpenID4VP

- In OpenID4VCI, claims appear as **requested and delivered data items**, mapped to credential formats. In OpenID4VP, a verifier requests **specific claims**, and the wallet provides them via a verifiable presentation.

### 🧩 ISO Standards

- ISO/IEC 29100 (privacy framework) and ISO/IEC 18013-5 (mDL) implicitly use claims as **data elements** about individuals transmitted under controlled protocols.