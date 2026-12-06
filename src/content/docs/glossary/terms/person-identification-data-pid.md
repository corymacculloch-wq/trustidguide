---
title: "Person Identification Data (PID)"
description: "Person Identification Data (PID) is the set of core identity attributes assigned by an official authority under eIDAS 2.0 that uniquely and legally identify a natural person."
section: "Glossary"
draft: true
---

# Person Identification Data (PID)

Short Definition: Person Identification Data (PID) is the set of core identity attributes assigned by an official authority under eIDAS 2.0 that uniquely and legally identify a natural person.
Audience Level: Intermediate → Expert
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, High Assurance, Identifiers, Legal Identity, PID, Person Identification Data, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-personal-identification-data-pid
Acronym: PID

# 📘 Quick Overview

[Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) is the core set of official identity attributes that a Member State designates under eIDAS 2.0 for uniquely identifying a natural or legal person across the EU, and that forms the legal source of truth for issuing high assurance digital identity credentials.

---

## 🔗 Closely Related Terms

### Related terms and one line distinctions

- **Electronic Identification or eID** - The process or system for online identification, while PID is the authoritative data that makes unique identification possible.
- [Attribute](/glossary/terms/attribute/) - PID is a special legally anchored subset of attributes that a state uses for identification, not every attribute about a person.
- **Electronic Attestation of Attributes or EAA or QEAA** - An attestation can carry PID, but the attestation is the signed claim and PID is the underlying legal identity data.
- **Wallet Credential** - A digital container that can hold PID based attributes, while PID itself is the underlying identity information independent of format.
- [Identifier](/glossary/terms/identifier/) - PID usually includes at least one identifier together with other attributes like name or birth data.
- 

### 🔍 Difference in One Sentence

PID is the legally issued identity data set, while a PID Credential is one technically specific way of packaging and presenting that data.

## ❌ Common Misunderstandings

### Misconception #1 - PID is any personal data

**Misunderstanding:** Any personal data such as email or phone number counts as PID.

**Reality:** PID is a specific legally designated set of identity attributes issued under Union or national law, not every data item that can identify someone.

### Misconception #2 - PID and PID Credential are the same

**Misunderstanding:** PID and a PID Credential are interchangeable terms.

**Reality:** PID is the underlying data, while a PID Credential is a signed digital credential that contains some or all of that data.

### Misconception #3 - PID is only for natural persons

**Misunderstanding:** PID applies only to human users.

**Reality:** Under eIDAS 2.0 the definition of PID also covers legal persons and natural persons acting as representatives.

### Misconception #4 - PID can be freely extended by any service

**Misunderstanding:** Any service provider can decide which attributes count as PID for their own purposes.

**Reality:** PID must be issued in accordance with Union or national law, so individual services can request additional attributes but cannot by themselves redefine PID.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under eIDAS 2.0 person identification data is a legally defined data set issued in accordance with Union or national law that enables the establishment of the identity of a natural or legal person or a representative. In practice this is the minimum set of attributes that a state authority relies on when recognising someone in legal or administrative processes.

### 🛠 Technical Meaning

From a technical perspective PID is the core identity data that is modeled in registries, schemas and credentials. It appears as fields like legal name, date of birth and national identifier inside a PID Credential and is protected by cryptographic signatures, revocation metadata and assurance level indicators.

### 💬 Common or Industry Use

In industry discussions PID is often used as shorthand for the government backed identity profile of a person that underpins strong know your customer or account opening checks. It signals that the data comes from a trusted public source rather than from a commercial identity provider.

### 🧾 One Meaning or Several

For this term there is one core legal concept that is implemented in technical systems and reused in industry language. Legal, technical and industry usage all focus on the same idea of a state issued identity data set, even if the exact attribute set differs between Member States.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

At concept level PID is the authoritative identity layer for a person or entity in the EU digital identity framework. It is the stable reference that lets relying parties across borders know that they are transacting with the same legal person.

### Implementation-level meaning

At implementation level PID appears as structured records in population or business registries, as data elements in national identity systems and as fields inside PID Credentials that follow agreed data models and technical specifications.

### Instance-level meaning

At instance level PID is the concrete data set about a particular person or organisation, such as the combination of name, date of birth and a unique identifier that your government has issued and that your wallet uses when deriving PID based credentials or aliases.

## 🧑‍💼 Role-Based Meaning

### Legal actor or regulatory role

- **Member States** define the composition of PID and the legal instruments that govern its issuance and use.
- **Public authorities and registries** act as the ultimate sources of PID and bear responsibility for its accuracy and legal effect.
- **Supervisory and data protection authorities** oversee how PID is issued, used and protected in line with eIDAS 2.0 and other laws.

### Technical actor or protocol role

- **PID Issuer systems** generate PID Credentials based on registry data and technical specifications.
- **Wallets or holders** store PID based credentials and mediate which PID attributes or derived aliases are released to verifiers.
- **Verifier endpoints** validate PID Credentials, check revocation status and apply assurance level and sector specific policy rules.

### Ecosystem actor

Banks, government portals, health systems, telecom operators and other regulated service providers rely on PID based credentials and aliases for cross border onboarding, access control and high assurance transactions.

## 🎨 Analogy and Contrasts

Think of PID as the entry in a secure government registry, the PID Credential as a digitally signed copy of that entry that you can carry in your wallet, and a PID Alias as a pseudonym that still points back to the same entry when checked by authorised verifiers but does not expose the raw registry data to every service.

---

# 🟦 Layer 1 - Meaning & Explanation

Person Identification Data (PID) is a term used in eIDAS 2.0 for the core set of official identity attributes that a Member State designates to uniquely and legally identify a natural or legal person or a representative.

This data set is the legal anchor for issuing identity credentials, performing high assurance authentication and enabling cross border recognition of identity. It lets relying parties in one Member State trust that a person from another Member State is the same person across different services, audits and time.

### 🧠 Memory Hook

PID is the government backed identity card in data form that everything else in the digital identity ecosystem depends on.

### 💬 Super Simple Version

PID is the official identity data about you that your government issues and that your digital wallet uses as its source of truth.

### ⭐ Why This Matters

- Provides the legal basis for trustworthy digital identity under eIDAS 2.0.
- Enables interoperable identification and authentication across Member States.
- Supplies the high assurance attributes carried in PID Credentials and other wallet based credentials.
- Supports privacy preserving mechanisms such as PID Aliases, which let people prove identity without exposing the full PID set everywhere.
- Underpins liability, audit and compliance because authorities and relying parties can trace actions back to a legally recognised identity when needed.
- Clarifies for relying parties and regulators which identity data set is subject to legal obligations, supervision and redress.

---

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS or eIDAS 2.0

### **Definition of Person Identification Data**

**Article 3(44)**

‘person identification data’ means a set of data that is issued in accordance with Union or national law and that enables the establishment of the identity of a natural or legal person, or of a natural person representing another natural person or a legal person.

<aside>
💡

**Commentary**

- The Definition and its Significance
    
    The term [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) is defined not just by the data it contains, but by the **legal authority and trust** conferred upon it, and ability to empower individual data subjects when used as contemplated in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
    
- The Legal Origin Requirement - "Issued in Accordance with Law"
    
    The most critical element of this definition is that the data must be issued in accordance with **Union or national law**.
    
    - **State-Anchored Identity:** This creates a strict boundary between "claims" (data you say about yourself) and "Person Identification Data" (data the state says about you). It ensures that the EUDI Wallet is not merely a social profile but a digital extension of a person's legal standing as recognized by a sovereign state.
    - **Quality and Trust:** Because the data is issued under law, it carries a presumption of accuracy and high assurance. This is what allows a Relying Party in one Member State to trust a person from another Member State without performing their own background check.
- The Functional Goal - "Enables the Establishment of Identity"
    
    The definition is functional; the data set is defined by its ability to "enable the establishment of the identity" of a person.
    
    - **The Minimum Viable Identity:** In practice, this refers to a mandatory "Minimum Data Set" (often including legal name, date of birth, and a unique identifier) that is sufficient to distinguish one person from another in a legal or administrative process.
    - **Uniqueness and Persistence:** For the data to "establish identity," it must be persistent. While a temporary address might change, the PID set is designed to remain stable so that a legal person or natural person can be held accountable for their digital actions over time.
- Comprehensive Subject Coverage
    
    Mirroring the definition of electronic identification, this definition covers three specific categories of actors -
    
    1. **Natural Persons:** Real human beings.
    2. **Legal Persons:** Entities like corporations or non-profits.
    3. **Representatives:** A natural person acting on behalf of another person or entity.
</aside>

## 📜 Other Laws

For PID most legal detail currently comes from eIDAS 2.0 and national implementations rather than separate sectoral instruments. Sector specific regimes such as anti money laundering law or telecom regulation may incorporate PID based identification by reference but typically do not redefine PID itself.

## 🌐 Technical Standards

PID appears in technical and international specifications that define how identity data is modeled and exchanged.

- **ETSI EN standards for electronic identification** - Describe how identity data including PID is represented in schemes and technical profiles that support eIDAS conformity assessment and notification.
- **EUDI Wallet architecture and reference frameworks** - Specify how PID is mapped into PID Credentials and PID Aliases and how these are used in wallet based flows for authentication and authorisation.
- **Verifiable credential and identity data model specifications** - Provide generic structures for credentials that can carry PID attributes in a way that supports signatures, revocation and selective disclosure.

---

# 🟨 Layer 3 — Technical Overview - How it Works

In technical systems PID flows from state registries into credentials and then into privacy preserving identifiers used in real services. These flows make the legal presumption of identity under eIDAS 2.0 operational for relying parties.

### 🔧 Example Architecture

### Diagram - Process flow

```
Population Registry or Business Register
   ↓ maintains
Person Identification Data record
   ↓ used by
PID Issuer System
   ↓ issues
PID Credential to Wallet
   ↓ used for
Cross border login or onboarding with high assurance

```

### Diagram - Issuer holder verifier

```
PID Issuer ──issues──► PID Credential ──held by──► Wallet Holder ──presents──► Verifier

```

### Diagram - Subset relationship for PID

```
┌────────────────────────────────────────┐
│                Identity                │
│   ┌──────────────────────────────────┐ │
│   │                PID               │ │
│   └──────────────────────────────────┘ │
└────────────────────────────────────────┘

```

### Diagram - Actor roles

```
Legal Actor - Relying Party
       ▲
       │ relies on PID based evidence from
       ▼
Technical Actor - Verifier Endpoint
       ▲
       │ receives PID based credential from
       ▼
Holder with Wallet

```

### 📖 Example or story

**Simple example**

A citizen applies for a national identity card. The authority verifies birth records and citizenship, then records legal name, date of birth and a unique personal number in a registry. That combination of data is the person's PID and is later used when issuing a digital PID Credential to the citizen's wallet.

**Advanced example**

A person uses a PID Credential from their EUDI Wallet to open a bank account in another Member State. The wallet derives a PID Alias for that bank, so the bank can perform high assurance onboarding based on trusted PID attributes without learning the person's full raw PID set or reusing the same identifier across other services. The bank relies on the eIDAS framework and technical standards to treat the PID based credential as equivalent to in person presentation of official identity documents.

---

# 🔎 Continue Learning

---

- 
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - Describes the wallet environment where PID based credentials live.
- [Identifier](/glossary/terms/identifier/) - Discusses identifiers and how PID relates to broader identity data.
- [Reference Standards](/learn/reference-standards/) - Provides an overview of standards that specify how PID appears in technical architectures.
- [Terms](/glossary/) - Structured view of related glossary entries.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).