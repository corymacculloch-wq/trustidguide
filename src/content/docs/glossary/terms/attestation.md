---
title: "Attestation"
description: "Attestation is a statement—often cryptographically or legally signed—that confirms the truth or validity of one or more attributes or claims about a subject."
section: "Glossary"
draft: true
---

# Attestation

Short Definition: Attestation is a statement—often cryptographically or legally signed—that confirms the truth or validity of one or more attributes or claims about a subject.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attestation, Claims, Credential
Status: Draft
Jurisdiction: Global
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-attestation

# 📘 Quick Overview

An attestation is a signed or otherwise authoritative statement confirming that specific attributes or claims about a subject are accurate.

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), this is made concrete through electronic attestations of attributes (EAA) and qualified electronic attestations of attributes (QEAA), which turn claims about a subject into portable, high-assurance evidence that wallets and relying parties can verify and rely on.

---

## 🔗 Closely Related Terms

### 🔍 Difference in One Sentence

An attestation **verifies** a claim; a claim simply **states** it.

- [Claim](/glossary/terms/claim/) - The assertion of a fact; an attestation is that claim endorsed or confirmed by an issuer.
- [Attribute](/glossary/terms/attribute/) - The underlying data element about a subject; an attestation confirms that the attribute is accurate at a given time.
- [Credential](/glossary/terms/credential/) - A structured container that holds one or more attestations or claims, along with metadata and signatures.
- [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) and [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - Legally defined types of attestations under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) that carry specific legal effects and recognition.
- [Certificate](/glossary/terms/certificate/) - A specific type of attestation that typically binds a public key to an identity or attributes (for example, a website certificate or a qualified certificate for electronic signature).

---

## ❌ Common Misunderstandings

### Misconception #1: Any statement is an attestation

**Misunderstanding:** Any digital statement or data field about a person counts as an attestation.

**Reality:** An attestation requires an identifiable issuer that **accepts responsibility** for confirming the truth of specific attributes or claims.

### Misconception #2: Attestations and credentials are the same

**Misunderstanding:** An attestation is the same thing as a credential.

**Reality:** An attestation is the **substance of what is being vouched for**; a credential is the **container** that packages one or more attestations plus metadata and signatures.

### Misconception #3: Only governments can issue attestations

**Misunderstanding:** Only public authorities can issue valid attestations.

**Reality:** Many actors can issue attestations (for example, banks, employers, universities, QTSPs) as long as verifiers trust their role and evidence base.

### Misconception #4: Attestations never expire

**Misunderstanding:** Once issued, an attestation is always valid.

**Reality:** Attestations may be **time-bound, revocable, or superseded**, and verifiers must check status, validity period, and revocation sources.

---

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under eIDAS 2.0, an **electronic attestation of attributes** is a specific type of attestation in electronic form that allows attributes to be authenticated, and qualified versions (QEAA) issued by QTSPs benefit from harmonized legal effects across the EU.

### 🛠 Technical Meaning

From a technical perspective, an attestation is a **signed structure** (for example, JSON, ASN.1, CBOR, or a token format) in which an issuer cryptographically binds claims or attributes to a subject, with integrity protection and often additional constraints such as validity period, audience, and usage purposes.

### 💬 Common / Industry Use

In industry conversations, "attestation" is often used broadly to mean **any formal confirmation** of facts (for example, device attestation, identity proofing attestation, compliance attestation), whether or not it maps directly to a specific legal definition.

### 🧾 One Meaning or Several?

For this term, there is **one core idea** - a trusted party vouching for the truth of claims - but legal, technical, and industry contexts use different **formats, scopes, and assurance levels** depending on regulation and architecture.

---

## 🧭 Multi-Level Abstraction

## Concept-level meaning

At the concept level, an attestation is about **trust in information**: a recognizable party accepts responsibility for confirming that certain claims are true at a point in time.

## Implementation-level meaning

At the implementation level, an attestation is realised as a **signed data object** with schema, identifiers, timestamps, and status interfaces (for example, revocation lists, status endpoints, or trust lists).

## Instance-level meaning

At the instance level, an attestation is the **specific signed record** about an individual person, organization, device, or process (for example, a particular QEAA about a person's professional qualification stored in a wallet).

---

## 🧑‍💼 Role-Based Meaning

## Legal actor / regulatory role

- **Issuers** (for example, government ministries, universities, professional bodies) issue legally relevant attestations of attributes.
- **Trust Service Providers (TSPs and QTSPs)** may issue electronic attestations of attributes and qualified electronic attestations of attributes (QEAA), which carry EU-wide recognition when the provider is qualified.

## Technical actor / protocol role

- **Issuer:** Generates and signs the attestation based on evidence and internal rules.
- **Holder:** Stores the resulting credential or attestation and presents it under user control.
- **Verifier:** Validates the attestation (signature, status, constraints) and maps successful verification to an authorization or onboarding decision.

## Ecosystem actor

Banks, governments, employers, universities, professional associations, and wallet providers use attestations to support digital identity proofing, onboarding, and authorization workflows across ecosystems.

### Why this matters for different readers

- **Legal and policy readers** focus on which issuer is responsible for an attestation, under which framework it was issued, and how relying on it allocates or shifts liability.
- **Technical and architecture readers** focus on how attestations are modeled, signed, and exposed (for example, via status endpoints and trust lists) so that verification can be automated and robust across systems.

---

## 🎨 Analogy & Contrasts

Imagine you are trying to prove you are married to City Hall (the verifier).

| **Term** | **Analogy** | **Core Identity Function** |
| --- | --- | --- |
| [Claim](/glossary/terms/claim/) | "I am married to Alex Smith." | A simple, unverified statement of fact. |
| [Attestation](/glossary/terms/attestation/) | The minister's official signature on the registry book right after the ceremony. | A trusted party confirming the truth of a statement in the moment it happened. |
| [Credential](/glossary/terms/credential/) | The official marriage certificate you receive, which has the minister's signature, a seal, a serial number, and is issued by the state. | A durable, secure, portable document that packages the attested claim and is recognized as proof. |

---

# 🟦 Layer 1 - Meaning

An attestation is proof that a statement about a subject is true, given by a recognizable issuer that accepts responsibility for that confirmation.

In the [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) context, this general idea is implemented through electronic attestations of attributes (EAA) and qualified electronic attestations of attributes (QEAA), which are the regulated ways to turn claims into portable, high-assurance evidence.

It transforms a **claim** ("Alice is a resident") into **validated evidence** ("A trusted authority confirms Alice is a resident as of a particular date").

Attestations may be:

- formal (legal)
- cryptographic (technical)
- operational (system-level or process-level)

## 🧠 Memory Hook

A claim **says** something; an attestation **vouches** for it.

## 💬 Super Simple Version

An attestation is a **trusted and verifiable claim** about you, your organization, or your device.

## ⭐ Why This Matters

- Attestations underpin **digital trust** for identity, access, and authorization.
- eIDAS 2.0 relies heavily on **electronic attestations of attributes (EAA / QEAA)** to make attribute information portable and verifiable across borders.
- Credentials and wallets are only meaningful if someone **trustworthy has attested** to the underlying information.
- Verifiers make legal and business decisions (for example, onboarding, account opening, access rights) based on attested information.
- Interoperability across ecosystems depends on **standardized attestation structures and semantics**.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

Under eIDAS 2.0, the most relevant concept is the **electronic attestation of attributes**.

### **Definition of electronic attestation of attributes**

**Article 3(44)**

‘electronic attestation of attributes’ means an attestation in electronic form that allows attributes to be authenticated;

**Commentary**

- The definition focuses on **form (electronic)** and **function (authentication of attributes)**, rather than prescribing a specific data format.
- In the broader EUDI Wallet framework, electronic attestations of attributes are expected to be **wallet-compatible, portable, and machine-verifiable**, supporting cross-border recognition.
- Qualified electronic attestations of attributes (QEAA) issued by QTSPs benefit from **enhanced legal effects and presumptions**, similar in spirit to qualified certificates and qualified electronic signatures.
- The definition is **technology-neutral**, allowing implementations using verifiable credentials, certificates, tokens, or other signed data structures, as long as they enable reliable attribute authentication.

## 📜 Other Laws

Many sectoral and national frameworks use the idea of **attestation** (for example, professional qualifications, tax status, residence certificates), even if they do not define the term explicitly. In practice, these regimes often:

- Specify **who may act as an issuer** (for example, a bar association or ministry).
- Describe the **conditions and evidence** needed before an attestation can be issued.
- Set rules on **validity periods, revocation, and liability** when information is incorrect or outdated.

## 🌐 Technical Standards

See [Attestation Technical Standards](/learn/reference-standards/reference-standards/attestation-technical-standards/) for a curated list of relevant standards.

In technical standards and specifications:

- W3C Verifiable Credentials do not define "attestation" as a separate object, but a verifiable credential can be viewed as **a set of claims attested by an issuer through a digital signature**.
- FIDO and WebAuthn use **attestation statements** to prove properties of authenticators and devices (for example, model, manufacturer, security properties).
- Various security and certification standards (for example, Common Criteria profiles, ETSI standards for QTSPs) describe how **evidence and assurance** are used to justify issuing an attestation.

---

# 🟨 Layer 3 — Technical Overview - How it Works

From a technical standpoint, an attestation is typically a **signed data structure** that:

- identifies the **issuer** and sometimes the **attested subject**
- encodes one or more **claims or attributes**
- includes **validity information** (for example, issuance time, expiry, conditions)
- is protected by a **digital signature** or equivalent mechanism
- can be checked against **trust lists or status services**

### 🔧 Example Architecture

### Diagram - Process flow

```
Person
   ↓ provides evidence
Issuer / Identity Provider
   ↓ validates and issues attestation
Attestation (possibly inside a credential)
   ↓ stored in
Wallet or Credential Store
   ↓ presented to
Verifier (online service)

```

### Diagram - Issuer-holder-verifier

```
Issuer ──issues──► Attestation / Credential ──held by──► Holder ──presents──► Verifier

```

### Diagram - Subset relationship (attestation inside credential)

```
┌──────────────────────────────┐
│          Credential          │
│   ┌────────────────────────┐ │
│   │       Attestation      │ │
│   └────────────────────────┘ │
└──────────────────────────────┘

```

### 📖 Example / Story

**Simple example:**

Alice says "I am 29" - this is a **claim**.

Her government issues a digitally signed statement confirming her date of birth and current age - this is an **attestation** that can be independently verified.

**Advanced example:**

Alice uses her EUDI Wallet to present a PID-derived attestation to a cross-border public service:

- A QTSP or authorized issuer signs that her name, date of birth, and citizenship were verified against authoritative registers.
- The attestation is packaged in a wallet-compatible credential, with status and revocation interfaces.
- The verifier checks the signature, trust list, and any applicable constraints (for example, purpose, audience, expiry) before granting access.

---

# 🔎 Continue Learning

- [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - Explores the qualified, legally privileged form of electronic attestation of attributes under eIDAS 2.0.
- [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) - Baseline concept that shows how attestations operate as regulated credentials.
- [Credential](/glossary/terms/credential/) - Shows how attestations and claims are packaged into reusable, verifiable documents.
- [Attribute](/glossary/terms/attribute/) - Clarifies the distinction between raw facts and the attestations that vouch for them.
- [Reference Standards](/learn/reference-standards/) - Provides a wider map of standards relevant to identity, credentials, and attestations.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).