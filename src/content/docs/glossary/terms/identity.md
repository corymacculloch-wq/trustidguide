---
title: "Identity"
description: "Identity is the collection of attributes, identifiers, and evidence that describe or distinguish a person, organization, or device in a given context."
section: "Glossary"
draft: false
---

# Identity

Short Definition: Identity is the collection of attributes, identifiers, and evidence that describe or distinguish a person, organization, or device in a given context.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Digital Identity, Foundational Concepts, Identity, PID
Status: Reviewed
Jurisdiction: Global
Last Reviewed: December 3, 2025
Next Review: June 1, 2026
Slug: glossary-identity

# 📘 Quick Overview

Identity is the collection of [Attribute](/glossary/terms/attribute/)s that describe or distinguish a person, organization, or device in a given context, represented in digital systems through [Identifier](/glossary/terms/identifier/)s, [Credential](/glossary/terms/credential/)s and cryptographic proofs.

---

## 🔗 Closely Related Terms

- **[Identification](/glossary/terms/identification/)** - The process of establishing identity in a given context; identity itself is the resulting entity described by attributes.
- **Authentication** - Proving that the same entity continues to control an identifier or credential over time; it does not create or define identity.
- **[Identifier](/glossary/terms/identifier/)** - A label pointing to an identity; the identity itself is the underlying set of [Attribute](/glossary/terms/attribute/)s.
- **Digital identity** - A digital representation of identity using data, credentials or identifiers that systems can process.

---

## ❌ Common Misunderstandings

### Misconception #1 - Identity Equals Identifier

**Misunderstanding:** Identity is the same as an [Identifier](/glossary/terms/identifier/).

**Reality:** A person has one underlying identity in law but many identifiers across systems - identity is the collection of attributes, while an identifier is merely a label pointing to that identity.

### Misconception #2 - Identity Equals Credential

**Misunderstanding:** Identity is a [Credential](/glossary/terms/credential/).

**Reality:** The credential proves aspects of identity; it is not identity itself - credentials are signed attestations about identity attributes.

### Misconception #3 - Identity Is Always Global

**Misunderstanding:** Identity is always global and interoperable across all contexts.

**Reality:** Identities are often domain-specific (for example, legal identity, employment identity, platform identity) and may not be interoperable across different contexts or jurisdictions.

---

## 🧩 Multiple Meanings

Identity has distinct meanings in legal, technical and everyday contexts.

### 🏛 Legal Meaning

Identity refers to the legally recognized set of characteristics that make a natural or legal person identifiable (for example, name, date of birth, registration number, legal status). Regulations such as eIDAS, GDPR and AML or KYC regimes describe identity through the information or attributes required to identify a person in a given context.

### 🛠 Technical Meaning

In technical architectures, identity is a structured collection of [Attribute](/glossary/terms/attribute/)s and [Identifier](/glossary/terms/identifier/)s stored in a system or wallet, often represented through objects such as digital identifiers, verifiable credentials or account profiles.

### 💬 Common / Industry Use

In everyday language, identity often means:

- who someone is online,
- a login account, or
- a profile containing name, email or photo.

This usage is vague and does not map cleanly to legal or technical definitions.

### 🧾 One Meaning or Several?

For this term, there is one core concept - a recognizable entity described by attributes - but legal, technical and industry communities emphasize different aspects of that concept.

Across all meanings, identity is always "who or what this is, in this context, based on attributes" - the differences are in which attributes matter and who is allowed to rely on them.

---

## 🧭 Multi-Level Abstraction

## Concept-level meaning

Identity as a concept is the idea of "who or what something is" in a given context, based on attributes that distinguish that entity from others.

## Implementation-level meaning

In implementations, identity is the data structure built from identifiers, attributes and credentials in digital systems (for example, records in a registry, wallet data structures or account profiles).

## Instance-level meaning

A real user may have specific identity instances - for example, a state-issued legal identity, a workplace identity and multiple platform identities - each represented by particular credentials and identifiers in that context.

---

## 🧑‍💼 Role-Based Meaning

Identity looks slightly different depending on whose job it is to rely on it, regulate it, or implement it.

## Legal / policy readers - how identity shows up

For legal and policy roles, identity is the bundle of legally relevant attributes that attach rights, obligations and liabilities to a natural or legal person. The key questions are: which attributes are required in this context, who is allowed to rely on them, and what happens if they are wrong or incomplete.

## Technical / architecture readers - how identity is implemented

For technical and architecture roles, identity is a data and key structure that has to be modeled, stored and protected. The key questions are: which identifiers and credentials represent this identity in each system, how keys and credentials are bound to the underlying person or entity, and how those bindings are updated or revoked over time.

## Connecting the two perspectives

When legal and technical views are aligned, the attributes required by regulation map cleanly to specific data fields, credentials and keys, and changes in law can be implemented as changes to schemas, credential profiles or assurance levels. When they are misaligned, systems may technically function but fail to provide the evidence, attribution or liability outcomes that regulators and relying parties expect.

---

## 🎨 Analogy & Contrasts

**Analogy:**

Identity is like a completed jigsaw puzzle - each attribute is a piece and only when combined do they form who or what something is in that context.

**Contrast:**

- **Identity** - the full picture made from many attributes.
- **Identifier** - a single label pointing to that picture.
- **Credential** - a document that proves selected pieces of the picture.
- **Identification** - the process of showing the picture to someone else.
- **Authentication** - the process of proving that the picture still belongs to the same entity.

---

# 🟦 Layer 1 - Meaning & Explanation

Identity is the combination of attributes that make a person or entity recognizable and distinguishable in a given context. In digital systems, identity is represented through data and credentials that allow services to know who is interacting with them. A single person may have multiple identities across contexts (for example, legal identity, work identity, platform-specific identities).

Identity is tricky because systems often treat the identifier, the account, and the credential as if they are the identity, when they only point to it or prove parts of it.

## 🧠 Memory Hook

Identity is the bundle of facts about someone, while an identifier is just the name tag pointing to that bundle.

## 💬 Super Simple Version

Identity is the set of things about you that tell others who you are.

## ⭐ Why This Matters

- Identity is the foundation of trust in digital services.
- Legal rights and responsibilities depend on identity being accurate and reliably established.
- Interoperable services and cross-border recognition require consistent, well-defined concepts of identity.

---

# 🟥 Layer 2 - Legal and Standards References

## 📜 eIDAS / eIDAS 2.0

Under eIDAS 2.0, identity is not defined in a single provision, but the regulation defines key components such as [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) and electronic [Identification](/glossary/terms/identification/), which together structure how identity is represented and used in cross-border trust services.

### **Definition of electronic identification**

**Article 3(1) - Definition of electronic identification**

‘electronic identification’ means the process of using person identification data in electronic form uniquely representing either a natural or legal person, or a natural person representing another natural person or a legal person;

<aside>
💡

**Commentary:**

- Under eIDAS 2.0, identity is constructed from [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/), which forms the legally recognized attribute set describing a natural or legal person.
- Identity becomes operational when bound to an electronic identification means or to the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) so that it can be used for cross-border online services.
- The regulation requires that identity be uniquely representable in electronic form for the relevant context, enabling consistent recognition and verification across Member States.
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards.

---

# 🟨 Layer 3 — Technical Overview - How it Works

In technical architectures, identity is represented as a data construct containing:

- one or more identifiers,
- a set of attributes,
- cryptographic verification material,
- references to credentials, and
- sometimes linked keys or service endpoints.

Identity is not inherently centralized or decentralized - those properties belong to the underlying identifiers, registries and credential systems.

Identity becomes usable in systems through three building blocks - [Identifier](/glossary/terms/identifier/), [Attribute](/glossary/terms/attribute/) and [Credential](/glossary/terms/credential/).

This structure allows systems to bind identity to:

- accounts,
- devices,
- keys,
- wallets, and
- permissions.

## 🔧 Example Architecture

### Diagram - Identity as a bundle of attributes

```
Identity
 ├── Identifiers
 │     ├── DID
 │     ├── National number
 │     └── Account ID
 ├── Attributes
 │     ├── Name
 │     ├── Date of birth
 │     └── Citizenship
 └── Credentials
       ├── VC - PID
       └── VC - Address certificate

```

### Diagram - Identity and digital identity

```
┌──────────────────────────────────────┐
│             Identity                 │
│   ┌────────────────────────────────┐ │
│   │        Digital identity        │ │
│   └────────────────────────────────┘ │
└──────────────────────────────────────┘

```

### Diagram - Identity interacting with actors

```
Registry ──creates──► Identity ──bound to keys──► Wallet
       ▲                                         │
       └─────verifies attributes on request◄─────┘

```

## 📖 Example / Story

**Simple example:**

A customer logs into an online bank. The bank recognizes the customer’s identity using an internal customer identifier plus verified attributes from KYC data (for example, legal name and date of birth). The login credential does not equal the customer’s identity - it is only the mechanism that proves control of that identity record.

**Advanced ecosystem example:**

A user’s EUDI Wallet contains person identification data and qualified electronic attestations of attributes issued by trusted authorities. When the user accesses a cross-border public service, the wallet presents a selective disclosure proof that reveals only the attributes required for that service. Legally, identity is grounded in authoritative registries; technically, it is represented by keys, identifiers and credentials in the wallet.

---

# 🔎 Continue Learning

Next terms to read:

- [Identifier](/glossary/terms/identifier/) - how labels and keys point to identity.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - the core attribute set that underpins legal identity in eIDAS 2.0.
- [Attribute](/glossary/terms/attribute/) - the building blocks that make up identity.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).