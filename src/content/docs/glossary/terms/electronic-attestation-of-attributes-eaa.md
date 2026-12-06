---
title: "Electronic Attestation of Attributes (EAA)"
description: "Electronic Attestation of Attributes (EAA) is, in the context of eIDAS 2.0, an attestation in electronic form that enables specific attributes of a person or entity—such as age, qualifications, or professional status—to be authenticated."
section: "Glossary"
draft: true
---

# Electronic Attestation of Attributes (EAA)

Short Definition: Electronic Attestation of Attributes (EAA) is, in the context of eIDAS 2.0, an attestation in electronic form that enables specific attributes of a person or entity—such as age, qualifications, or professional status—to be authenticated.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attestation, Attributes, Claims, Trust Services, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 22, 2025
Next Review: June 21, 2026
Slug: glossary-electronic-attestation-of-attributes
Acronym: EAA

# 📘 Quick Overview

An [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) is an attestation in electronic form that enables specific [Attribute](/glossary/terms/attribute/)s of a person or entity - such as age, qualifications, or professional status - to be authenticated.

Electronic attestations of attributes allow people and organisations to prove specific facts about themselves online. They help reduce unnecessary data sharing by confirming only what is needed, aligning digital identity systems with data minimisation and proportionality.

---

## 🔗 Closely Related Terms

- [Attribute](/glossary/terms/attribute/) - A specific property or characteristic of a person or entity (for example, age, address, or licence).
- [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) — Used to identify a person; EAAs authenticate [Attribute](/glossary/terms/attribute/)s rather than identity as a whole.
- [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - An EAA issued under enhanced regulatory requirements by a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/).
- [Relying Party](/glossary/terms/relying-party/) — The entity that relies on an EAA to make an authorization or eligibility decision.

### 🔍 Difference in One Sentence

Electronic [Identification](/glossary/terms/identification/) answers "who are you", while an [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) answers "what can be confirmed about you".

## ❌ Common Misunderstandings

### Misconception #1 - EAAs identify a person

**Misunderstanding:** [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) identify a person.

**Reality:** They authenticate attributes about a person, not the person's identity itself.

### Misconception #2 - All EAAs are qualified

**Misunderstanding:** An [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) is always qualified.

**Reality:** Qualification depends on issuer status and compliance with enhanced regulatory requirements.

### Misconception #3 - EAAs grant rights

**Misunderstanding:** [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) grant rights by themselves.

**Reality:** They provide evidence that relying parties use to make authorization or eligibility decisions.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) is a legally recognised electronic attestation that enables relying parties to authenticate specific attributes about a subject.

### 🛠 Technical Meaning

Technically, an EAA is implemented as a digitally signed data object - often credential-like - that can be presented, verified, and selectively disclosed.

### 💬 Common / Industry Use

Often described as a **digital credential**, **attribute credential**, or **verifiable attribute**, even when legal qualification differs.

## 🧭 Multi-Level Abstraction

For this term, there is a useful distinction between concept, implementation, and instance levels.

### Concept-level meaning

A legal and technical mechanism for **trustworthy attribute sharing** without full identity disclosure.

### Implementation-level meaning

A signed electronic object containing attribute claims, metadata, and verification mechanisms, typically implemented using wallet and verifiable credential standards.

### Instance-level meaning

A specific attestation - such as "over 18", "licensed lawyer", or "resident of Member State X" - held in a wallet and presented to a service.

## 🧑‍💼 Role-Based Meaning

### Legal actor / regulatory role

- **Issuer** - Public authority, regulated entity, or trust service provider issuing the attestation.
- **Holder** - Person or entity to whom the attributes relate.
- **Relying Party** - Entity authenticating attributes for access, eligibility, or compliance.

### Technical actor / protocol role

- **Issuer** - Issues and cryptographically signs the attestation.
- **Holder** - Stores and presents the attestation, often via a wallet.
- **Verifier** - Validates authenticity, integrity, and status.

### Ecosystem actor

- Government agencies.
- Banks and regulated entities.
- Employers and licensing bodies.
- Digital service providers and online platforms.

## 🎨 Analogy & Contrasts

Think of an [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) as a **digitally signed letter from a trusted authority** confirming specific facts about you (for example, "this person is over 18"), which you can reuse in many places without always showing your full identity document. Unlike a traditional identity card, it is modular - different attestations can be combined or selectively disclosed depending on what a relying party needs.

---

# 🟦 Layer 1 - Meaning & Explanation

An [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) is an attestation in electronic form that enables specific [Attribute](/glossary/terms/attribute/)s of a person or entity - such as age, qualifications, or professional status - to be authenticated. If [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) are issued or validated by an organisation for remuneration in the EU, the issuer or validator must be a [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/).

Electronic attestations of attributes allow people and organisations to prove specific facts about themselves online. They help reduce unnecessary data sharing by confirming only what is needed, aligning digital identity systems with data minimisation and proportionality.

## 🧠 Memory Hook

Modular reusable trust elements.

## 💬 Super Simple Version

It is a digital proof that confirms something specific about you.

## ⭐ Why This Matters

- Enables data minimisation and privacy-preserving verification.
- Supports authorization, eligibility, and compliance decisions.
- Central to wallet-based digital identity systems in the EU.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Definition of electronic attestation of attributes**

[Article 3(44)](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of electronic attestation of attributes**

‘electronic attestation of attributes’ means an attestation in electronic form that allows attributes to be authenticated;

<aside>
💡

**Commentary**

- Definition
    
    At its core, an electronic attestation of attributes is **an attestation in electronic form**. As with other attestations under eIDAS, this signals that the legal function lies not in the data alone, but in a structured, integrity-protected statement issued by a trusted source. The attestation carries evidential weight because it is verifiable and attributable, not because it is merely asserted by the user.
    
    Doctrinally, electronic attestations of attributes translate the eIDAS concept of trust from identity-centric authentication to **contextual, purpose-bound authentication**. They allow legal trust to be expressed in granular, verifiable claims, aligning digital identity infrastructure with fundamental rights, usability, and cross-border interoperability.
    
- Allows attributes to be authenticated
    
    The defining feature is that the attestation **allows attributes to be authenticated**. "Attributes" are specific characteristics or qualities of a person - such as age, professional qualification, residency status, or entitlement - rather than the person’s full identity. Authentication here means confirming that the attribute is genuine, originates from an authoritative source, and has not been altered. Crucially, it does not require disclosure of the person’s complete identity unless necessary.
    
    Legally, this reflects a significant evolution in the eIDAS framework. Traditional authentication often relies on identifying *who* someone is; electronic attestations of attributes allow systems to authenticate *what is true about someone* for a particular purpose. This supports principles of **data minimisation and proportionality**, enabling relying parties to obtain only the information strictly necessary for a transaction.
    
- Significance - modular reusable trust elements
    
    Within the European Digital Identity Wallet architecture, EAAs function as **modular, reusable trust elements**. They can be combined with person identification data or used independently, selectively disclosed, and governed by embedded disclosure policies. This makes them central to user-centric digital identity, where trust is established through verified attributes rather than blanket identification.
    
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. Examples particularly relevant to EAAs include:

- **ETSI TS 119 461 / 462** - Policy and technical requirements for electronic attestations of attributes and their providers.
- **W3C Verifiable Credentials Data Model** - Common technical model for structured, signed attribute attestations.
- **OpenID4VC / OpenID4VP** - Protocols for issuing, presenting, and verifying attribute attestations.

---

# 🟨 Layer 3 — Technical Overview - How it Works

Electronic attestations of attributes are issued, held, and presented in controlled flows that separate **who you are** from **what can be confirmed about you**.

## 🔧 Example Architecture or Flow

```
Diagram - Issuer - Holder - Verifier

Attribute Issuer
     │ issues
     ▼
Electronic Attestation of Attributes
     │ held by
     ▼
Holder (Wallet)
     │ presents
     ▼
Relying Party (Verifier)

```

In practice, the issuer creates and signs the attestation, the holder stores it in a wallet, and the relying party verifies the signature, integrity, and status before making a decision.

## 📖 Example / Story

**Simple example**

A user proves they are over 18 to an online service by presenting an EAA issued by a government authority, without sharing their full date of birth or identity document.

**Advanced example**

A professional presents a qualified attestation confirming their licensed status to access a regulated financial platform across EU Member States. The platform verifies the attestation, checks its validity status, and logs the result for compliance, without storing more personal data than necessary.

---

# 🔎 Continue Learning

- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.
- [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - Qualified version of EAAs with enhanced legal guarantees.
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - Wallet environment where EAAs are issued, stored, and presented.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).