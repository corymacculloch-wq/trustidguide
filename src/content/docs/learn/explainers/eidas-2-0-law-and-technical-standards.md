---
title: "eIDAS 2.0: Law and Technical Standards"
section: "Learn"
draft: false
---

# eIDAS 2.0: Law and Technical Standards

# Overview

**[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) establishes a legal framework for digital trust, but the actual technical requirements live in dozens of technical standards.** Understanding this relationship is essential for anyone building wallets, trust services, or verification systems in Europe.

This explainer shows how the law delegates technical detail to standards bodies, which standards matter most, and who writes them.

---

# How Standards Become Part of the Law

### Legal Framework

The relationship between eIDAS 2.0 and technical standards is governed by two key EU regulations:

- **Regulation (EU) 2024/1183** - The eIDAS 2.0 amending regulation, which sets the substantive legal obligations for digital identity, wallets, and trust services.
- **Regulation (EU) 1025/2012** - The EU standardisation regulation, which establishes the general framework for how the Commission issues standardisation requests, how European standards bodies develop standards, and how standards become legally relevant through harmonisation.

Under this framework, **the primary regulation defines what must be true** (rights, obligations, legal effects), **secondary law defines exact technical and operational rules** (often by pointing at standards), and **standards define how to build it** (protocols, data formats, security controls).

### Three Legal Mechanisms

There are **three main mechanisms** through which standards become part of the law under eIDAS 2.0. These mechanisms can operate independently or stack together.

### Mechanism A: Direct or Indirect Reference in Legal Acts

A regulation or implementing act can explicitly require compliance with a named standard.

**How it works:**

- The legal text states, in effect, "you must use standard X" or "you must meet requirements defined by standard X."
- When this happens, compliance with the standard is not merely best practice - it becomes a legal obligation.

### Mechanism B: Harmonised Standards and Presumption of Conformity

This is the classic EU "New Approach" model, established under Regulation (EU) 1025/2012.

**How it works:**

1. **The Commission issues a standardisation request** - The Commission formally asks a European standards body (ETSI, CEN, or CENELEC) to develop a standard that addresses specific legal requirements.
2. **The standards body drafts and adopts the standard** - Technical experts from member states, industry, and academia collaborate to write the specification as a European Standard (EN) or Technical Specification (TS). The process typically takes 18-36 months.
3. **The Commission publishes the reference in the Official Journal** - Once the standard meets the legal requirements set out in the standardisation request, the Commission publishes its reference number in the *Official Journal of the European Union* (OJEU).
4. **Presumption of conformity takes effect** - After OJEU publication, **any organization that correctly implements the standard is presumed to comply with the corresponding legal obligation**. This presumption can be rebutted, but it shifts the burden of proof.

<aside>
⚖️

**Legal Effect of Harmonised Standards**

Standards referenced in the OJEU are called **harmonised standards**. Compliance with a harmonised standard is **voluntary** - you are not legally required to follow it. However, choosing a different approach means you must prove your alternative meets the legal requirements.

In practice, this makes harmonised standards the safest, most litigation-resistant path for Qualified Trust Service Providers (QTSPs) and wallet providers. Harmonised standards are not "law text," but OJEU citation makes them the de facto compliance baseline.

</aside>

**Examples under eIDAS 2.0:**

- ETSI EN 419 211 series for QESCDs - Organizations that implement these standards correctly are presumed to meet the legal requirements in Article 24 of the Regulation.
- ETSI EN 319 401 for general QTSP requirements - Provides a compliance pathway for the obligations in Articles 13 and 16.

### Mechanism C: Reference Standards Lists

Instead of (or in addition to) harmonised standards, the Commission can adopt implementing acts that **establish a list of reference standards** for a specific domain.

**How it works:**

- An implementing act specifies a set of approved standards for achieving interoperability or conformance in a regulated area.
- Once a standard appears on that list, it effectively becomes the expected baseline for that ecosystem.
- The Commission can update the list over time without reopening the primary regulation, allowing the legal framework to keep pace with evolving technology.

**Why this mechanism matters for eIDAS 2.0:**

The wallet ecosystem involves fast-moving protocol stacks - presentation protocols, selective disclosure, remote verification flows, and cryptographic schemes. Reference standards lists allow the Commission to add or update approved protocols (for example, ISO mDL flows, OpenID4VP, W3C Verifiable Credentials formats) as they mature, without waiting for the slower harmonised standards process.

**Example:**

The Commission's Architecture and Reference Framework (ARF) for the EUDI Wallet points to multiple technical specifications (ISO/IEC 18013-5, W3C VC Data Model, specific OpenID and OAuth profiles). Future implementing acts are expected to formalise these as reference standards for wallet interoperability.

### How These Mechanisms Stack

In practice, all three mechanisms often apply simultaneously:

- An **implementing act** (Mechanism A) might require wallets to meet certain security requirements **and** point to a **reference standards list** (Mechanism C) for approved presentation protocols **and** reference a **harmonised standard** (Mechanism B) for cryptographic module certification.
- A QTSP issuing Qualified Certificates must comply with **harmonised ETSI standards** (Mechanism B) while also meeting requirements in **implementing acts** (Mechanism A) that specify certificate profiles and notification formats.

### Implementing Acts and Delegated Acts

Beyond standards, the Commission uses two types of secondary legislation to operationalise eIDAS 2.0:

- **Implementing Acts** - Set uniform conditions for applying specific provisions of the Regulation (for example, formats for supervisory notifications, interoperability requirements for wallets, or certification procedures).
- **Delegated Acts** - Supplement the Regulation with additional technical, procedural, or administrative rules (for example, detailed requirements for wallet attestations or specific obligations for relying parties).

Both have **direct legal force** and must be followed. They frequently incorporate or reference technical standards, creating another bridge between law and implementation.

---

# Main Technical Standards Under eIDAS 2.0

The following standards are central to implementing eIDAS 2.0. Not all have been finalized or referenced in the OJEU yet, but they represent the core technical architecture.

### 1. ETSI Standards for Trust Services

**ETSI (European Telecommunications Standards Institute)** develops most of the technical standards for Qualified Trust Service Providers.

**Key ETSI standards:**

- **ETSI EN 319 401** - General policy requirements for Trust Service Providers.
- **ETSI EN 319 411-1 and 319 411-2** - Policy and security requirements for certificate authorities (CAs) issuing publicly trusted certificates and for QTSPs issuing Qualified Certificates.
- **ETSI EN 319 412 series** - Certificate profiles (for example, formats for Qualified Certificates for electronic signatures, seals, and website authentication).
- **ETSI EN 419 211 series** - Requirements for Qualified Signature/Seal Creation Devices (QSCDs) and Qualified Electronic Signature Creation Devices (QESCDs), covering hardware security, key lifecycle, and tamper resistance.
- **ETSI EN 319 102 series** - Procedures for electronic signature creation and validation, including long-term signature formats (AdES) that allow signatures to remain valid even after certificates expire.

These standards define everything from the cryptographic algorithms trust services must use, to the physical security controls QTSPs must maintain, to the data formats for certificates and time-stamps.

### 2. ISO/IEC Standards for Identity and Credentials

**ISO/IEC Joint Technical Committee 1 (JTC 1)**, particularly **Subcommittee 27 (SC 27)** on security, and **Subcommittee 17 (SC 17)** on cards and personal identification, produce standards relevant to wallets and digital credentials.

**Key ISO/IEC standards:**

- **ISO/IEC 18013-5** - Mobile Driving License (mDL) standard, which defines protocols for presenting and verifying credentials stored in mobile wallets. The EUDI Wallet architecture draws heavily from mDL flows.
- **ISO/IEC 23220 series** - Building blocks for identity management, including credential formats and protocols.
- **ISO/IEC 27001 and 27002** - Information security management standards often referenced for operational security requirements.

### 3. W3C Specifications for Verifiable Credentials

**The World Wide Web Consortium (W3C)**, a global web standards body, has published specifications that eIDAS 2.0 implementations increasingly reference.

**Key W3C specifications:**

- **[W3C Verifiable Credentials Data Model v2.0](/learn/legal-sources/primary-sources/w3c-verifiable-credentials-data-model-v2-0/)** - A data model and format for representing credentials in a machine-readable, cryptographically verifiable way. Many wallet implementations use W3C VCs to represent Person Identification Data (PID) and Electronic Attestations of Attributes (EAA).
- **W3C Decentralized Identifiers (DIDs)** - A method for creating persistent, self-managed identifiers. While not mandated by eIDAS 2.0, some architectures use DIDs for wallet identifiers or issuer identifiers.

W3C specifications are not European standards, but the Commission's technical reference architecture for the EUDI Wallet explicitly incorporates W3C VC concepts.

### 4. CEN and CENELEC Standards

**CEN (European Committee for Standardization)** and **CENELEC (European Committee for Electrotechnical Standardization)** occasionally contribute standards in areas such as smart cards, secure elements, and interoperability frameworks.

For example, CEN has developed standards for eID interoperability and authentication assurance frameworks that feed into eIDAS implementations.

---

# Who Writes These Standards?

### Standards Development Organizations (SDOs)

The organizations listed above (ETSI, ISO/IEC, W3C, CEN, CENELEC) are formal **Standards Development Organizations**. Each has its own governance, membership, and process for developing and approving specifications.

### Who Participates?

Technical standards are written by **working groups** and **technical committees** made up of:

- **Member state representatives** - Experts from national standards bodies, digital identity agencies, and supervisory authorities.
- **Industry participants** - Engineers and architects from wallet providers, trust service providers, telecommunications companies, and technology vendors.
- **Academic and research experts** - Cryptographers, security researchers, and identity management scholars.
- **Civil society observers** - Privacy advocates and digital rights organizations, particularly in W3C processes.

Participation is typically open to any organization that joins the SDO as a member, though membership fees and travel costs can limit access for smaller players.

### Example: ETSI ESI (Electronic Signatures and Infrastructures)

**ETSI's ESI Technical Committee** is the primary body developing eIDAS-related standards. Within ESI, multiple working groups focus on specific areas:

- **WG 1** - Trust service provider requirements and certificate policies.
- **WG 2** - Signature formats and validation procedures.
- **WG 3** - Requirements for signature creation devices.

Each working group holds regular face-to-face and virtual meetings, drafts specifications through collaborative editing, and circulates drafts for public comment before final approval.

### Role of the European Commission

While the Commission does not write standards directly, it:

- **Issues standardization requests** that define the scope and timeline for new standards.
- **Provides policy guidance** to ensure standards align with the Regulation's objectives.
- **Reviews and approves** standards for publication in the OJEU.
- **Funds research and pilots** that inform standard development (for example, the EUDI Wallet prototypes that shape technical architecture).

---

# Practical Implications

### For Wallet Providers and Implementers

If you are building an EUDI Wallet or integrating with one:

- **Track the evolving standards** - Many eIDAS 2.0 standards are still in draft. Implementing Acts and technical specifications from the Commission's Architecture and Reference Framework (ARF) are being updated regularly.
- **Plan for conformity assessment** - If you provide Qualified Trust Services or certain wallet functions, you will need third-party assessment against the harmonized standards. Budget time and resources for this.
- **Participate in standardization** - Joining ETSI ESI or relevant ISO/IEC working groups gives you early visibility into requirements and a voice in shaping them.

### For Legal and Compliance Teams

- **Standards are binding in practice** - Even though compliance with a harmonized standard is technically voluntary, deviating from it exposes you to significant legal and supervisory risk.
- **Monitor OJEU publications** - When a new standard is referenced in the OJEU, it immediately changes the compliance landscape. Set up alerts or subscribe to updates.
- **Understand presumption of conformity** - If a dispute arises (for example, after a security incident), being able to prove conformity with a harmonized standard is often your strongest defense.

### For Policy and Regulatory Professionals

- **Standards are where the law gets specific** - If you want to understand what eIDAS 2.0 actually requires in practice, read the standards, not just the Regulation text.
- **Standards lag behind policy** - There is typically an 18-36 month gap between a legal obligation entering into force and a harmonized standard being available. This gap creates uncertainty and requires interim guidance from supervisory authorities.

---

# Continue Learning

To go deeper, explore:

- [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) - Overview of the Regulation itself.
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - How the wallet architecture incorporates these standards.
- [Legal Sources](/learn/legal-sources/) - Full text of the Regulation, Implementing Acts, and referenced standards.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).