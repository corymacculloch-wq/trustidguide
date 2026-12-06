---
title: "Claim"
description: "Claim is an assertion about a subject, typically expressing an attribute or fact, which may or may not be verified."
section: "Glossary"
draft: true
---

# Claim

Short Definition: Claim is an assertion about a subject, typically expressing an attribute or fact, which may or may not be verified.
Audience Level: Beginner
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Claims, Credential, Identity Proofing
Status: Draft
Jurisdiction: Global
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-claim

# 📘 Quick Overview

A claim is an assertion about a subject—such as a name, age, or qualification—made by one party ([Issuer](/glossary/terms/issuer/))  that may or may not be verified.

---

## 🔗 Closely Related Terms

### 🔍 Difference in One Sentence

A claim is a single asserted fact; attributes are the underlying facts, and credentials are the containers that package and protect multiple claims.

- [Attribute](/glossary/terms/attribute/) - A fact or data point about a subject; a claim is the statement that this attribute has a particular value.
- [Credential](/glossary/terms/credential/) - A digitally signed, tamper-evident container that holds a set of one or more claims from a single issuer.
- [Verifiable Credential](/glossary/terms/verifiable-credential/) - A credential whose claims can be cryptographically verified using open standards (for example, the W3C Verifiable Credentials model).
- Electronic Attestation of Attributes (EAA) - A regulated, signed attestation of claims under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) that allows attributes to be authenticated.
- Assertion - A broader term in identity protocols (for example, SAML assertions) that behaves similarly to a bundle of claims.

---

## ❌ Common Misunderstandings

### Misconception #1 - A claim is a request for a credential

**Misunderstanding:** A claim is a request for a credential.

**Reality:** A claim is not an action or a request. It is the data payload or statement of fact that may later be packaged into a credential.

### Misconception #2 - A claim is inherently verifiable

**Misunderstanding:** Claims are always verifiable.

**Reality:** A claim is simply a statement. It becomes verifiable only when it is packaged into a signed credential (for example, a verifiable credential or electronic attestation of attributes) and can be checked against issuer keys and status information.

### Misconception #3 - A claim reveals a person's full identity

**Misunderstanding:** Any claim necessarily reveals full identity details.

**Reality:** Claims are typically granular. A user can disclose only the minimum necessary information - such as "over 18" - without revealing full identity or an exact date of birth, using selective disclosure.

### 🔄 Quick Compare Table

| **Term** | **What it is** | **Core Purpose** | **Relationship** |
| --- | --- | --- | --- |
| **Claim** | An **assertion** or statement of fact. | To state information. | The **raw content** that is verified. |
| **Attestation** | A **verifiable confirmation** of a claim's truth by an authority or a secure system. | To establish the **truth/integrity** of a specific fact. | A **verified claim**. |
| **Credential** | A **secure, signed container** for one or more attested claims. | To establish **identity** and **grant access** (authorization). | The **document** that bundles the attestations. |

---

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

The term “claim” is not explicitly defined in eIDAS 2.0, but in legal contexts it generally refers to a **representation of fact** made by a party about an identity, attribute, or entitlement. In digital identity legislation, claims gain legal effect only when incorporated into **credentials**, **attestations**, or **PID** governed by statute or regulation.

### 🛠 Technical Meaning

In W3C Verifiable Credentials and decentralized identity systems, a claim is a **statement about a subject** encoded as part of a credential and optionally validated cryptographically. Examples: “age = 32,” “isStudent = true,” “passportNumber = …”

### 💬 Common / Industry Use

In common digital identity and cybersecurity parlance, "claim" is often used broadly to refer to **any piece of asserted user data** passed between systems via a security token. The phrase "Claims-based Identity" refers to an architecture where identity is established by a collection of these facts (claims) asserted by a trusted Issuer and packaged into a token for a Relying Party to consume and make access control decisions.

### 🔍 Difference between Claims and Credentials

A **Claim** is a single, raw *statement* of fact, like a single line item on a ledger. A **Credential** is the final, official *document* that bundles one or more claims, adds metadata (like issuance and expiry dates), and is cryptographically signed by the Issuer to make the whole package tamper-evident and verifiable.

---

## 🧭 Multi-Level Abstraction

**Concept-level meaning:**

Claims represent **asserted facts** about a subject.

**Implementation-level meaning:**

Claims are **data fields** structured within schemas, credentials, or tokens.

**Instance-level meaning:**

“Alice is over 18,”

“Alice lives at X,”

“Alice holds a degree from Y.”

---

## 🧑‍💼 Role-Based Meaning

### **Legal Actor:**

Courts and authorities rely on *attested* claims, not self-asserted ones.

### **Technical Actor:**

Issuers create claims; holders present claims; verifiers evaluate them.

### **Ecosystem Actor:**

Service providers use claims to decide eligibility, authorization, or personalization.

---

## 🎨 Analogy & Contrasts

Imagine you are trying to prove you are married to City Hall (the **Verifier**).

| **Term** | **Analogy** | **Core Identity Function** |
| --- | --- | --- |
| [Claim](/glossary/terms/claim/) | **"I am married to Alex Smith."** | A simple, unverified statement of fact. |
| [Attestation](/glossary/terms/attestation/) | The **Minister's Official Signature** on the registry book right after the ceremony. | A trusted party confirming the truth of a statement in the moment it happened. |
| [Credential](/glossary/terms/credential/) | The **Official Marriage Certificate** you receive, which has the minister's signature, a seal, a serial number, and is issued by the State. | A durable, secure, portable document that packages the attested claim and is recognized as proof. |

---

# 🟦 Layer 1 - Meaning

A **claim** is any statement made about a person, organization, device, or object. Claims are fundamental to digital identity because systems use claims—not identities themselves—to make decisions about access, eligibility, or risk. Claims can be self-asserted or verified by a trusted source.

## 🧠 Memory Hook

**C**ertified **L**ine **A**bout **I**dentity **M**atter.

## 💬 Super Simple Version

A **Claim** is a single fact about you (like your age or your job title) that a trusted organization (like a government or a university) digitally signs to prove it is true.

## ⭐ Why This Matters

- Claims are the core of credentials
- Verifiers use claims to make decisions
- Claims can be selectively disclosed
- Claims form the basis of privacy-preserving identity flows
- Trust in digital identity depends on trusted claims

## 🔍 Difference in One Sentence

Attributes are facts; claims are **statements of those facts;** credentials are packages of claims.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) does **not** define “claim” as a standalone term. Claims appear implicitly through concepts such as [Attribute](/glossary/terms/attribute/)s, and [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) , which represent **structured statements** about a natural or legal person. [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) uses the term **Electronic Attestation of Attributes (EAA)**, which is the legal construct for a verifiable claim.

## 🌐 Technical Standards

See [Claim Technical Standards](/learn/reference-standards/reference-standards/claim-technical-standards/). 

W3C Verifiable Credentials Data Model 2.0 defines as “Claim” as follows:

**Definition**

> An assertion made about a [subject](https://www.w3.org/TR/vc-data-model-2.0/#dfn-subjects).
> 

**Commentary**

- W3C treats claims at the level of **semantic meaning**, encoded inside the `credentialSubject` section of a VC. Claims can be complex structures (nested JSON).
- Claims support selective disclosure and cryptographic presentation.

# 🟨 Layer 3 — Technical Overview - How it Works

The concept of a claim is instantiated in a technical system as a simple data structure. Every claim has three logical parts:

1. **Subject:** The entity the claim is *about* (e.g., the Holder).
2. **Property (Type):** The type of information being asserted (e.g., `birthDate`).
3. **Value:** The actual data point being asserted (e.g., `1990-01-01`).

### How It Looks in JSON‑LD

Here’s a simple example:

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Alice",
  "birthDate": "1990-01-01"
}

```

This contains two subject‑property‑value relationships:

1. **Subject:** the Person
**Property:** name
**Value:** "Alice"
2. **Subject:** the Person
**Property:** birthDate
**Value:** "1990-01-01"

Each line is a semantic statement about the subject.

---

### 🔧 Example Architecture / Flow

### **Claim inside Credential**

```
Credential
 ├── Subject
 ├── Issuer
 ├── Claims (attributes)
 └── Proof (signature)

```

### **Subset Relationship**

```
┌─────────────────────────┐
│       Credential        │
│   ┌───────────────────┐ │
│   │       Claim       │ │
│   └───────────────────┘ │
└─────────────────────────┘

```

### **Claim Processing Flow**

```
Issuer ──signs claims──► Holder
Holder ──presents claims──► Verifier
Verifier ──validates issuer + signature + semantics

```

---

### 📖 Example / Story

**Simple example:**

“Age: 29” is an attribute.

The statement “Alice is 29” inside a credential is a **claim**.

**Advanced example:**

Alice presents a VC containing claims:

- name
- birthdate
- nationality

The verifier checks the issuer signature and revocation list, evaluating whether the claims can be trusted for the transaction.

---

# 🔎 Continue Learning

- [Attestation](/glossary/terms/attestation/) - Explains how claims are verified and certified by trusted authorities.
- [Credential](/glossary/terms/credential/) - Shows how claims are packaged into verifiable documents.
- [Attribute](/glossary/terms/attribute/) - Clarifies the distinction between raw facts and asserted claims.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - Describes the regulated form of identity claims under eIDAS 2.0.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).