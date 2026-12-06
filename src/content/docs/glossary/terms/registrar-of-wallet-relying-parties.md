---
title: "Registrar of Wallet-Relying Parties"
description: "Registrar of Wallet-Relying Parties is, in the context of eIDAS 2.0, the body responsible for establishing and maintaining the list of registered relying parties that rely on European Digital Identity Wallets."
section: "Glossary"
draft: true
---

# Registrar of Wallet-Relying Parties

Short Definition: Registrar of Wallet-Relying Parties is, in the context of eIDAS 2.0, the body responsible for establishing and maintaining the list of registered relying parties that rely on European Digital Identity Wallets.
Audience Level: Intermediate → Expert
Category: Actors
Tags: Relying Party, Stakeholder, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 28, 2025
Slug: glossary-registrar-of-wallet-relying-parties
Acronym: RWRP

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [**Registrar of Wallet-Relying Parties**](/glossary/terms/registrar-of-wallet-relying-parties/) is a body responsible for establishing and maintaining the list of registered relying parties that rely on European Digital Identity Wallets in accordance with Article 5b(5).

---

## 🔗 Closely Related Terms

- **Wallet-Relying Party (WRP)** - A relying party that accepts authentication or attribute evidence from a European Digital Identity Wallet. The registrar manages the official list of these parties but does not itself provide services to end-users.
- **Supervisory Authority (eIDAS)** - The national authority that supervises trust service providers and notified eID schemes. It may be institutionally related to the registrar but has a broader regulatory mandate.
- **Qualified Trust Service Provider (QTSP)** - A trust service provider that has obtained qualified status under eIDAS. QTSPs may be registered as wallet-relying parties, but the registrar’s role is to list relying parties, not to qualify trust services.
- **Issuer of eID Means** - The entity that issues electronic identification means under a notified eID scheme. In some Member States this issuer may also operate or host the registrar, but the functions are conceptually distinct.

### 🔍 Difference in One Sentence

For eIDAS 2.0, the key distinction is that the [**Registrar of Wallet-Relying Parties**](/glossary/terms/registrar-of-wallet-relying-parties/) curates and publishes **who is allowed to rely on the wallet**, whereas supervisors, issuers, and QTSPs focus on **how identification, credentials, and trust services are provided and regulated.**

## ❌ Common Misunderstandings

### Misconception #1 - The registrar is a regulatory authority

**Misunderstanding:** The registrar directly regulates or licenses all wallet-relying parties.

**Reality:** The registrar maintains the **official list** of registered relying parties and may operate under a regulatory authority, but regulatory powers usually sit with supervisory or sectoral regulators.

### Misconception #2 - The registrar and wallet provider are the same

**Misunderstanding:** The same entity that provides the European Digital Identity Wallet also acts as the registrar.

**Reality:** A wallet provider might be designated as registrar in some architectures, but eIDAS 2.0 conceptually separates **wallet provision** from **registration and listing of relying parties**.

### Misconception #3 - Any service accepting wallets is automatically registered

**Misunderstanding:** As soon as a service accepts wallet-based login or credentials, it is part of the official list.

**Reality:** eIDAS 2.0 contemplates **formal registration and listing**, which implies explicit onboarding, data requirements, and ongoing maintenance by the registrar.

### Misconception #4 - There is one EU-wide registrar

**Misunderstanding:** There is a single central EU registrar for all wallet-relying parties.

**Reality:** Member States are required to designate bodies responsible for national lists, and coordination or aggregation at EU level may occur, but the regulation focuses on **national designations**.

## 🧩 Multiple Meanings

For this term, there is **one primary meaning** used in eIDAS 2.0 and related technical documentation: an institutional role responsible for managing the list of wallet-relying parties.

### 🏛 Legal Meaning

Under eIDAS 2.0, the registrar is the **body designated by a Member State** and notified to the Commission as responsible for establishing and maintaining the list of registered relying parties relying on European Digital Identity Wallets in accordance with Article 5b(5).

### 🛠 Technical Meaning

From a technical perspective, the registrar corresponds to the **system and processes** that publish a machine-readable and human-readable registry of relying parties, including identifiers, assurance information, sector classifications, and status flags used by wallets and verifiers.

### 💬 Common / Industry Use

In industry discussions, “registrar” is often used loosely to mean **whoever keeps the trusted list of services accepting the wallet**, without always distinguishing between the formal legal designation and the underlying technical registry.

## 🧭 Multi-Level Abstraction

For this term, there is a useful distinction between concept, implementation, and instance levels.

### Concept-level meaning

At the concept level, the registrar is an **institutional function** that guarantees a trustworthy, up-to-date list of services allowed to rely on the wallet.

### Implementation-level meaning

At the implementation level, the registrar is realised as **databases, APIs, publication endpoints, and workflows** that register, update, suspend, and revoke relying parties and expose this information to wallets and verifiers.

### Instance-level meaning

For a real user or service, the registrar shows up as **the concrete list of services** visible in wallet user interfaces or configuration, indicating which banks, government portals, and private services are authorised to use the wallet.

## 🧑‍💼 Role-Based Meaning

For this term, the same type of actor appears in legal, technical, and ecosystem descriptions, but with different emphases.

### Legal actor / regulatory role

Legally, the registrar is the **designated body** named by a Member State and notified to the Commission under Article 18(a), operating under a clear mandate and accountability framework.

### Technical actor / protocol role

Technically, the registrar behaves as a **trusted registry service** that wallets, verifiers, and sometimes issuers query or cache to determine whether a relying party is properly registered.

### Ecosystem actor

In the ecosystem, the registrar is often a **government digital identity agency, supervisory authority, or similar public institution** that stakeholders recognise as the authoritative source for “who is on the list.”

## 🎨 Analogy & Contrasts

A helpful analogy is to think of the [**Registrar of Wallet-Relying Parties**](/glossary/terms/registrar-of-wallet-relying-parties/) as the **“official phone book” or “white list”** of services allowed to use the European Digital Identity Wallet, whereas the **wallet provider** is like the phone company that issues numbers and credentials, and the **supervisory authority** is the regulator that enforces the rules.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [**Registrar of Wallet-Relying Parties**](/glossary/terms/registrar-of-wallet-relying-parties/) is a body responsible for establishing and maintaining the list of registered relying parties that rely on European Digital Identity Wallets in accordance with Article 5b(5). Member States are required to name such a body and notify it to the Commission.

## 🧠 Memory Hook

Think of the registrar as the **official address book** for services that are allowed to use the European Digital Identity Wallet.

## 💬 Super Simple Version

The registrar keeps the **official, trusted list of services** that can legally use the European Digital Identity Wallet.

## ⭐ Why This Matters

- It defines **who is allowed to rely on the wallet**, which is essential for trust and liability.
- It provides a **single authoritative source of truth** that wallets and verifiers can use to decide whether to trust a service.
- It creates a **governance and accountability point** for onboarding, suspending, and removing relying parties.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Appointment**

[Article 18(a)](/learn/legal-sources/primary-sources/eidas-2-0/)

**Naming [**Registrar of Wallet-Relying Parties**](/glossary/terms/registrar-of-wallet-relying-parties/)**

Member States are required to notify the Commission about, 

the body responsible for establishing and maintaining the list of registered relying parties that rely on European Digital Identity Wallets in accordance with Article 5b(5) and the location of that list;

**Commentary**

This provision anchors the registrar as a **formally designated body** within each Member State, ensuring that the list of wallet-relying parties is not an informal market artefact but a **regulated, notified registry**. The reference to Article 5b(5) ties the registrar’s function directly to the legal requirements for European Digital Identity Wallets, including user protection, security, and interoperability.

### **Bodies Responsible for Wallet Relying Party Lists**

At the time of writing, formal, operational national registries have not yet been publicly released, because:

- implementing acts establishing technical specifications are still being finalised, and
- national EUDI Wallet infrastructures are under active development for rollout by end of 2026 under the Regulation. See [The European Digital Identity Regulation - EU Digital Identity Wallet](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The%2BEuropean%2BDigital%2BIdentity%2BRegulation?utm_source=chatgpt.com)

However, Member States have already designated or are in the process of designating **institutions and ecosystem components** that will logically fill this role, including:

**Public Authorities Likely to Be Designated**

- **Government digital identity agencies:** for example, national eID authorities responsible for eID schemes. These institutions traditionally oversee identity registers and are natural choices to host wallet relying party registries.
- **National trust service supervisory bodies:** in some Member States, authorities that supervise trust service providers and eID schemes may also be tasked with maintaining the wallet relying party list.
- **Designated registrars established by national law:** several countries have created or announced registrars for wallet-relying party registration as part of early pilot projects and specifications under eIDAS 2.0. While concrete registry URLs are not yet fully public across the Union, working documents (for example, the EUDI ARF) explicitly describe a registrar role responsible for publishing the relying party list. See [European Digital Identity Wallet](https://eu-digital-identity-wallet.github.io/eudi-doc-architecture-and-reference-framework/1.4.0/arf/?utm_source=chatgpt.com)

## 📜 Other Laws

For this term, the primary legal anchor is eIDAS 2.0 itself. National implementation laws are expected to **specify which institution** acts as registrar and how the registry integrates with sectoral regulation, but detailed patterns will differ by Member State.

## 🌐 Technical Standards

From a standards perspective, the registrar shows up in **architectural and interoperability specifications** for the European Digital Identity Wallet ecosystem rather than in traditional identity or PKI standards.

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. General references include:

- **EUDI ARF and related architecture documents** - Describe the registrar as a trusted source of relying party metadata and outline publication and discovery mechanisms.
- **Profile and trust framework specifications for wallet ecosystems** - Constrain how relying party identifiers, sector codes, and assurance information are represented and exchanged.

---

# 🟨 Layer 3 - Technical Overview - How it Works

## 🔧 Example Architecture

### Diagram - Process flow

```
Relying Party (Service)
   ↓ applies for registration
Registrar of Wallet-Relying Parties
   ↓ verifies eligibility and compliance
Maintained List of Registered Relying Parties
   ↓ consulted by
Wallets and Verifiers
   ↓ allow or deny interactions with the service

```

### Diagram - Issuer-holder-verifier

```
Issuer ──issues──► Wallet Credential ──held by──► Holder ──presents──► Verifier (Wallet-Relying Party)
                                                     ▲
                                                     │ checked against
                                                     ▼
                             Registrar of Wallet-Relying Parties (trusted list)

```

### Diagram - Actor roles

```
Legal Actor - Registrar (designated body)
       ▲
       │ publishes
       ▼
Technical Actor - Registry Service / API
       ▲
       │ consulted by
       ▼
Wallets and Verifiers

```

## 📖 Example / Story

**Beginner example:** A citizen wants to use a European Digital Identity Wallet to log into their national tax portal. Before the wallet allows the connection, it checks whether the tax portal is on the **official list of registered relying parties** maintained by the registrar. Because the portal appears on the list with an active status, the wallet proceeds with authentication.

**Advanced example:** A large bank operates in multiple Member States and wants to rely on the European Digital Identity Wallet for strong customer authentication and credit underwriting. The bank must register as a wallet-relying party in each relevant jurisdiction. The registrar verifies sectoral licences, security measures, and compliance with eIDAS 2.0 requirements and then publishes the bank’s relying party entries in a machine-readable registry. Wallet providers periodically synchronise with this registry to ensure that the bank’s endpoints remain trusted, and if the registrar suspends or revokes the bank’s entry, wallets will stop treating it as a valid relying party.

---

# 🔎 Continue Learning

---

- [Issuer](/glossary/terms/issuer/) - To compare the role that issues credentials with the role that registers relying parties.
- [Verifier](/glossary/terms/verifier/) - To understand how relying parties and verifiers overlap and differ in wallet ecosystems.
- [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) - To see how trust services interact with wallet-relying parties and registries.
- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).