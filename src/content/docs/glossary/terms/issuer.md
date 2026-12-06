---
title: "Issuer"
description: "Issuer is the organization or authority that creates, signs, and provides digital Credentials containing verified Claims or Attributes about a subject."
section: "Glossary"
draft: true
---

# Issuer

Short Definition: Issuer is the organization or authority that creates, signs, and provides digital [Credential](/glossary/terms/credential/)s containing verified [Claim](/glossary/terms/claim/)s or [Attribute](/glossary/terms/attribute/)s about a subject.
Audience Level: Beginner → Intermediate
Category: Actors
Tags: Attributes, Claims, Credential, Identity, PID Issuer, Trust Services, Verifier, Wallet, eIDAS 2.0
Status: Draft
Jurisdiction: Global
Last Reviewed: December 6, 2025
Next Review: June 1, 2026
Slug: glossary-issuer

# 📘 Quick Overview

An [Issuer](/glossary/terms/issuer/) is an authority or organization that creates and digitally signs [Credential](/glossary/terms/credential/)s containing verified [Claim](/glossary/terms/claim/)s or [Attribute](/glossary/terms/attribute/)s about a subject. 

---

## 🔗 Closely Related Terms

The following terms are closely related to [Issuer](/glossary/terms/issuer/) and are often encountered together in digital identity systems.

- [Holder](/glossary/terms/holder/) - The person or entity to whom the credential is issued and who controls its use.
- [Verifier](/glossary/terms/verifier/) / Relying Party - The party that receives and relies on a credential issued by the Issuer.
- Identity Provider (IdP) - A broader role that may include issuing identifiers or credentials, but unlike an Issuer, an IdP primarily focuses on authentication rather than cryptographic attestation of claims.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - A regulated Issuer under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) authorized to issue certain qualified credentials with enhanced legal effects.
- [Credential](/glossary/terms/credential/) - The artifact created and signed by the [Issuer](/glossary/terms/issuer/).

### 🔍 Difference in One Sentence

An [Issuer](/glossary/terms/issuer/) **creates and attests** to the accuracy of claims in a credential, while a [Verifier](/glossary/terms/verifier/) **checks and relies on** those claims.

## ❌ Common Misunderstandings

### Misconception #1 - Always a government authority

**Misunderstanding:** An [Issuer](/glossary/terms/issuer/) must be a government authority.

**Reality:** Private entities may act as [Issuer](/glossary/terms/issuer/)s depending on the [Credential](/glossary/terms/credential/) type. Examples include banks issuing Know Your Customer (KYC) credentials or universities issuing diploma credentials.

### Misconception #2 - Guarantees perpetual truth

**Misunderstanding:** An [Issuer](/glossary/terms/issuer/) guarantees that attested information remains true forever.

**Reality:** An [Issuer](/glossary/terms/issuer/) attests to accuracy only at the time of issuance. Credentials are subject to revocation, suspension, and expiry as circumstances change.

## 🧩 Multiple Meanings

The term [Issuer](/glossary/terms/issuer/) has distinct meanings in legal, technical, and industry contexts.

### 🏛 Legal meaning

An [Issuer](/glossary/terms/issuer/) may be a legally accountable entity and may need to be authorized by governmental license to issue identity [Credential](/glossary/terms/credential/)s or [Attestation](/glossary/terms/attestation/)s, bearing responsibility for their accuracy, validity, and where applicable regulatory compliance.

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an [Issuer](/glossary/terms/issuer/) is often thought of as an [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) with respect to identification credentials themselves or a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) with respect to facts representing those identity credentials.

### 🛠 Technical meaning

An **Issuer** is a system or service that generates a [Credential](/glossary/terms/credential/), cryptographically signs it, and makes it available to a [Holder](/glossary/terms/holder/) using defined protocols.

### 💬 Common or industry use

People often conflate [Issuer](/glossary/terms/issuer/)s with:

- authentication providers
- KYC vendors
- data providers
- directory services

An [Issuer](/glossary/terms/issuer/) may or may not be the above. The determination rests on whether the entity signs and attests the contents of a [Credential](/glossary/terms/credential/) under a digital identity scheme.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

An [Issuer](/glossary/terms/issuer/) is a trusted authority that asserts facts about an identity or subject.

### Implementation-level meaning

A service that composes data into a [Credential](/glossary/terms/credential/), validates it, signs it, and makes it discoverable by [Verifier](/glossary/terms/verifier/)s.

### Instance-level meaning

A specific organization, such as a government registry or bank, issuing a particular [Credential](/glossary/terms/credential/) to a specific [Holder](/glossary/terms/holder/). Examples:

- 
- A university issuing diploma verifiable credentials
- A bank issuing a KYC confirmation verifiable credential
- A licensing board issuing a professional credential

## 🧑‍💼 Role-Based Meaning

The [Issuer](/glossary/terms/issuer/) role differs depending on context and actor.

### Legal or regulatory role

- 
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Issues qualified certificates, Qualified Electronic Attestation of Attributes (QEAA), or signatures.
- **Regulated private entity** - Issues sector-specific [Attestation](/glossary/terms/attestation/)s such as bank-issued attributes.

### Technical or protocol role

- **Issuer endpoint** - Generates and signs a [Credential](/glossary/terms/credential/).
- **Key holder** — Controls cryptographic signing keys used for issuance.

### Ecosystem actor

- Government agencies
- Banks and financial institutions
- Universities and professional bodies
- Trust service providers

## 🎨 Analogy & Contrasts

An [Issuer](/glossary/terms/issuer/) is like the institution that stamps and signs official documents with information about you such as a passport office, a university, or a licensing board.

Unlike a [Verifier](/glossary/terms/verifier/), which checks information, an [Issuer](/glossary/terms/issuer/) asserts information.

---

# 🟦 Layer 1 - Meaning & Explanation

An [Issuer](/glossary/terms/issuer/) is an organization or authority that creates and attests a digital [Credential](/glossary/terms/credential/). By issuing it, the [Issuer](/glossary/terms/issuer/) takes responsibility for the correctness of the information at issuance. Other parties rely on this trust when accepting the [Credential](/glossary/terms/credential/).

## 🧠 Memory hook

[Issuer](/glossary/terms/issuer/) = **who signed your digital document and stands behind it**.

## 💬 Super simple version

An [Issuer](/glossary/terms/issuer/) is the organization that creates and signs your digital [Credential](/glossary/terms/credential/)s.

## ⭐ Why this matters

- [Issuer](/glossary/terms/issuer/)s are the trust anchor in digital identity schemes.
- [Wallet](/glossary/terms/wallet/)s cannot function without [Issuer](/glossary/terms/issuer/)s.
- [Verifier](/glossary/terms/verifier/)s rely on [Issuer](/glossary/terms/issuer/) trust lists.

## 🔍 One sentence difference

[Issuer](/glossary/terms/issuer/) = **who attests facts**; [Verifier](/glossary/terms/verifier/) = **who checks them**.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

**Types of issuers**

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an [Issuer](/glossary/terms/issuer/) is often thought of as an [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) with respect to identification credentials themselves or a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) with respect to facts representing those identity credentials. That means, there are various [Issuer](/glossary/terms/issuer/)s under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/):

- [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/)
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Issue Qualified Electronic Attestation of Attributes (QEAA) and other regulated attestations.
- **Other credential issuers** - Others, such as Trust Service Providers.

## 📜 GDPR

**Commentary**

[Issuer](/glossary/terms/issuer/) processing personal data must ensure accuracy at issuance and provide mechanisms for correction or revocation, reinforcing issuer accountability.

## 🌐 Technical standards

See [Issuer Technical Standards](/learn/reference-standards/reference-standards/issuer-technical-standards/).

---

# 🟨 Layer 3 — Technical Overview - How it Works

Issuers perform a structured, repeatable life cycle.

---

## 1. Data collection and attribute verification

Sources may include:

- civil registry
- university database
- HR systems
- licensing databases
- background checks

Issuers must confirm attribute accuracy.

---

## 2. Identity proofing when needed

Some issuers, such as PID Issuers and QTSPs, must:

- verify identity documents
- check registries
- apply assurance-level procedures
- retain audit evidence

---

## 3. Credential construction

The issuer creates a verifiable credential with:

- subject identifier such as a [PID Alias](/glossary/terms/pid-alias/) or a decentralized identifier
- claims and attributes
- issuance metadata
- assurance level indicators
- status endpoint
- expiration date

---

## 4. Signing the credential

The [Issuer](/glossary/terms/issuer/) signs the [Credential](/glossary/terms/credential/) with a trusted private key.

Outputs:

- integrity
- authenticity
- non-repudiation

---

## 5. Publishing trust metadata

[Issuer](/glossary/terms/issuer/)s maintain:

- Decentralized Identifier (DID) documents
- JSON Web Key (JWK) sets
- trust list entries
- metadata endpoints
- revocation lists

This enables verifiers to discover trust anchors.

---

## 6. Issuance protocol execution

Using OpenID for Verifiable Credentials (OID4VC) or similar protocols:

- Wallet requests credential.
- Issuer authenticates subject.
- Issuer issues credential.
- Wallet stores it.

---

## 7. Revocation and status management

Issuers are responsible for:

- status lists
- revocation endpoints
- suspension logic
- expiration cycles

---

## Diagram - Trust triangle

```
        Issuer
          │
          │ issues (signed credential)
          ▼
        Holder (Wallet)
          │
          │ presents (proof)
          ▼
        Verifier

```

---

# 🔎 Continue Learning

- [Holder](/glossary/terms/holder/) - The role that stores and presents credentials issued by the Issuer.
- [Verifier](/glossary/terms/verifier/) - The role that checks credentials issued by the Issuer.
- [Credential](/glossary/terms/credential/) - The digital document that the Issuer creates and signs.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - A regulated type of issuer under eIDAS.
- 
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).