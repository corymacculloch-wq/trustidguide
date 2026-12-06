---
title: "Trust Service Provider (TSP)"
description: "Trust Service Provider (TSP) is, in the context of eIDAS 2.0, an entity that provides one or more trust services—such as electronic signatures, seals, timestamps, or certificates—designed to ensure trust, integrity, and authenticity in electronic transactions under EU law."
section: "Glossary"
draft: true
---

# Trust Service Provider (TSP)

Short Definition: Trust Service Provider (TSP) is, in the context of eIDAS 2.0, an entity that provides one or more trust services—such as electronic signatures, seals, timestamps, or certificates—designed to ensure trust, integrity, and authenticity in electronic transactions under EU law.
Audience Level: Beginner → Intermediate
Category: Actors
Tags: Cross-Border, Trust Services, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 20, 2025
Next Review: June 18, 2026
Slug: glossary-trust-service-provider-tsp
Acronym: TSP

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) is an entity that provides one or more [Trust Services](/glossary/terms/trust-services/) - such as electronic signatures, seals, time stamps, or certificates - designed to ensure trust, integrity, and authenticity in electronic transactions under EU law.

---

## 🔗 Closely Related Terms

- **[Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/)** - A [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) that meets enhanced regulatory requirements and is formally granted qualified status by a supervisory authority.
- **[Trust Services](/glossary/terms/trust-services/)** - The regulated services (for example, electronic signatures, seals, timestamps, or electronic attestations of attributes) that a [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) offers to users and relying parties.
- **[Electronic Signature](/glossary/terms/electronic-signature/)** - A specific type of trust service that may be offered by a TSP or QTSP, depending on the assurance level and whether the service is qualified.
- **Certificate Authority (CA)** - A technical operator that issues digital certificates; many CAs act as trust service providers, but not every CA is regulated as a TSP under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

### 🔍 Difference in one sentence

A [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) is the regulated organization that provides one or more [Trust Services](/glossary/terms/trust-services/), whereas related terms such as QTSP, trust service, or certificate authority refer to specific regulatory statuses, services, or technical roles.

## ❌ Common Misunderstandings

### Misconception #1 - Every TSP is qualified

**Misunderstanding:** Any provider listed as a Trust Service Provider automatically enjoys qualified status.

**Reality:** Qualification requires a separate accreditation and supervisory decision; many TSPs operate as non-qualified providers.

### Misconception #2 - Same as a certificate authority in all cases

**Misunderstanding:** Every certificate authority is a Trust Service Provider under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

**Reality:** Only those CAs that provide regulated trust services within the scope of eIDAS are TSPs; others may issue certificates without falling under the Regulation.

### Misconception #3 - Only public authorities can be TSPs

**Misunderstanding:** Trust Service Providers must be government bodies or public institutions.

**Reality:** Most TSPs are private commercial entities that operate under regulatory supervision.

### Misconception #4 - All trust services have the same legal effect

**Misunderstanding:** Any trust service provided by a TSP has the same legal strength as a qualified electronic signature.

**Reality:** Legal effects depend on the specific service and whether it is qualified; only certain services, such as qualified electronic signatures, obtain handwritten-signature equivalence.

## 🧩 Multiple Meanings

### 🏛 Legal meaning

A **Trust Service Provider** is any natural or legal person that provides one or more trust services as defined under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), whether those services are qualified or non-qualified.

### 🛠 Technical meaning

From a technical perspective, a Trust Service Provider operates systems such as certificate authorities, timestamp servers, signing or sealing services, and validation services that deliver cryptographic trust functions in line with applicable standards.

### 💬 Common or industry use

In industry discussions, the term is often used to describe vendors that run **digital signing platforms**, **certificate services**, or **digital identity and trust backends**, even when those services are not formally qualified under eIDAS.

### 🧾 One meaning or several

For this term, there is **one core legal concept** in eIDAS - a provider of one or more trust services - with closely aligned technical and industry usage focusing on organizations that run trust-enabling infrastructure and services.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

At concept level, a Trust Service Provider is a **regulated trust anchor** responsible for enabling confidence, reliability, and accountability in electronic transactions.

### Implementation-level meaning

At implementation level, a Trust Service Provider is an organization that runs secure cryptographic infrastructure, identity proofing processes, lifecycle management, and audit controls to deliver trust services.

### Instance-level meaning

At instance level, a Trust Service Provider is a specific company or public body that issues certificates, operates signing platforms, delivers timestamping or archival services, and appears in trusted lists used by relying parties.

## 🧑‍💼 Role-Based Meaning

### 🏛 Legal or regulatory role

- **Trust Service Provider** - The regulated entity that provides one or more trust services and is subject to baseline obligations and liability under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- **Qualified Trust Service Provider (QTSP)** - A Trust Service Provider that has been audited and granted qualified status, and that can offer qualified trust services with enhanced legal effects.
- **Supervisory Authority** - The regulator that authorizes and supervises TSPs and QTSPs.

### 🧪 Technical or protocol role

- **Issuer** - Issues certificates, electronic attestations of attributes, or other cryptographic proofs used in protocols.
- **Service operator** - Runs signing, sealing, timestamping, validation, and archival endpoints that other systems call.

### 🌍 Ecosystem role

- Commercial signing platforms used by enterprises.
- Certificate authorities offering certificates for electronic signatures, seals, or website authentication.
- Timestamp and archival service providers supporting long-term validation.
- Identity and wallet backend providers that expose trust services to wallets or relying parties.

## 🎨 Analogy & Contrasts

A Trust Service Provider is like a **regulated digital notary and record office** combined - it certifies identities and events in the digital world so that others can trust them, while only some providers that meet stricter conditions obtain qualified status with stronger legal effects.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/) is an entity that provides one or more [Trust Services](/glossary/terms/trust-services/). These services may include electronic signatures, seals, timestamps, certificates, or electronic attestations of attributes, and they are designed to provide reliability, integrity, authenticity, and non-repudiation for electronic transactions under EU law.

A TSP can operate as either a non-qualified or a qualified provider. Non-qualified TSPs provide services without the enhanced presumptions and stricter liability regime that qualification brings, while Qualified Trust Service Providers (QTSPs) undergo formal audits and authorization and can offer qualified trust services with stronger legal effects.

## 🧠 Memory hook

TSP = **provider of digital trust services**.

QTSP = **TSP plus formal qualification and stronger legal effects**.

## 💬 Super simple version

A Trust Service Provider is a company or public body that runs the digital services that make online documents, identities, and transactions legally trustworthy.

## ⭐ Why this matters

- Assigns **clear responsibility** for the operation and reliability of digital trust infrastructure.
- Links **technical trust mechanisms** (like certificates and signatures) to **legal accountability** under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- Enables **cross-border recognition** of trust services across the EU, supporting a single digital market.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Definition of trust service provider**

[**Article 3(19)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of trust service provider**

‘trust service provider’ means a natural or a legal person who provides one or more trust services either as a qualified or as a non-qualified trust service provider;

[**Article 3(17)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of qualified trust services**

‘qualified trust service’ means a trust service that meets the applicable requirements laid down in this Regulation;

[**Article 3(16)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of trust services**

‘trust service’ means an electronic service normally provided for remuneration which consists of any of the following:

(a)

the issuance of certificates for electronic signatures, certificates for electronic seals, certificates for website authentication or certificates for the provision of other trust services;

(b)

the validation of certificates for electronic signatures, certificates for electronic seals, certificates for website authentication or certificates for the provision of other trust services;

(c)

the creation of electronic signatures or electronic seals;

(d)

the validation of electronic signatures or electronic seals;

(e)

the preservation of electronic signatures, electronic seals, certificates for electronic signatures or certificates for electronic seals;

(f)

the management of remote electronic signature creation devices or remote electronic seal creation devices;

(g)

the issuance of electronic attestations of attributes;

(h)

the validation of electronic attestation of attributes;

(i)

the creation of electronic timestamps;

(j)

the validation of electronic timestamps;

(k)

the provision of electronic registered delivery services;

(l)

the validation of data transmitted through electronic registered delivery services and related evidence;

(m)

the electronic archiving of electronic data and electronic documents;

(n)

the recording of electronic data in an electronic ledger;

<aside>
💡

**Commentary**

- Qualified status
    
    The definition's essence lies in the word **"granted the qualified status"**. This is not a self designation. It implies a rigorous process:
    
    - **Audit and compliance** - A provider must subject its entire operation, including its internal policies, security measures, and technology, to an audit by an accredited **Conformity Assessment Body (CAB)**. This audit verifies continuous compliance with the requirements of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
    - **Supervisory approval** - Following a successful audit, the provider must be authorized by the relevant supervisory body in the Member State. Only upon this authorization is the provider added to the **EU Trusted List**, which grants it qualified status.
- The scope of services
    
    A [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) is an organization whose services carry the highest legal assurance in the digital market. It is the only type of provider that can issue:
    
    - **Qualified certificates for electronic signatures (QCS)**
    - **Qualified certificates for electronic seals (QCSeals)**
    - **Qualified electronic attestations of attributes (QEAA)**
    
    This distinction is key. An ordinary **Trust Service Provider (TSP)** can provide basic electronic signatures, but only a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) can issue a **Qualified Electronic Signature (QES)**, which has the equivalent legal effect of a handwritten signature.
    
- Heightened liability and regulatory burden
    
    Because [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/)s are entrusted with issuing digital proofs of data with presumed validity, they face a higher burden of liability and supervision than non regulated providers of [Trust Services](/glossary/terms/trust-services/).
    
    - **Continuous supervision** - [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/)s are subject to mandatory, regular audits and strict oversight by national supervisory bodies. This ensures that the high level of trust is continuously maintained, not just at the point of initial authorization. As part of this supervision, such providers must among other things ensure they have sufficient financial resources ([(c)](/learn/legal-sources/primary-sources/eidas-2-0/)), ensure their client facing terms and conditions contain certain consumer protection safeguards ([(d)](/learn/legal-sources/primary-sources/eidas-2-0/)), and notify the supervisory authorities of certain actions.
    - **Liability** - All providers of [Trust Services](/glossary/terms/trust-services/) may be liable to users under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/). However, [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/)s have a higher burden in proving non fault compared to unregulated providers.
</aside>

### **Liability of trust service providers**

**Article 13**

**Liability of trust service providers**

Providers of [Trust Services](/glossary/terms/trust-services/) may be liable to third parties for damages caused by their failure to comply with [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

Notwithstanding paragraph 2 of this Article and without prejudice to Regulation (EU) 2016/679, trust service providers shall be liable for damage caused intentionally or negligently to any natural or legal person due to a failure to comply with the obligations under this Regulation. Any natural or legal person who has suffered material or non-material damage as a result of an infringement of this Regulation by a trust service provider shall have the right to seek compensation in accordance with Union and national law.

<aside>
💡

**Commentary**
[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) establishes a **general civil-liability regime for trust service providers (TSPs)** and, crucially, introduces a **dual burden-of-proof model** that sharply distinguishes **qualified** from **non-qualified** trust service providers.

In addition, under Article 16 providers of [Trust Services](/glossary/terms/trust-services/) may also face administrative penalties of EUR 5 000 000 or 1 % of the total worldwide annual turnover.

</aside>

<aside>
💡

**Commentary**

- Analysis of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
    
    [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) establishes a **general civil-liability regime for [Trust Service Provider (TSP)](/glossary/terms/trust-service-provider-tsp/)s** and, crucially, introduces a **dual burden-of-proof model** that sharply distinguishes **qualified** from **non-qualified** trust service providers. It is one of the clearest expressions of how eIDAS translates regulatory status into legal risk allocation.
    
    - General liability principle - fault-based but comprehensive
        
        The first paragraph lays down a **horizontal liability rule**:
        
        - **All trust service providers** (qualified and non-qualified)
        - are liable for **material and non-material damage**,
        - caused **intentionally or negligently**,
        - by a **failure to comply with obligations under eIDAS**.
        
        Several points are legally significant:
        
        - Liability is **not limited to specific trust services** (for example, signatures or certificates); it applies to any breach of eIDAS obligations.
        - Both **users and relying parties** are protected (“any natural or legal person”).
        - The provision explicitly preserves **GDPR remedies** ("without prejudice to Regulation (EU) 2016/679"), meaning eIDAS liability is additional, not substitutive.
        
        This confirms that eIDAS trust services operate within a **full civil-law accountability framework**, not merely administrative supervision.
        
    - Right to compensation - enforceable private-law remedy
        
        The provision explicitly grants injured persons the **right to seek compensation** under Union and national law. This is important:
        
        - It confirms **direct effect in private-law disputes**, not just regulatory enforcement.
        - It integrates eIDAS into national tort and contract law systems.
        - It ensures that trust in trust services is backed by **judicially enforceable remedies**, not only supervisory sanctions.
    - Burden of proof for non-qualified trust service providers
        
        For **non-qualified trust service providers**, the rule is orthodox:
        
        > The burden of proving intention or negligence lies with the claimant.
        > 
        
        This reflects the fact that non-qualified trust services:
        
        - are permitted but **not subject to ex ante regulatory certification**,
        - do not benefit from statutory presumptions of reliability.
        
        Doctrinally, non-qualified providers operate closer to **ordinary market actors**. Trust in their services must be established ex post, including proof of fault if damage occurs.
        
    - Presumption of fault for qualified trust service providers
        
        The third paragraph introduces a **radically different liability model** for **qualified trust service providers (QTSPs)**:
        
        > Intention or negligence shall be presumed, unless the QTSP proves the damage occurred without intention or negligence.
        > 
        
        This is a **reversal of the burden of proof**.
        
        Legal significance:
        
        - Claimants do **not** need to prove fault.
        - The QTSP must actively demonstrate absence of fault.
        - Liability risk is therefore **structurally higher** for QTSPs.
    - Relationship to the trust hierarchy under eIDAS
        
        This provision mirrors the broader eIDAS architecture:
        
        | Status | Legal effects | Burden of proof |
        | --- | --- | --- |
        | Non-qualified TSP | Limited, no presumptions | On claimant |
        | Qualified TSP | Strong legal presumptions | On provider |
        
        Thus, **qualification is not merely a benefit**; it is a **liability multiplier**.
        
    - Liability limitation through transparent use restrictions
        
        Paragraph 2 recognises that trust services are often designed for **specific purposes, contexts, or risk profiles**, and that it would be disproportionate to hold providers liable for uses that clearly exceed those boundaries.
        
        **Two cumulative conditions**
        
        A trust service provider may avoid liability **only if both conditions are met**:
        
        1. **Advance information to customers**
            
            The provider must **duly inform its customers in advance** of the limitations on the use of the service. This requires:
            
            - clear, intelligible communication,
            - provided before the service is relied upon,
            - describing functional, legal, or contextual limits (for example, "not for high-value transactions", "not equivalent to a handwritten signature").
        2. **Recognisability to third parties**
            
            The limitations must also be **recognisable to third parties**, meaning relying parties must be able to detect - through certificates, metadata, policy information, or other technical means - that the service is subject to specific constraints.
            
        
        This second condition is doctrinally crucial. It prevents providers from shifting risk onto unsuspecting relying parties through hidden or purely contractual disclaimers.
        
    - Legal effect - exclusion of liability for excess use
        
        Where both conditions are satisfied, the provider **“shall not be liable for damages arising from the use of services exceeding the indicated limitations.”**
        
        - for failures within the stated scope of the service,
        - for misleading or unclear limitation statements,
        - or for breaches of mandatory eIDAS obligations.
        
        Instead, it draws a **boundary of responsibility**: the provider is liable for what it undertakes to do - but not for what others choose to do beyond that undertaking.
        
        This limitation applies to **both qualified and non-qualified trust service providers**, but its practical relevance differs:
        
        - For **non-qualified trust services**, scope limitations are common and expected; liability will often hinge on whether limits were clearly communicated.
        - For **qualified trust services**, scope limitations are narrower because qualification itself implies a high and standardised level of reliability. Nonetheless, even qualified services may have contextual limits (for example, value caps, purpose restrictions), which must be clearly signalled.
        - For **qualified trust services**, scope limitations are narrower because qualification itself implies a high and standardised level of reliability. Nonetheless, even qualified services may have contextual limits (for example, value caps or purpose restrictions), which must be clearly signalled.
</aside>

## 📜 Other laws

For Trust Service Providers, the main detailed legal framework is [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/). Other EU and national laws interact with TSP obligations rather than redefining the core concept.

### GDPR - Data protection duties for TSPs

Trust Service Providers that process personal data (for example, in identity proofing, certificate issuance, logging, or incident management) are controllers or processors under Regulation (EU) 2016/679 (GDPR).

**Relevance for TSPs**

- TSPs must implement appropriate technical and organizational measures to protect personal data used in trust services.
- Incident reporting, logging, and evidence preservation must respect data minimisation, purpose limitation, and storage limitation principles.
- Where a TSP acts as a processor for a customer (for example, a signing platform used by a bank), controller–processor contracts must align with both GDPR and eIDAS obligations.

**Commentary**

GDPR does not create a separate definition of Trust Service Provider, but it **shapes how TSPs design their systems**. In practice, a TSP must show that the same controls that support high assurance (for example, strong authentication, detailed logging, backup and recovery) are also **compatible with data protection by design and by default**.

### National civil law and sectoral rules

National contract and tort law govern how damages are claimed and quantified when a TSP fails to meet its obligations. Sector-specific rules (for example, in finance or health) may impose additional requirements on how trust services are used (or which types of signatures are acceptable) in that sector.

**Commentary**

These frameworks usually **do not redefine TSPs**, but they influence:

- what level of signature or trust service is acceptable for a given transaction,
- what additional duties (for example, consumer protection or financial regulation) apply to a provider offering trust services into a regulated sector.

## 🌐 Technical standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. Key references for Trust Service Providers include:

- **ETSI EN 319 401** - Defines the general policy and security requirements for Trust Service Providers that support electronic signatures, seals, time stamps, and related services.
- **ETSI EN 319 411-1 / 319 411-2** - Specify requirements for TSPs issuing certificates for electronic signatures and seals, including qualified certificates under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- **ETSI EN 319 421** - Sets out policy and security requirements for TSPs providing time-stamping services.
- **ETSI EN 319 401-based profiles for remote signing** (for example, EN 419 241 series) - Describe how TSPs implement secure remote signature creation and management services that can support qualified signatures.

Together, these standards act as the **technical backbone** for TSPs - they provide concrete controls and audit criteria that supervisory authorities and conformity assessment bodies use to determine whether a provider can be trusted to operate as a TSP or QTSP.

---

# 🟨 Layer 3 - Technical Overview - How it Works

## 🔧 Example architecture

### Diagram - process flow

```
Organization
   ↓ applies or onboards as provider
Supervisory Authority / Accreditation Body
   ↓ audits and authorises
Trust Service Provider (TSP)
   ↓ operates trust services (signing, timestamping, certificates)
Users and Relying Parties
   ↓ rely on services and legal effects

```

### Diagram - issuer-holder-verifier

```
Trust Service Provider (Issuer) ──issues──► Certificate or QEAA ──held by──► Holder or System ──presents──► Verifier / Relying Party

```

### Diagram - subset relationship (concept ⊆ concept)

```
┌──────────────────────────────────┐
│        Trust Service Providers   │
│   ┌────────────────────────────┐ │
│   │  Qualified Trust Providers │ │
│   └────────────────────────────┘ │
└──────────────────────────────────┘

```

### Diagram - hierarchy (parent → child terms)

```
Trust Service Provider
   ├── Electronic Signature Service Provider
   ├── Electronic Seal Service Provider
   ├── Electronic Time Stamp Provider
   └── Electronic Registered Delivery Service Provider

```

### Diagram - actor roles

```
Legal actor - Trust Service Provider
       ▲
       │ provides regulated services to
       ▼
Technical actor - service endpoints and APIs
       ▲
       │ relied on by
       ▼
Holder or relying party (user, organisation, system)

```

## 📖 Examples and stories

### Example 1 - Simple use case

A mid-sized retailer in one Member State uses an online signing platform operated by a Trust Service Provider to have customers sign electronic contracts. The TSP issues the certificates, manages the signing keys, and keeps evidence of each transaction so that, if a dispute arises, the retailer can prove who signed what and when.

### Example 2 - Advanced cross-border use case

A Qualified Trust Service Provider operates a remote signing service that issues qualified certificates and supports Qualified Electronic Signatures (QES) for public sector portals across multiple EU countries. Citizens authenticate with their national eID, trigger a qualified signature through the QTSP’s service, and the resulting QES is accepted by courts and administrations across the EU as equivalent to a handwritten signature, backed by the QTSP’s higher liability and continuous supervision.

---

# 🔎 Continue Learning

---

- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Shows how qualification changes legal effects and liability compared to baseline TSPs.
- [Trust Services](/glossary/terms/trust-services/) - Explains the underlying services that TSPs provide under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- [Electronic Signature](/glossary/terms/electronic-signature/) - Connects TSPs to signature types and their legal recognition.
- [Reference Standards](/learn/reference-standards/) - Provides the standards context for how TSPs implement and prove conformity for their services.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).