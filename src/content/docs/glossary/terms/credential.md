---
title: "Credential"
description: "Credential is evidence containing claims that asserts specific attributes, qualifications, or rights about a subject."
section: "Glossary"
draft: false
---

# Credential

Short Definition: Credential is evidence containing claims that asserts specific attributes, qualifications, or rights about a subject.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attestation, Claims, Credential, Foundational Concepts, Identity Data, Verifiable Credential
Status: Reviewed
Jurisdiction: Global
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-credential

# 📘 Quick Overview

A credential is evidence containing [Claim](/glossary/terms/claim/)s that assert specific attributes, qualifications, or rights about a subject.

In the context of [W3C Verifiable Credentials Data Model v2.0](/learn/legal-sources/primary-sources/w3c-verifiable-credentials-data-model-v2-0/), a credential is defined as a set of one or more claims made by the same entity.

---

## 🔗 Closely Related Terms

- [Attribute](/glossary/terms/attribute/) - A fact about a subject; a credential contains attributes.
- [Claim](/glossary/terms/claim/) - An attribute or statement inside a credential.
- [Attestation](/glossary/terms/attestation/) - A signed assertion by an issuer that validates one or more attributes.
- Verifiable credential - A credential that can be cryptographically verified using open standards.
- [Identifier](/glossary/terms/identifier/) - A label referencing a subject, but not evidence on its own.

### 🔍 Difference in One Sentence

A credential is a container of attested attributes, while an identifier is only a reference to the subject.

---

## ❌ Common Misunderstandings

### Misconception #1 - Same as identifier

**Misunderstanding** - A credential and an identifier are the same thing.

**Reality** - An identifier only points to a subject, while a credential carries evidence and attributes about that subject.

### Misconception #2 - Always proves identity

**Misunderstanding** - Any credential automatically proves legal identity.

**Reality** - A credential may carry many kinds of attributes; it proves only what the issuer has actually validated and attested.

### Misconception #3 - Passwords are enough

**Misunderstanding** - Username and password are sufficient credentials for high assurance use cases.

**Reality** - Login secrets are low assurance and do not, on their own, convey authoritative attributes like age, citizenship, or professional status.

### Misconception #4 - Holder is the trust anchor

**Misunderstanding** - Trust is placed mainly in the person presenting the credential.

**Reality** - Trust is primarily placed in the issuer and in the technical verification of the credential, not in the holder.

---

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

A credential is often a legally recognized document or record attesting to identity, qualifications, or rights, such as a passport, identity card, licence, or diploma. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) credentials are formalized through electronic attestations of attributes and qualified electronic attestations of attributes, which have cross-border legal effect in the EU.

### 🛠 Technical Meaning

From a technical perspective, a credential is a structured data object (for example, JSON, XML, ASN.1, or CBOR) that contains claims about a subject, metadata, and often cryptographic proof. Typical examples include verifiable credentials, JSON Web Tokens, and X.509 certificates.

### 💬 Common / Industry Use

In everyday use, people sometimes use credential to mean login details such as username and password. While these are technically credentials, they usually do not contain rich, authoritative attributes and are weaker evidence than formally issued identity or attribute credentials.

### 🧾 One Meaning or Several?

For this term, there is one core idea - a credential is evidence containing claims about a subject - but legal, technical, and industry communities emphasize different formats and assurance levels.

---

## 🧭 Multi-Level Abstraction

## Concept-level meaning

At concept level, a credential is evidence of truth about a subject that can be inspected, compared, and relied on.

## Implementation-level meaning

At implementation level, a credential is a data structure that can be issued, stored, presented, and verified using specific protocols, formats, and cryptographic mechanisms.

## Instance-level meaning

At instance level, a credential is a particular object about a particular subject, such as a specific student card, a specific professional licence, or a specific PID credential in an EUDI wallet.

---

## 🧑‍💼 Role-Based Meaning

## Legal actor / regulatory role

Issuers such as governments, universities, professional bodies, and qualified trust service providers issue credentials that can create or evidence legal rights and obligations. Lawyers and regulators care which issuer stands behind a credential, under which framework it was issued, and when relying on it shifts or shares liability.

## Technical actor / protocol role

In protocol terms, issuers publish keys and issue credentials, holders store and present credentials or derived presentations, and verifiers validate signatures, issuer keys, disclosed attributes, and status information, including selective disclosure flows.

## Ecosystem actor

In ecosystem design, credentials support onboarding, eligibility checks, proof of status, regulatory compliance, and cross-border recognition for banks, public services, employers, and online platforms.

---

## 🎨 Analogy & Contrasts

Imagine you are trying to prove you are married to a city office.

- A claim is the statement - I am married to Alex Smith.
- An attestation is the officiant and registrar signing the marriage record.
- A credential is the official marriage certificate you take away, which packages the attested claim with a seal, signatures, and a serial number so that anyone can later rely on it.

This illustrates that a credential is a durable, portable container of attested claims, not just the underlying statement.

---

# 🟦 Layer 1 - Meaning

A credential is proof about a subject issued by someone who is trusted to make that statement. It might confirm identity, qualifications, rights, or other attributes. In digital systems, credentials allow services to trust information about users or organisations without directly contacting the original issuer every time.

## 🧠 Memory Hook

A credential is a portable envelope of trusted facts about a subject.

## 💬 Super Simple Version

A credential is a package of verified information about someone or something.

## ⭐ Why This Matters

- Credentials provide the backbone of digital trust.
- They enable selective disclosure of attributes instead of sharing full identity data.
- They support cross-border and cross-sector interoperability.
- They allow verifiers to check proof without contacting issuers in real time.
- They are a core building block of eIDAS 2.0 wallet ecosystems and many other digital identity frameworks.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

Under eIDAS 2.0 the generic term credential is not defined directly, but the regulation defines electronic attestations of attributes and qualified electronic attestations of attributes as regulated types of electronic credentials.

### **Definition of electronic attestation of attributes**

**Article 3(44) - Definitions**

‘electronic attestation of attributes’ means an attestation in electronic form that allows attributes to be authenticated;

### **Definition of qualified electronic attestation of attributes**

**Article 3(45) - Definitions**

‘qualified electronic attestation of attributes’ means an electronic attestation of attributes which is issued by a qualified trust service provider and meets the requirements laid down in Annex V;

**Commentary**

Electronic attestations of attributes and qualified electronic attestations of attributes function as regulated credentials. They allow attributes to be authenticated in a way that has harmonised legal effect across member states. When a qualified trust service provider issues a qualified electronic attestation of attributes, the provider is subject to specific supervision and liability rules, and relying parties can treat the credential as high assurance evidence under eIDAS 2.0.

## 📜 Other Laws

For many use cases, sectoral or national laws define particular credential types, such as electronic driving licences, professional cards, or residence permits. These instruments typically specify who may act as issuer, which attributes must be included, and in which contexts the credential must be accepted.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards.

Some examples that commonly shape credential design are:

- **W3C Verifiable Credentials Data Model** - defines a data model for verifiable credentials and presentations, including subjects, issuers, claims, and proofs. A Credential is defined under this reference standard as a set of one or more claims made by the same entity.
- **ETSI EN standards for trust services** - specify how qualified trust service providers issue and manage certain credential types in the EU trust services framework.
- **IETF specifications for tokens and certificates** - for example, JSON Web Tokens and X.509 certificates, which define widely used credential formats in web security and access control.

---

# 🟨 Layer 3 — Technical Overview - How it Works

Technically, a credential contains at least the following elements:

1. Subject - who or what the credential is about.
2. Claims - the attributes or statements being asserted.
3. Issuer - who created and signed the credential.
4. Proof - cryptographic material (such as a signature) used to verify integrity and authenticity.
5. Status - information and mechanisms for revocation, expiration, or suspension.
6. Metadata - schema, purpose, validity period, and other context.

Different technical communities implement credentials using different formats, but the underlying structure is similar.

For relying parties, what matters is not only what the credential says, but how it was issued, how strongly it is bound to the subject, and how its status can be checked over time. This is where assurance levels, revocation mechanisms, and audit trails come in.

## 🔧 Example Architecture

### Diagram Type 1 - Process Flow

```
Issuer
   ↓ creates and signs
Credential
   ↓ is stored by
Holder (for example, in a wallet)
   ↓ presents to
Verifier (service or relying party)
   ↓ verifies signature, issuer, and status
Decision - grant or deny access, rights, or service

```

### Diagram Type 2 - Issuer-Holder-Verifier

```
Issuer ──issues──► Credential ──held by──► Holder ──presents──► Verifier

```

### Diagram Type 3 - Subset Relationship (claims inside credential)

```
┌──────────────────────────────┐
│          Credential          │
│   ┌────────────────────────┐ │
│   │         Claims         │ │
│   └────────────────────────┘ │
└──────────────────────────────┘

```

## 📖 Example / Story

Simple example - A student card showing your name, university, and validity date is a credential. The university, acting as issuer, vouches that you are currently enrolled. You can present that card to libraries and services that rely on it without the university being contacted every time.

Advanced example - Alice holds a PID credential and several attribute credentials in an EUDI wallet. When opening a bank account online, she presents a minimal set of attributes from her credentials, such as name, date of birth, and residency. The bank verifies the credentials by checking signatures, issuer keys, and status lists. When buying age-restricted goods, Alice presents only an over 18 attribute derived from a credential, allowing the verifier to confirm eligibility without learning her full date of birth.

---

# 🔎 Continue Learning

- [Claim](/glossary/terms/claim/) - how individual statements sit inside a credential.
- [Attestation](/glossary/terms/attestation/) - how trusted parties confirm that a claim is true.
- [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - regulated high assurance credential type under eIDAS 2.0.
- [Wallet](/glossary/terms/wallet/) - how credentials are stored, managed, and presented.
- [Reference Standards](/learn/reference-standards/) - background on technical specifications for credentials.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).