---
title: "Attribute"
description: "Attribute is a piece of information or characteristic describing a subject (person, organization, or device), such as a name, date of birth, role, or credential-based claim."
section: "Glossary"
draft: true
---

# Attribute

Short Definition: Attribute is a piece of information or characteristic describing a subject (person, organization, or device), such as a name, date of birth, role, or credential-based claim.
Audience Level: Beginner
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Claims, Foundational Concepts, Identity Data
Status: Draft
Jurisdiction: Global
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-attribute

# 📘 Quick Overview

An attribute is a piece of information that describes a subject, such as a name, birth date, address, role, or entitlement.

Attributes matter because they are the data points that regulators, digital wallets, and relying parties actually use to make identification, eligibility, and access decisions.

---

## 🔗 Closely Related Terms

### 🔍 Difference in One Sentence

Identity is made of many attributes - each attribute is a standalone fact about the entity.

- [Identity](/glossary/terms/identity/) - The full set of attributes and identifiers that describe an entity - an attribute is one component of that larger picture.
- [Identifier](/glossary/terms/identifier/) - A special type of attribute that uniquely distinguishes an entity in a given context (for example, a national ID number or customer ID).
- [Claim](/glossary/terms/claim/) - A statement asserting one or more attributes about a subject, often packaged in a credential.
- [Credential](/glossary/terms/credential/) - A signed data object that bundles attributes and related metadata so they can be verified by others.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - A legally scoped subset of attributes used for formal identification and eligibility checks under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- Personal data - A broader category covering any information relating to an identified or identifiable person - attributes are the structured facts within that broader set.

## ❌ Common Misunderstandings

### Misconception #1 - Attributes are the same as credentials

**Misunderstanding:** An [Attribute](/glossary/terms/attribute/) is the same as a [Credential](/glossary/terms/credential/).

**Reality:** A credential packages attributes; attributes are the individual data elements inside it.

### Misconception #2 - All attributes identify a person

**Misunderstanding:** Every attribute uniquely identifies a person.

**Reality:** Many attributes are descriptive but non-identifying or only identifying in combination with others.

### Misconception #3 - Attributes are always verified

**Misunderstanding:** Attributes are always verified and trustworthy.

**Reality:** Attributes are only proven when backed by a trust framework, issuer, or credential. In wallet and credential flows, this usually means an electronic attestation of attributes or a verifiable credential signed by a trusted issuer.

### Misconception #4 - Attributes only describe people

**Misunderstanding:** Attributes only apply to personal data.

**Reality:** Attributes are broader than personal data. Attributes can also describe organizations, devices, software agents, and rights or permissions.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under eIDAS 2.0, an attribute is defined in Article 3(43) as a legally recognized characteristic, quality, right, or permission of a natural or legal person or of an object.

### 🛠 Technical Meaning

In technical systems, an attribute is a structured **key-value pair** associated with a subject.

For example, within a W3C Verifiable Credential, attributes appear as **claims**:

```
"given_name": "Alice"
"birth_date": "1990-01-01"
"degree": "LLB"
```

Attributes may be:

- user-provided
- system-generated
- issued by authorities
- cryptographically verified

### 💬 Common / Industry Use

In everyday language, attributes are often described as:

- personal data
- profile information
- account details
- fields in a form or database
- risk or fraud signals (for example, device reputation, transaction history summaries)

### 🧾 One Meaning or Several?

For this term, there is **one core legal and technical concept** - attributes are facts about a subject - which can be regulated, represented, and packaged in different ways.

## 🧭 Multi-Level Abstraction

## Concept-level meaning

Attributes describe aspects of identity - what something *is*, *has*, or *is allowed to do*.

## Implementation-level meaning

Attributes become schema fields and claims in credentials (for example, W3C Verifiable Credentials, SAML assertions, or ID tokens), as well as database or directory entries (for example, IAM or LDAP stores) that follow specific formats, validation rules, and access controls.

## Instance-level meaning

An individual attribute instance is a concrete fact such as "Alice's date of birth is 1990-01-01," "Company X is registered in the commercial register," or "Device Y has a high device trust score." These instances are what credentials and attestations actually carry.

## 🧑‍💼 Role-Based Meaning

## Legal actor / regulatory role

Person Identification Data (PID) issuers, civil registries, Qualified Trust Service Providers (QTSPs), and other regulated entities define, issue, and validate attributes that have legal effects (for example, citizenship, age of majority, or professional licence). When attributes are incorrect or outdated, liability often turns on who last asserted or relied on them and under which framework.

## Technical actor / protocol role

Issuers encode attributes in credentials, wallets store them, and verifiers request and validate them as part of authentication or authorization flows. Protocol choices determine whether attributes are shared selectively, aggregated into derived attributes (such as "over 18"), or unnecessarily exposed.

## Ecosystem actor

Banks, employers, public service portals, health providers, and insurers rely on attributes (income, residency, age, citizenship, qualification) to determine eligibility, risk, and compliance requirements.

### Why this matters for different readers

- **Legal and policy readers** focus on which attributes have legal effect, who is allowed or obliged to issue them, and how liability is allocated when attributes are wrong or misused.
- **Technical and architecture readers** focus on how attributes are modeled, stored, and transported so that they can support assurance levels, privacy (including selective disclosure), and robust evidence for decisions.

## 🎨 Analogy & Contrasts

Imagine a physical filing cabinet that stores documents for each customer.

| **Term** | **Analogy Component** | **Core Function** |
| --- | --- | --- |
| **Identifier** | The **tab label** on the file folder, containing a unique **customer ID** number (for example, `CUST-9876`). | Used to **find** the record. It is the key for the system. |
| **Attribute** | The **content inside** the folder, such as the customer's address, age, loyalty tier, or licence status. | Used to **describe** the subject. It is the data that forms the identity. |
| **Credential** | A **signed certificate** or official document placed in the folder, summarizing and vouching for key attributes. | Used to **prove** selected attributes to others in a trustworthy way. |

---

# 🟦 Layer 1 - Meaning

An attribute is any fact or characteristic describing a person, organization, device, or object. Examples include names, ages, licence types, qualifications, roles, device characteristics, or entitlements. Digital identity systems rely on structured attributes to enable identification, authentication, authorization, personalization, and compliance checks, including risk scoring and fraud controls.

## 🧠 Memory Hook

**Attribute = one fact about me (or my organization or device).**

## 💬 Super Simple Version

An attribute is a single piece of information about who or what something is.

## ⭐ Why This Matters

- Attributes are the basic building blocks of identity and access decisions.
- They drive eligibility questions such as "over 18," "citizen of this country," or "licensed to practise."
- Attributes enable selective disclosure and privacy - sharing only the facts needed for a transaction.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Definition of attribute**

**Article 3(43)**

‘attribute’ means a characteristic, quality, right or permission of a natural or legal person or of an object;

<aside>
💡

**Commentary**

- Definition
    
    eIDAS 2.0 provides one of the clearest legal definitions of attributes globally.
    
    Attributes can be legally significant (citizenship, age, qualification) and may require regulated issuers.
    
    Electronic attestations of attributes enable cross-border, harmonized verification of attributes for public and private services.
    
    Attributes gain legal effect when certified by a qualified trust service provider or other authoritative issuer under the relevant framework.
    
    In European Digital Identity (EUDI) Wallet deployments, attributes gain cross-border force when embedded in electronic attestations of attributes that conform to the eIDAS 2.0 trust framework.
    
</aside>

### **Definition of electronic attestation of attributes**

**Article 3(44)**

‘electronic attestation of attributes’ means an attestation in electronic form that allows attributes to be authenticated;

## 🌐 Technical Standards

See [Attribute Technical Standards](/learn/reference-standards/reference-standards/attribute-technical-standards/) for a curated list of relevant standards.

---

# 🟨 Layer 3 — Technical Overview - How it Works

Technically, an attribute is a structured data element associated with a subject and carried through protocols and credentials.

Attributes may be:

1. **Intrinsic attributes** - biological or permanent facts:
    - date of birth
    - place of birth
    - biometric markers
2. **Assigned attributes** - given by authorities or organizations:
    - nationality
    - tax identification number
    - student status
3. **Derived attributes** - computed from other data:
    - age (derived from date of birth)
    - over-18 or age bracket
    - residency status
4. **Functional attributes** - service-specific properties:
    - subscription level
    - customer tier
    - device reputation or trust score

In verifiable credential systems, attributes appear as **claims** that are signed by an issuer and presented by a holder (for example, in a wallet) to a verifier.

For relying parties, the key question is not just which attributes are present, but how they were obtained and how strongly they are bound to the subject. This is where assurance levels, issuer vetting, cryptographic evidence, and audit trails come in.

Modern privacy-preserving schemes allow attributes to be revealed selectively, aggregated into derived attributes (such as "age ≥ 18"), or proven using techniques such as zero-knowledge proofs, instead of exposing full underlying data.

---

## 🔧 Example Architecture

### Diagram - Process flow

```
Person or organization
   ↓ provides evidence (documents, identifiers, prior credentials)
Issuer or authority
   ↓ validates evidence and defines attributes
Credential / record with attributes
   ↓ used by
Relying party or service
   ↓ reads or verifies attributes to make a decision
```

### Diagram - Issuer-holder-verifier

```
Issuer ──issues──► Credential containing attributes
                 {
                   "given_name": "Alice",
                   "birth_date": "1990-01-01",
                   "citizenship": "DE"
                 }
Holder ──presents──► Verifier
Verifier ──validates claims, issuer keys, and applicable policies
```

### Diagram - Subset relationship (attributes inside identity)

```
┌─────────────────────────────┐
│           Identity          │
│   ┌───────────────────────┐ │
│   │       Attributes      │ │
│   └───────────────────────┘ │
└─────────────────────────────┘
```

---

## 📖 Example / Story

### Simple Example

"Age = 25" is an attribute. It describes the user but does not uniquely identify them on its own. Combined with other attributes, such as postcode and favourite store, it may become identifying information.

### Advanced Example

A user wants to rent a car online:

- The verifier requests proof that the user holds a valid driving licence and is over 21.
- The European Digital Identity (EUDI) Wallet presents a verifiable attestation of attributes that includes:
    - "driving licence category: B"
    - "age ≥ 21" (a derived attribute based on date of birth)
- The verifier checks the issuer signature and applicable trust framework.
- Only the necessary attributes are revealed - no address or underlying identification number needs to be shared.

---

# 🔎 Continue Learning

- [Claim](/glossary/terms/claim/) - How attributes become statements inside credentials.
- [Credential](/glossary/terms/credential/) - How attributes are packaged, signed, and presented.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - Regulated core attributes for identification in eIDAS 2.0.
- [Identity](/glossary/terms/identity/) - How attributes combine into an overall identity model.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).