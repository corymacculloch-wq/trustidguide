---
title: "Identifier"
description: "Identifier is a data element that uniquely refers to a subject within a defined context."
section: "Glossary"
draft: true
---

# Identifier

Short Definition: Identifier is a data element that uniquely refers to a subject within a defined context.
Audience Level: Beginner
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Foundational Concepts, Identifier, PID
Status: Draft
Jurisdiction: Global
Last Reviewed: December 4, 2025
Next Review: June 1, 2026
Slug: glossary-identifier

# 📘 Quick Overview

An identifier is a data element that uniquely refers to a subject within a defined context.

---

## 🔗 Closely Related Terms

- [Identity](/glossary/terms/identity/) — the full set of [Attribute](/glossary/terms/attribute/)s describing a subject; an [Identifier](/glossary/terms/identifier/) only points to that set.
- [Attribute](/glossary/terms/attribute/) - a property of [Identity](/glossary/terms/identity/); an identifier is not itself an attribute, it is the label that points to the set of attributes.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) — a legally controlled identifier assigned by an authority.
- [Credential](/glossary/terms/credential/) - a document containing claims about a subject; identifiers may appear inside credentials but are not credentials themselves.

## ❌ Common Misunderstandings

### Misconception #1 - Identifier Equals Identity

**Misunderstanding:** An identifier is the same as identity.

**Reality:** An identifier merely points to or indexes an identity; it is not the identity itself.

### Misconception #2 - All Identifiers Are Globally Unique

**Misunderstanding:** Identifiers are always globally unique.

**Reality:** Identifiers may be unique only within a specific system or context.

### Misconception #3 - Identifiers Must Be Secret

**Misunderstanding:** An identifier is necessarily secret or confidential.

**Reality:** Identifiers are often public; authentication requires something more, such as credentials, secrets, and verification processes.

## 🧩 **Multiple Meanings**

### 🏛 Legal Meaning

There is **no standalone legal definition** of "identifier" in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

In practice, legal texts and guidance tend to treat identifiers as official identity numbers (national ID numbers, social security numbers, other government-issued person identification numbers) used to uniquely identify individuals in a legal context.

### 🛠 Technical Meaning

An identifier is any data value used to uniquely or persistently refer to a subject within a system. Its scope can be local (inside one database) or cross-system, and its lifetime can be short-lived or long-term. Examples include UUIDs, email addresses, national identity numbers, decentralized identifiers (DIDs), subject IDs in tokens, and certificate subject distinguished names.

### 💬 Common / Industry Use

Often used interchangeably with “user ID,” “username,” “account number,” or “customer number,” even though each is a specific type of identifier with local scope.

### 🔍 Difference in One Sentence

**Identity is “who you are”; an identifier is the label that points uniquely to you.**

## 🧭 **Multi-Level Abstraction**

## **Concept-level meaning**

A reference pointer that uniquely distinguishes an entity in a registry, protocol, or administrative domain.

## **Implementation-level meaning**

A structured string (email, DID, UUID, certificate UID) that systems use to map a user to stored data.

## **Instance-level meaning**

The specific value that appears in logs, tokens, or database records (for example `user_12345` or `did:example:12345`) when a system refers to that subject in a particular event.

## 🧑‍💼 Role-Based Meaning

### **Legal actor / regulatory role**

Governments issue legally recognized identifiers (national ID numbers, social-security identifiers, PID-based identifiers).

### **Technical actor / protocol role**

Identity providers, credential issuers, verifiers, and relying parties generate or consume identifiers during authentication or credential issuance.

### **Ecosystem actor**

Banks, telecoms, health systems, employers, and digital platforms assign identifiers to customers or users for internal operations.

## 🎨 Analogy & Contrasts

Imagine a physical filing cabinet used to store documents for every customer.

| **Term** | **Analogy Component** | **Core Function** |
| --- | --- | --- |
| **Identifier** | The **Tab Label** on the filing folder, containing a unique **Customer ID** number (for example `CUST-9876`). | Used to **find** the record. It is the **key** for the system. |
| **Attribute** | The **content** inside the folder, such as the customer's phone number, hair color, and purchase history. | Used to **describe** the subject. It is the **data** that forms the identity. |

---

# 🟦 Layer 1 - Meaning & Explanation

An identifier is a piece of information that uniquely points to a specific person, organization, or object within a system. It tells the system which subject it is dealing with, but by itself it is not the full identity.

## **🧠 Memory Hook**

An identifier is a **"name tag"** while identity is the **"person wearing it."**

## **💬 Super Simple Version**

An identifier is a label that points to a specific person or thing.

## **⭐ Why This Matters**

- Every identity system depends on identifiers to distinguish one subject from another.
- Identifiers connect people to accounts, services, and credentials.
- Legal identifiers determine how rights, obligations, and responsibilities attach to a given person or entity.
- Technical identifiers enable authentication, authorization, and cryptographic binding.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) references "identification data" and "person identification data (PID)" but does not define "identifier" as a standalone term. Conceptually, [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) is the foundational legal identifier for natural persons and may include identifiers selected by Member States for unique identification.

### **Relevant Provisions**

**Article 3 - Definitions**

**Verbatim definition**

eIDAS 2.0 does not provide a standalone definition of "identifier." However, Article 3 defines related concepts including "person identification data" and "electronic identification means."

**Commentary**

The absence of a direct definition reflects that "identifier" functions as a general concept underlying multiple eIDAS provisions. Person identification data (PID) represents the legally recognized subset of identifiers that Member States designate for unique identification of natural persons. The Regulation assumes identifiers exist within electronic identification means and credentials but focuses on their legal effects rather than defining the abstract concept.

## 📜 GDPR

### **Definition of Personal Data**

**Article 4(1) - Definitions**

**Verbatim definition**

"'personal data' means any information relating to an identified or identifiable natural person ('data subject'); 

an identifiable natural person is one who can be identified, directly or indirectly, in particular by reference to an identifier such as a name, an identification number, location data, an online identifier or to one or more factors specific to the physical, physiological, genetic, mental, economic, cultural or social identity of that natural person;"

**Commentary**

GDPR Article 4(1) explicitly recognizes identifiers as a primary mechanism for making a person identifiable. The regulation provides a non-exhaustive list of identifier types, acknowledging that identifiers can enable both direct identification (for example national ID numbers) and indirect identification (for example online identifiers combined with other data). This definition establishes that identifiers are a subset of personal data and trigger data protection obligations. The provision's broad scope reflects the reality that modern digital systems use diverse identifier types, from traditional government-issued numbers to technical identifiers like IP addresses and cookie IDs.

### Identifiers Explicitly Recognized

GDPR Article 4(1) highlights, in a non-exhaustive way, that identifiers can include:

- names
- identification numbers
- location data
- online identifiers
- factors specific to physical, physiological, genetic, mental, economic, cultural or social identity

## 🌐 Technical Standards

- See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition.

---

# 🟨 Layer 3 — Technical Overview - How it Works

Technically, identifiers are the anchors that link protocol messages, credentials, and logs back to a subject. The way identifiers are scoped and generated shapes both privacy properties and the reliability of evidence for relying parties.

An identifier can be:

- **human-readable** (email address, username, national ID number)
- **opaque** (UUID, database primary key)
- **cryptographic** (DID, subject key identifiers in certificates)
- **contextual** (only meaningful within one system)
- **global** (persistent across systems, for example an ISNI or ORCID)

Identifiers can be categorized into:

### **1. Assigned identifiers**

Given by authorities or systems.

Examples:

- national ID
- passport number
- user ID (`12345`)

### **2. Self-controlled identifiers**

Created and controlled by the subject.

Examples:

- DID (`did:key:z6Mk…`)
- cryptographic addresses
- pseudonymous identifiers

### **3. Service-specific identifiers**

Used only inside one service or domain.

Examples:

- customer number
- tax account ID
- OAuth subject identifier (`sub`)

### **4. Context-bound identifiers**

Valid only in certain interactions.

Examples:

- pairwise pseudonymous identifiers in OIDC
- wallet-generated per-relying-party identifiers

---

### 🔧 Example Architecture / Flow

### **Identifier Resolution (DID Example)**

```
Identifier: did:example:12345
  ↓ resolve
DID Document
  ↓ provides
Public keys and service endpoints
```

### **Subset Diagram - Identifier ⊆ Identity**

```
┌─────────────────────────────────────┐
│              Identity               │
│   ┌───────────────────────────────┐ │
│   │           Identifier          │ │
│   └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

### **Service Interaction**

```
Subject ── presents identifier ──► Service
Service ── fetches associated identity data ──► Account or record
```

---

### 📖 Example / Story

**Simple example**

Your email address identifies you when logging in, but it does not describe your age, name, or nationality.

**Advanced ecosystem example**

Alice’s wallet uses:

- a PID identifier for legal transactions,
- a DID for decentralized interactions,
- pairwise subject identifiers for privacy-preserving login.

Three identifiers, one person, different contexts.

---

# 🔎 Continue Learning

- [Claim](/glossary/terms/claim/) - closely related to identifiers; claims are statements about attributes that identifiers help reference.
- [Glossary](/glossary/) - hub for all related terms.
- [Terms](/glossary/) - structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).