---
title: "Verifier"
description: "Verifier is an organization or entity that requests, receives, and evaluates a presentation of digital credentials to determine whether they are valid, authentic, and satisfy the requirements of a transaction or service."
section: "Glossary"
draft: true
---

# Verifier

Short Definition: Verifier is an organization or entity that requests, receives, and evaluates a presentation of digital credentials to determine whether they are valid, authentic, and satisfy the requirements of a transaction or service.
Audience Level: Beginner
Category: Actors
Tags: Verification, Verifier
Status: Draft
Jurisdiction: Global
Last Reviewed: December 6, 2025
Next Review: June 1, 2026
Slug: glossary-verifier

# 📘 Quick Overview

A [Verifier](/glossary/terms/verifier/) is the organization or authority that requests, receives, and evaluates a presentation of digital credentials to determine whether they are valid, authentic, and satisfy the requirements of a transaction or service.

---

## 🔗 Closely Related Terms

- [Issuer](/glossary/terms/issuer/) - The entity that originally created and signed the [Credential](/glossary/terms/credential/) being verified.
- The person or entity presenting the [Credential](/glossary/terms/credential/) to the [Verifier](/glossary/terms/verifier/).
- Relying party - The legal or business actor that makes a decision based on the verification outcome.
- [Wallet](/glossary/terms/wallet/) - The [Holder](/glossary/terms/holder/) tool for constructing presentations.
- [Trust Services](/glossary/terms/trust-services/) - In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), providers of [Trust Services](/glossary/terms/trust-services/) act as validators of certificates.

## ❌ Common Misunderstandings

### Misconception #1 - Verifiers are legal decision-makers

**Misunderstanding:** A [Verifier](/glossary/terms/verifier/) makes the final legal decision about whether to rely on a credential.

**Reality:** The [Verifier](/glossary/terms/verifier/) performs technical checks. The relying party is the legal decision-maker that bears responsibility for acting on the verification outcome.

### Misconception #2 - Verifiers assert truth

**Misunderstanding:** A [Verifier](/glossary/terms/verifier/) guarantees that credential claims are factually accurate.

**Reality:** A [Verifier](/glossary/terms/verifier/) checks assertions made by an [Issuer](/glossary/terms/issuer/). It validates cryptographic integrity, issuer trust, and revocation status, but does not independently verify the underlying facts.

### Misconception #3 - Verifiers need full identity

**Misunderstanding:** A [Verifier](/glossary/terms/verifier/) must know the complete identity of a [Holder](/glossary/terms/holder/) to perform verification.

**Reality:** A [Verifier](/glossary/terms/verifier/) only needs to verify what is presented in the credential. Selective disclosure and zero-knowledge proofs allow verification without revealing full identity.

### Misconception #4 - Verifier maps directly to eIDAS 2.0

**Misunderstanding:** The term [Verifier](/glossary/terms/verifier/) is a defined legal role under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

**Reality:** [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) uses the concepts of validation and [Trust Services](/glossary/terms/trust-services/) instead. In the [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) context, [Verifier](/glossary/terms/verifier/) is best understood as a technical function within the validation process, not a distinct legal actor.

## 🧩 Multiple Meanings

### 🏛 Legal meaning

The term [Verifier](/glossary/terms/verifier/) does not map neatly within [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/). The concepts of validation and [Trust Services](/glossary/terms/trust-services/) are relevant in the context of verifications. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the [Verifier](/glossary/terms/verifier/) is best thought of as a technical or operational function through which a person on behalf of a relying party examines electronic evidence such as credentials or signatures to determine whether legal requirements for reliance are met.

### 🛠 Technical meaning

A [Verifier](/glossary/terms/verifier/) is a software component or service endpoint that validates cryptographic proofs, signatures, status information, and protocol compliance for a presented credential.

### 💬 Common or industry use

Often used interchangeably with relying party, though this conflation obscures legal responsibility.

## 🧭 Multi-Level Abstraction

The term exists at multiple abstraction layers.

### Concept-level meaning

A trust-checking function that determines whether digital evidence can be relied upon.

### Implementation-level meaning

A verification engine that validates signatures, issuer trust, revocation status, and presentation integrity.

### Instance-level meaning

A specific service endpoint verifying a specific credential presentation in a live transaction.

## 🧑‍💼 Role-Based Meaning

The [Verifier](/glossary/terms/verifier/) role differs depending on perspective.

### Legal actor or regulatory role

- **Trust Service Provider** - Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a provider of [Trust Services](/glossary/terms/trust-services/) may perform functions of a [Verifier](/glossary/terms/verifier/) when it validates electronic signatures, certificates for electronic signatures and seals, certificates for website authentication, or electronic attestations of attributes.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) may perform functions of a [Verifier](/glossary/terms/verifier/) when it issues a qualified certificate or a qualified electronic attestation of attributes. This is because a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) is required to verify identity and specific attributes that are the subject of attestations ([Article 24 - Requirements for qualified trust service providers](/learn/legal-sources/primary-sources/eidas-2-0/)).

### Technical actor or protocol role

- **Trust resolver** - Resolves issuer trust lists, certificates, or status information.

### Ecosystem actor

- Banks and financial institutions
- Government service portals
- Online platforms accepting credentials

## 🎨 Analogy & Contrasts

A [Verifier](/glossary/terms/verifier/) is like a bouncer checking an ID.

They do not make the ID, and they do not own the ID. Their job is to check whether the ID is trustworthy and whether it satisfies the entry rules.

# 🟦 Layer 1 - Meaning & Explanation

A [Verifier](/glossary/terms/verifier/) is a non-legal term used to describe a participant in a digital identification scheme that checks whether a [Credential](/glossary/terms/credential/) or presentation is trustworthy and suitable for a specific purpose. The verifier relies on trusted issuers, enforces verification rules, and ultimately decides whether to accept or reject a credential at the technical level.

In the legal context, a [Verifier](/glossary/terms/verifier/) is best thought of as a technical function and part of the validation process such as validation of certificates, signatures, or attestations rather than as a distinct legal role.

## 🧠 Memory hook

**Verifier = the trust checker.**

## 💬 Super simple version

The verifier checks whether a credential is genuine and acceptable.

---

# 🟥 Layer 2 - Legal & Standards References

Under eIDAS 2.0, verification and validation activities are distributed across several roles and mechanisms rather than being assigned to a single legal actor called verifier.

## 📜 eIDAS and eIDAS 2.0

### Validation mechanism

**Article 5a(8)**

Validation mechanism

Member States shall provide validation mechanisms free-of-charge, in order to:

(a)

ensure that the authenticity and validity of European Digital Identity Wallets can be verified;

(b)

allow users to verify the authenticity and validity of the identity of relying parties registered in accordance with Article 5b.

### Requirements for qualified trust service providers

**Article 24**

**Verification**

When issuing a qualified certificate or a qualified electronic attestation of attributes, a qualified trust service provider shall verify the identity and, if applicable, any specific attributes of the natural or legal person to whom the qualified certificate or the qualified electronic attestation of attributes is to be issued.

<aside>
💡

**Commentary**

[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) requires [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) to perform certain functions that are commonly thought of as performed by verifiers.

</aside>

### 🌐 Technical standards

- See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition.

---

# 🟨 Layer 3 - Technical Overview - How it Works

A [Verifier](/glossary/terms/verifier/) is implemented as a technical verification service that evaluates whether a presented credential or evidence satisfies both cryptographic and policy requirements.

### Protocol and cryptographic checks

- Validate issuer signature.
- Confirm credential status such as revocation or suspension.
- Validate presentation signature.
- Check holder binding.
- Evaluate schema compliance.
- Validate zero-knowledge proofs where applicable.

### Policy checks

- Apply a verification policy that defines minimum requirements.
- Check attestation type or assurance level requirements.
- Apply sector-specific or regulatory rules.

### Technical flow - OID4VP example

```
Diagram - End-to-end verification flow with OID4VP

Verifier → sends presentation request
Holder or wallet → constructs verifiable presentation (VP)
Holder → signs VP for holder binding
Holder → returns VP to verifier
Verifier → validates proofs, signatures, issuer trust chain
Verifier → applies verification policy → Accept or reject
```

The verification outcome then becomes input to the relying party decision about whether to proceed with the transaction.

---

# 🔎 Continue Learning

- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Understand the issuer role that verifiers must trust.
- [Trust Services](/glossary/terms/trust-services/) - Learn about the broader ecosystem of trust mechanisms.
- [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) - Explore the regulatory framework governing verification.
- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).