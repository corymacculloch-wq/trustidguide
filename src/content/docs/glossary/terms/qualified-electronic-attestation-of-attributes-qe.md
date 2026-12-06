---
title: "Qualified Electronic Attestation of Attributes (QEAA)"
description: "Qualified Electronic Attestation of Attributes (QEAA) is, in the context of eIDAS 2.0, an electronic attestation of attributes issued by a Qualified Trust Service Provider that meets regulatory requirements and enables attributes to be authenticated with enhanced legal trust and cross-border recognition."
section: "Glossary"
draft: true
---

# Qualified Electronic Attestation of Attributes (QEAA)

Short Definition: Qualified Electronic Attestation of Attributes (QEAA) is, in the context of eIDAS 2.0, an electronic attestation of attributes issued by a Qualified Trust Service Provider that meets regulatory requirements and enables attributes to be authenticated with enhanced legal trust and cross-border recognition.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Attributes, Authentication, High Assurance, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 22, 2025
Next Review: April 17, 2026
Slug: glossary-qualified-electronic-attestation-of-attributes
Acronym: QEAA

# 📘 Quick Overview

Under eIDAS 2.0, a [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) is an [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) issued by a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) that meets Annex V requirements and allows specific facts about a person or organisation to be authenticated across the EU with enhanced legal trust and cross-border recognition.

---

## 🔗 Closely Related Terms

- [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) - Baseline form of attribute attestation of which QEAAs are a high assurance qualified subset.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Only type of trust service provider authorised to issue QEAAs.
- **Qualified Trust Services** - Trust services that meet additional requirements and benefit from enhanced legal effects and presumptions under eIDAS 2.0.
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - Primary holder and presentation environment for QEAAs.
- [Relying Party](/glossary/terms/relying-party/) - Entity that authenticates and relies on attributes using a QEAA.

### 🔍 Difference in One Sentence

A QEAA is an EAA that has been issued by a QTSP in compliance with Annex V so that the law attaches higher harmonised trust and legal effects to the attestation and to how relying parties may use it.

## ❌ Common Misunderstandings

### Misconception #1 - QEAA equals identity credential

**Misunderstanding** - A QEAA is a full digital identity credential for a person.

**Reality** - A QEAA authenticates specific attributes such as age, role, or licence status and not the person overall identity, even though identity checks may be part of issuance.

### Misconception #2 - Qualified means more or different attributes

**Misunderstanding** - Qualified means that a QEAA must include more attributes or different categories of data than an ordinary EAA.

**Reality** - Qualification does not change which attributes can be included and instead changes the legal assurance issuance requirements and trust level attached to the attestation.

### Misconception #3 - Any trust service provider can issue QEAAs

**Misunderstanding** - Any trust service provider offering attribute attestations can label them as QEAAs.

**Reality** - Only a QTSP that has passed conformity assessment and is supervised and listed on the EU Trusted List may issue QEAAs.

### Misconception #4 - QEAAs are always mandatory

**Misunderstanding** - Relying parties must always require QEAAs wherever attributes are needed.

**Reality** - In many use cases non qualified EAAs or other evidence may be sufficient and QEAAs become particularly important where legislation or supervision expects high assurance and cross border recognition.

## 🧩 Multiple Meanings

For this term there is one primary meaning used consistently across legal technical and industry contexts but it can be viewed through different lenses.

### 🏛 Legal Meaning

Under eIDAS 2.0 a QEAA is an electronic attestation of attributes that is issued by a QTSP and complies with Annex V which gives it harmonised legal effects stronger presumptions of reliability and cross border recognition across the EU.

### 🛠 Technical Meaning

Technically a QEAA is a digitally signed and integrity protected data structure that encodes verified attributes qualified status indicators and lifecycle information and is designed to be issued to and presented from user controlled wallets or equivalent technical means.

### 💬 Common / Industry Use

In practice, practitioners often speak of qualified attribute credentials or qualified attestations when referring to QEAAs (Qualified Electronic Attestations of Attributes), especially in the context of EUDI Wallet pilots and verifiable credential ecosystems.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

A QEAA is a legal and technical mechanism for high assurance cross border attribute authentication that regulators service providers and users can rely on with predictable legal consequences.

### Implementation-level meaning

A QEAA is implemented as a structured signed electronic object that follows ETSI W3C and related technical profiles including requirements for identity or attribute proofing secure key management revocation or status checks and interoperability with wallet protocols.

### Instance-level meaning

An individual QEAA might be a specific attestation such as this person is over 18 this person is a member of the bar in member state X or this organisation is listed in the company register stored in a user wallet and presented to a particular relying party.

## 🧑‍💼 Role-Based Meaning

### Legal actor - regulatory role

- **Issuer** - QTSP that has been qualified and is supervised under eIDAS 2.0.
- **Supervisor** - National supervisory authority responsible for overseeing QTSPs and maintaining the national segment of the EU Trusted List.
- **Relying Party** - Public or private entity that is entitled or required to accept QEAAs as evidence of particular attributes.

### Technical actor - protocol role

- **Issuer** - Technical service that generates signs and manages QEAAs on behalf of the QTSP.
- **Holder** - Person or organisation controlling the wallet or technical environment in which the QEAA is stored.
- **Verifier** - System endpoint that validates the QEAA signature checks issuer qualification and status and evaluates revocation or validity information.

### Ecosystem actor

- Public authorities acting as regulators or service providers.
- Financial institutions and other regulated entities applying know your customer or access control rules.
- Professional bodies and registries for example bar associations and company registers whose data is used in attribute verification.
- Digital platforms and online services that rely on attribute based access or eligibility checks.

## 🎨 Analogy & Contrasts

A QEAA is like a government certified letter confirming a specific fact about you and not your full identity and the qualified label is similar to the letter being issued by an authority that follows strict regulator approved procedures.

---

# 🟦 Layer 1 - Meaning & Explanation

Under eIDAS 2.0, a Qualified Electronic Attestation of Attributes is a specific type of Electronic Attestation of Attributes that is issued by a QTSP and meets detailed Annex V requirements, so that relying parties across the EU can treat the attested attributes as highly reliable.

Qualified Electronic Attestations of Attributes allow specific facts about a person or organisation to be proven online with high legal trust and predictable evidential value. Instead of sending scans of documents or repeating manual checks a holder can present a QEAA from a wallet or similar application and the relying party can validate that the attributes were issued by a supervised listed QTSP under harmonised EU rules. This is intended to reduce friction in compliance heavy processes while supporting data minimisation and user control.

## 🧠 Memory Hook

Golden modular reusable trust elements.

## 💬 Super Simple Version

It is a legally trusted digital proof about a specific fact about you issued by an EU approved trust service provider.

## ⭐ Why This Matters

- Reduces repeated identity and attribute checks by allowing re use of trusted attestations across services and borders.
- Supports data minimisation by letting users share only the attributes needed for a transaction and not their full identity.
- Gives regulators and relying parties a harmonised high assurance way to recognise attributes with strong evidential value.

---

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS - eIDAS 2.0

QEAAs are explicitly defined and structured in eIDAS 2.0 as part of the broader move toward attribute based wallet centric trust services.

### Definition of qualified electronic attestation of attributes

[Article 3(45)](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of qualified electronic attestation of attributes**

‘qualified electronic attestation of attributes’ means an electronic attestation of attributes which is issued by a qualified trust service provider and meets the requirements laid down in Annex V;

<aside>
💡

**Commentary**

- Definition
    
    [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) identifies the highest level of legal assurance for attribute based authentication within the EU digital trust framework.
    
    Doctrinally the concept of a qualified electronic attestation of attributes extends the core eIDAS logic previously applied to signatures seals and certificates into the realm of attribute based authentication. It enables high assurance selective disclosure of verified attributes while preserving legal certainty interoperability and user control across the EU internal market.
    
- Subset of EAAs
    
    First the definition makes clear that a qualified EAA is a specific subset of electronic attestations of attributes. Functionally it serves the same purpose as any EAA allowing particular attributes such as age professional status or entitlement to be authenticated without necessarily revealing full identity. The concept of qualification does not change what the attestation does and instead changes how much legal trust the Regulation attaches to it.
    
- Issued by QTSPs
    
    Second the attestation must be issued by a qualified trust service provider QTSP. This is legally decisive. QTSPs are entities that have undergone a formal conformity assessment are subject to ongoing supervision by a national supervisory authority and are listed on the EU Trusted List. The qualification of the provider transforms the attestation from a privately issued claim into a regulatorily assured trust instrument.
    
- Annex V Requirements
    
    Third the attestation must meet the requirements laid down in Annex V. Annex V specifies mandatory content security and lifecycle requirements ensuring that qualified EAAs are issued following rigorous identity or attribute verification processes protected against forgery and misuse and reliably verifiable over time. These requirements operationalise the abstract notion of trust into concrete technical and organisational safeguards.
    
- Significance
    
    The combined effect of these elements is that qualified EAAs benefit from enhanced legal reliability and cross border recognition. While non qualified EAAs may be perfectly functional and lawful their evidential value must be assessed case by case. Qualified EAAs by contrast are designed to be presumed reliable because both the issuer and the attestation itself are subject to harmonised EU standards.
    
</aside>

## 📜 Other Laws

For many use cases QEAAs will interact with sectoral and national laws such as anti money laundering rules professional regulation and access control for public services. At the time of writing detailed cross references are still emerging as member states and EU legislation specify where QEAAs are expected or preferred as evidence of attributes.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below.

- **ETSI TS 119 461 - ETSI TS 119 462** - Policy and technical requirements for attestations of attributes including profiles for qualified issuance and validation.
- **ETSI EN 319 401** - General requirements for trust service providers.
- **W3C Verifiable Credentials Data Model** - Common data model used by many QEAA implementations.
- **OpenID4VC - OpenID4VP** - Protocols enabling issuance and presentation.

---

# 🟨 Layer 3 - Technical Overview - How it Works

A QEAA is issued stored and presented through controlled trust flows.

## 🔧 Example Architecture or Flow

```
Diagram - Issuer holder verifier flow

QTSP Attribute Issuer
        │ issues QEAA
        ▼
Qualified Electronic Attestation of Attributes
        │ held by
        ▼
Holder EUDI Wallet
        │ presents
        ▼
Relying Party Verifier
```

## 📖 Example Architecture or Flow - Stories

**Simple Example**

A student presents a QEAA confirming university enrolment to access a public transport discount. The transport operator validates the QEAA checks that the issuer is a QTSP on the EU Trusted List and grants the discount without asking for additional documents.

**Advanced Example**

A regulated financial platform accepts a QEAA confirming beneficial owner status issued by a QTSP to satisfy cross border AML onboarding requirements without re verification. The platform logs the validation result as part of its compliance file and can demonstrate in audits that it relied on a harmonised EU trust instrument.

---

# 🔎 Continue Learning

---

- [Electronic Attestation of Attributes (EAA)](/glossary/terms/electronic-attestation-of-attributes-eaa/) - Baseline electronic attestation of attributes on which QEAAs build.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Only entities authorised to issue QEAAs.
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - Primary environment for holding and presenting QEAAs.
- [Relying Party](/glossary/terms/relying-party/) - Entity that validates and relies on QEAAs.
- [Reference Standards](/learn/reference-standards/) - Overview of standards that shape how QEAAs are implemented.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details please see [About Us](/about-us/).