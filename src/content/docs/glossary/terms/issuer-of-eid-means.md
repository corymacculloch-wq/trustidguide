---
title: "Issuer of eID Means"
description: "Issuer of eID Means is, in the context of eIDAS 2.0, the party issuing the electronic identification means used within an electronic identification scheme."
section: "Glossary"
draft: true
---

# Issuer of eID Means

Short Definition: Issuer of eID Means is, in the context of eIDAS 2.0, the party issuing the electronic identification means used within an electronic identification scheme.
Audience Level: Intermediate
Category: Actors
Tags: PID Issuer, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 23, 2025
Next Review: May 11, 2026
Slug: glossary-issuer-of-eid-means

# 📘 Quick Overview

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) is the party that formally issues [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) within a notified [Electronic Identification Scheme](/glossary/terms/electronic-identification-scheme/) and is legally responsible for that issuance.

This matters because the [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) anchors cross-border trust in notified eID schemes. Its assurance processes, liability, and supervision determine how far relying parties can trust the identities represented by the [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/).

---

## 🔗 Closely Related Terms

- [Issuer](/glossary/terms/issuer/) - Common industry term for the party that issues [Credential](/glossary/terms/credential/)s; under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the more precise concept for eID schemes is the [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/).
- [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) - Provides trust services based on pre-existing identity information; by contrast, an Issuer of eID Means is responsible for establishing and vouching for the digital identity itself.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - A TSP that meets additional requirements and is supervised as "qualified"; even where a QTSP issues identity-related attestations, it does not become the Issuer of eID Means under eIDAS.
- [eID Means Assurance Levels](/learn/additional-content/eid-means-assurance-levels/) - Define the assurance attached to eID means; the Issuer of eID Means is accountable for meeting the requirements associated with the level notified under the scheme.
- [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) - The actual means of electronic identification (credential or token) that the Issuer of eID Means creates, manages, and revokes.

### 🔍 Difference in One Sentence

Under eIDAS 2.0, an [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) is the actor that constitutes and maintains the user's digital identity within a notified eID scheme, whereas a [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) or [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) builds trust services on top of identity data that already exists.

## ❌ Common Misunderstandings

### Misconception #1 - Same as a Trust Service Provider

**Misunderstanding:** Any [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) or [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) that issues identity-related credentials is automatically the Issuer of eID Means.

**Reality:** A TSP or QTSP may rely on identity data, but the Issuer of eID Means is the actor formally identified in the notified eID scheme as responsible for issuing and managing the eID means.

### Misconception #2 - Purely Technical Operator

**Misunderstanding:** The technical operator that runs the identity system infrastructure is always the Issuer of eID Means.

**Reality:** In delegated or hybrid models, a private operator may run the system, but the Issuer of eID Means is the legally designated entity in the scheme notification, which retains responsibility and liability.

### Misconception #3 - Not Clearly Identified in Law

**Misunderstanding:** Because "Issuer of eID Means" is not a defined term in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), Member States can leave the issuer vague or implicit.

**Reality:** Even without a formal definition, issuers must be clearly identifiable in the notification under Article 9 and are relevant for liability allocation under Article 11(2).

### Misconception #4 - One Single Issuer Per Scheme

**Misunderstanding:** Each notified scheme has exactly one Issuer of eID Means.

**Reality:** Federated or bank-based schemes may have multiple issuers, each responsible for the eID means it issues under the common framework.

## 🧩 Multiple Meanings

For this term, there is one primary meaning used consistently across legal, technical, and industry contexts: the actor that issues and manages eID means within a notified eID scheme.

### 🏛 Legal Meaning

Under eIDAS 2.0, the Issuer of eID Means is the party identified in the scheme notification as issuing the eID means and bearing responsibility and potential liability under provisions such as Article 7(e), Article 9, and Article 11(2).

### 🛠 Technical Meaning

In technical architecture, the Issuer of eID Means corresponds to the system component or organization that conducts identity proofing, creates user identifiers and credentials, and operates the lifecycle for those credentials (issuance, renewal, suspension, revocation).

### 💬 Common / Industry Use

In industry discussions, "issuer" often refers generically to the organization that gives users their credentials; in the eIDAS context, "Issuer of eID Means" is the more precise term tied to notified eID schemes.

## 🧭 Multi-Level Abstraction

For this term, there is a useful distinction between concept, implementation, and instance levels.

## **Concept-level meaning**

At concept level, an Issuer of eID Means is the actor entrusted by a Member State to create and maintain authoritative digital identities that support cross-border recognition.

## **Implementation-level meaning**

At implementation level, this maps to identity provider platforms, population registry systems, or delegated operators that implement enrolment workflows, credential issuance, and lifecycle management according to scheme rules.

## **Instance-level meaning**

For a real user, the Issuer of eID Means is the specific authority or organization whose name appears behind their eID credential (for example, the national ID authority that issued their digital ID card or wallet credential).

## 🧑‍💼 Role-Based Meaning

For this term, the same general type of actor appears in legal, technical, and ecosystem descriptions, but each view highlights different responsibilities.

## **Legal actor / regulatory role**

The Issuer of eID Means is a legally accountable actor designated in the notified scheme, subject to requirements on identity proofing, security, and assurance, and potentially liable for failures to meet Article 7(e) and related obligations.

## **Technical actor / protocol role**

Technically, the issuer is the identity provider or credential issuer endpoint that creates and signs eID means, manages keys and identifiers, and exposes APIs for lifecycle events (issuance, renewal, revocation).

## **Ecosystem actor**

In the broader ecosystem, the Issuer of eID Means is commonly a government authority, population registry, or bank (in bank-based schemes) that users and relying parties see as the "source" of the identity credential.

## 🎨 Analogy & Contrasts

You can think of the Issuer of eID Means like a passport office for the digital world: it is the authority that confirms who you are and gives you an official digital ID, while trust service providers are more like notaries and certification bodies that use that ID to certify signatures or attributes.

---

# 🟦 Layer 1 - Meaning & Explanation

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an [Issuer of eID Means](/glossary/terms/issuer-of-eid-means/) is the party that formally issues [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) within a notified [Electronic Identification Scheme](/glossary/terms/electronic-identification-scheme/) and is legally responsible for that issuance.

## 🧠 Memory Hook

- "Issuer of eID Means" = "digital passport office" for your eID.
- It creates the identity binding that other services rely on.
- It is the actor that is visible in the Member State notification and linked to liability.

## 💬 Super Simple Version

It is the authority that gives you your official digital ID in an eIDAS-recognised scheme.

## ⭐ Why This Matters

- These issuers need to be clearly identifiable in the notification made by the Member States under [Article 9](/learn/legal-sources/primary-sources/eidas-2-0/).
- Their assurance processes underpin the [eID Means Assurance Levels](/learn/additional-content/eid-means-assurance-levels/) that relying parties trust.
- They may face liability under [Article 11(2)](/learn/legal-sources/primary-sources/eidas-2-0/) if the eID means fails to meet the required assurance or reliability.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

The term is not expressly defined in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/); however, issuers must be identifiable in the notification under Article 9 and are relevant for liability allocation under Article 11(2).

### **Definition of Issuer of eID Means (implicit role)**

<aside>
💡

**Commentary**

- Analysis
    
    Under [Article 9](/learn/legal-sources/primary-sources/eidas-2-0/), Member States must notify their electronic identification schemes, including information that makes it possible to identify the parties responsible for issuing eID means. Even though “[Issuer of eID Means](/glossary/terms/issuer-of-eid-means/)” is not a capital-D definition term under eiDAS, the regulation assumes that a clearly designated issuer exists for each scheme and, where relevant, for each participating entity in a federated scheme.
    
</aside>

### **Liability of Issuer of eID Means**

**Article 11(2) - Liability**

The party issuing the electronic identification means shall be liable for damage caused intentionally or negligently to any natural or legal person due to a failure to comply with the obligation referred to in point (e) of Article 7 in a cross-border transaction.

## 📜 Other Laws

For this term, there is currently no generally accepted formal definition in other EU horizontal instruments. National eID laws and regulations may specify which authority or authorities act as issuers of eID means within each Member State, often aligning this role with population registers, civil registries, or identity card authorities.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. Relevant standards are briefly described below. 

- **ISO/IEC 24760 (Identity management)** - Describes identity providers and credential issuers in identity management systems; the Issuer of eID Means aligns with the authoritative credential issuer role.
- **ETSI EN 319 411-x (PKI for trust service providers)** - While focused on certification authorities rather than eID issuers, it shows how identity proofing and credential issuance processes can be structured and audited.

---

# 🟨 Layer 3 - Technical Overview - How it Works

In a real system, the Issuer of eID Means runs or oversees the processes that turn real-world identity evidence into trusted electronic identification means that other services can consume.

## 🔧 Example Architecture

### Process Flow

```
Person
   ↓ enrols with evidence (ID document, registers, face-to-face or remote)
Issuer of eID Means (Identity Provider / Scheme Operator)
   ↓ validates identity, creates identifiers and credentials
Electronic Identification Means (eID Means)
   ↓ used by
Relying Party / Online Service
```

### Issuer–Holder–Verifier

```
Issuer of eID Means ──issues──► eID Means Credential ──held by──► Holder (User / Wallet)
                                                  │
                                                  └─presents──► Verifier / Relying Party
```

### Actor Roles

```
Legal Actor - Issuer of eID Means (designated authority in notified scheme)
       ▲
       │ operates / oversees
       ▼
Technical Actor - Identity Provider / eID Platform
       ▲
       │ issues credentials to
       ▼
Holder (Wallet User) who authenticates to
       ▲
       │ using eID means
       ▼
Verifier / Relying Party Service
```

## 📖 Example / Story

- **Beginner example:** A resident applies for a national digital ID through a government portal. The population registry authority verifies the resident's passport and civil register data, then issues a digital ID that the resident can use to log in to tax and health services. That authority is the Issuer of eID Means.
- **Advanced example:** In a federated bank-based scheme, several banks act as issuers. Each bank performs identity proofing under a common framework, issues eID means to its customers, and is listed in the scheme notification. When a bank's credential fails to meet assurance obligations, that bank is treated as the Issuer of eID Means for liability purposes under Article 11(2).

---

# 🔎 Continue Learning

---

- [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) - Explains the credential that the issuer creates and manages.
- [eID Means Assurance Levels](/learn/additional-content/eid-means-assurance-levels/) - Shows how assurance levels depend on the issuer's processes.
- [Issuer](/glossary/terms/issuer/) - General issuer concept used across credentials and ecosystems.
- [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) - Contrasts identity issuance with trust services.
- [Glossary](/glossary/) - Hub for exploring related digital identity concepts.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).