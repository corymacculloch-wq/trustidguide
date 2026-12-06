---
title: "Identification"
description: "Identification is the process of establishing or confirming the identity of a person, organization, or device using evidence, attributes, or credentials."
section: "Glossary"
draft: false
---

# Identification

Short Definition: Identification is the process of establishing or confirming the identity of a person, organization, or device using evidence, attributes, or credentials.  
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Digital Identity, Foundational Concepts, Identity, PID
Status: Published
Jurisdiction: Global
Last Reviewed: December 3, 2025
Next Review: June 1, 2026
Slug: glossary-identification

# 📘 Quick Overview

[Identification](/glossary/terms/identification/) is the process of establishing or confirming the identity of a person, organization, or device using evidence, attributes, or credentials.

Identification matters because it is the starting point for trust relationships in both physical and digital systems. Without reliable identification, authentication, authorization, and liability frameworks under regulations such as eIDAS 2.0 cannot function.

---

## 🔗 Closely Related Terms

- **[Identity](/glossary/terms/identity/)** - the underlying set of [Attribute](/glossary/terms/attribute/)s; identification is the process of establishing it.
- [Authentication](/glossary/terms/authentication/) — proving continuity of [Identity](/glossary/terms/identity/) after [Identification](/glossary/terms/identification/) has already occurred.
- **Identity Proofing** — the structured, often regulated process of verifying identity evidence; identification is the outcome.
- **Electronic Identification** — identification carried out using electronic means under eIDAS.
- [Verifier](/glossary/terms/verifier/) — the party performing identification or proofing.

## ❌ Common Misunderstandings

### Misconception #1 - Identification and authentication are the same

**Misunderstanding:** Identification and authentication are interchangeable terms referring to the same security process.

**Reality:** Identification determines *who* someone is, while authentication proves they *control* the identity being used.

### Misconception #2 - Identification is a single event

**Misunderstanding:** Identification happens once and establishes identity permanently across all systems.

**Reality:** Different systems require different evidence and assurance levels; identification may need to be repeated with varying rigor depending on context.

### Misconception #3 - Showing ID is sufficient

**Misunderstanding:** Simply presenting an ID document completes the identification process.

**Reality:** Identification requires a matching process by the relying party or system to verify the document and bind it to the person presenting it.

## 🧩 Multiple Meanings

### 🏛 Legal meaning

[Identification](/glossary/terms/identification/) is the legally recognized process of establishing the identity of a natural or legal person using authoritative evidence (for example, [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/), civil registry data, ID documents). [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) treats [Identification](/glossary/terms/identification/) as a prerequisite for electronic identification and trust services.

### 🛠 Technical meaning

[Identification](/glossary/terms/identification/) is a technical workflow in which a system determines *who* a subject is by matching identifiers, credentials, or cryptographic proofs to an existing identity record. It may involve attribute retrieval, credential presentation, and cryptographic verification.

### 💬 Common or industry use

Often used loosely to mean “showing ID,” though the actual process involves verification, matching, and assurance checks performed by the relying party.

### 🧾 One meaning or several?

For this term, there is one core legal and technical meaning - establishing a subject's identity using evidence that uniquely represents them, even though different sectors apply different processes and assurance levels.

## 🧭 Multi-Level Abstraction

[Identification](/glossary/terms/identification/) exists across multiple layers.

### Concept-level meaning

The act of establishing identity - determining *who someone is* - so that a relying party can trust or interact with them.

### Implementation-level meaning

Systems compare identifiers (name, email, PID, wallet credential) with stored records or verifiable credentials, often using cryptographic proofs.

### Instance-level meaning

A user presents a credential (passport, eID, mobile driver’s licence, EUDI Wallet PID) and a service identifies them.

## 🧑‍💼 Role-Based Meaning

### Legal actor or regulatory role

Public sector bodies, Qualified Trust Service Providers (QTSPs), notified electronic identification (eID) scheme operators, and trust service providers may perform or rely on regulated identification.

### Technical actor or protocol role

Identity Providers, credential issuers, verifiers, and wallet providers implement identification protocols.

### Ecosystem actor

Banks, governments, service portals, telecom operators, and digital platforms perform identification before granting access to services.

## 🎨 Analogy & Contrasts

[Identification](/glossary/terms/identification/) is like the process of matching a key to a lock - the lock (system) must confirm that the key (evidence) corresponds to the correct person.

---

# 🟦 Layer 1 - Meaning & Explanation

[Identification](/glossary/terms/identification/) is the process of figuring out who a person or organization is. It typically involves presenting evidence like documents, data, or digital credentials that a system or authority checks against trusted information. Identification is the starting point for accessing services, entering contracts, or performing secure digital actions.

From a trust and risk perspective, reliable identification underpins all later steps such as authentication, authorization, and non-repudiation. If identification is weak or flawed, every subsequent decision about access, liability, and evidence is built on an unstable foundation.

## 🧠 Memory hook

**Identification = the “show me who you are” step.**

## 💬 Super simple version

Identification is how you prove who you are using trusted evidence.

## ⭐ Why this matters

- It underpins all trust relationships in digital and physical systems.
- eIDAS requires reliable, cross-border identification for public and private services.
- Strong identification prevents fraud and enables secure authentication and authorization.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

Under eIDAS 2.0, [Identification](/glossary/terms/identification/) is not defined in isolation but sits behind the regulated concept of **electronic identification**. Electronic identification presupposes that Person Identification Data has been established and is being used in a reliable, legally recognized way.

### **Definition of electronic identification**

**Article 3(1)**

**Definition of electronic identification**

‘electronic identification’ means the process of using person identification data in electronic form uniquely representing either a natural or legal person, or a natural person representing another natural person or a legal person;

<aside>
💡

**Commentary**

- The shift from "possession" to "process"
    
    The definition explicitly states that electronic identification "means the **process** of using person identification data".
    
    - **Action over artifact** - legally, this means the regulation is not just about the "card" or the "app" (the artifact), but the dynamic act of utilizing data to prove identity. This ensures the law remains **technology-neutral**; whether the process uses a chip-based card, a mobile wallet, or a biometric cloud service, it falls under this definition if it achieves the "process of using" data.
    - **Uniqueness requirement** - the phrase "uniquely representing" is a strict legal standard for **Identity Assurance**. For a process to qualify under eIDAS, it must be capable of distinguishing one individual from every other person in the system, preventing "identity collisions" or the use of generic, non-unique credentials for high-assurance tasks.
- The tripartite scope of representation
    
    This definition is highly relevant because it legally codifies three distinct modes of identity representation that every Member State and Relying Party must account for:
    
    1. **Direct natural person** - an individual representing themselves (for example, a citizen logging in to check their taxes).
    2. **Legal person** - the digital identity of a corporation or entity (for example, a company signing a contract).
    3. **Representative capacity** - a natural person representing another natural person or a legal person. This is the legal basis for **Digital Mandates** and **Powers of Attorney**. It allows a parent to act for a child, or a CEO to act for a corporation, within the same eIDAS framework.
- Connection to [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/)
    
    The definition relies entirely on the use of **Person Identification Data (PID)**, which is the core set of attributes (like name, birthdate, and ID number) issued by a government authority.
    
    - **The root of trust** - by defining electronic identification as the use of PID, the law ensures that the process is always anchored to a legally recognized identity issued by a Member State. This distinguishes electronic identification under eIDAS from a simple social login (like Facebook or Google), which does not necessarily use verified PID uniquely representing a person in a legal sense.
</aside>

## 📜 GDPR

Although the General Data Protection Regulation (GDPR) does not define "identification" as a standalone term, the concept is fundamental to the definition of personal data.

### **Definition of personal data**

**Article 4(1)**

**Definition of personal data**

‘personal data’ means any information relating to an identified or identifiable natural person…

<aside>
💡

**Commentary**

Identification is therefore the baseline test for determining if GDPR applies.

</aside>

## 🌐 Technical standards

See [Reference Standards](/learn/reference-standards/).

---

# 🟨 Layer 3 - Technical Overview - How it Works

In technical systems, [Identification](/glossary/terms/identification/) involves:

- resolving identifiers (for example, DID resolution),
- validating claims in credentials,
- checking bindings between identity attributes and cryptographic keys,
- verifying evidence against authoritative sources.

Identification can rely on:

- verifiable credentials,
- cryptographic keys,
- protocol-based interactions (OID4VP, SIOP, and similar),
- matching identity records,
- wallet-based Person Identification Data (PID) or attribute presentations.

Often, identification is expressed as:

1. **Evidence** - provided by the subject.
2. **Validation** - against authoritative sources.
3. **Binding** - attributes bound to identifiers or keys.
4. **Result** - a confirmed identity for this context.

## 🔧 Example architecture

```
Diagram - identification flow

Issuer
   ↓ issues Person Identification Data or credentials
Holder (wallet user)
   ↓ presents evidence
Verifier or relying party
   ↓ validates and matches against trusted records
Identification result for this transaction
```

## 📖 Examples

### Simple example

A bank asks for your passport when you open an account. It uses your passport details to **identify** you.

### Advanced example

A citizen uses their **European Digital Identity (EUDI) Wallet** to request a service.

- The wallet sends Person Identification Data in a verifiable presentation.
- The verifier checks the credential's issuer signature and validity.
- The service identifies the citizen based on Person Identification Data and proceeds to authentication.

---

# 🔎 Continue Learning

- [Identifier](/glossary/terms/identifier/) - the technical and legal construct that enables identification to occur.
- [Glossary](/glossary/) - hub for all related terms.
- [Terms](/glossary/) - structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).