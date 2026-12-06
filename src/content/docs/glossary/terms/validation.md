---
title: "Validation"
description: "Validation is, in the context of eIDAS 2.0, the process of verifying and confirming that an electronic signature, certificate, or attestation meets the requirements of the Regulation and can be relied upon for its intended legal effect."
section: "Glossary"
draft: true
---

# Validation

Short Definition: Validation is, in the context of eIDAS 2.0, the process of verifying and confirming that an electronic signature, certificate, or attestation meets the requirements of the Regulation and can be relied upon for its intended legal effect.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Authentication, High Assurance, Validation, Verification, Verifier, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 21, 2025
Next Review: June 25, 2026
Slug: glossary-validation

# 📘 Quick Overview

[Validation](/glossary/terms/validation/) is the legally defined process of verifying and confirming that electronic data - such as an electronic signature, certificate, or attestation - meet the requirements of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and can be relied upon for their intended legal effect.

Validation combines technical checks with legal and regulatory assessment. It is the final step that decides whether digital evidence can be treated as legally reliable under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

---

## 🔗 Closely Related Terms

- **Verification** - A technical check of correctness. Validation includes verification but adds legal assessment.
- [Authentication](/glossary/terms/authentication/) - Enabling the confirmation of electronic identification of a person or the origin and integrity of data in electronic form. Establishes identity at a point in time. Validation assesses the correctness of evidence after creation.
- **Signature validation data** - Data used during validation to verify an electronic signature.
- [Trust Services](/glossary/terms/trust-services/) — Many trust services exist primarily to enable legally reliable validation.
- **Relying party** - The actor that performs or depends on validation outcomes.

## ❌ Common Misunderstandings

### Misconception #1 - Validation is just a cryptographic check

**Misunderstanding:** Validation is simply verifying that a signature is cryptographically correct.

**Reality:** Validation combines technical verification with legal and regulatory compliance checks under eIDAS requirements.

### Misconception #2 - Validation creates trust

**Misunderstanding:** The validation process itself creates trust in electronic data.

**Reality:** Validation assesses whether the trust requirements established by eIDAS were met at the time of creation.

### Misconception #3 - Validation happens only once

**Misunderstanding:** Electronic signatures or seals are validated once when created and never need to be validated again.

**Reality:** Validation may be performed repeatedly long after creation, such as when presented as evidence in court or reviewed by relying parties.

## 🧩 Multiple Meanings

### 🏛 Legal meaning

Under eIDAS, **validation** is a legally defined process that confirms whether electronic data comply with the Regulation and therefore qualify for the legal effects assigned by law.

### 🛠 Technical meaning

Technically, validation involves cryptographic verification, certificate chain checking, revocation status checks, timestamp validation, and integrity confirmation.

### 💬 Common or industry use

Often used loosely to mean "checking if something works" without reference to legal compliance or evidentiary standards.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

A mechanism for transforming raw electronic data into legally reliable evidence.

### Implementation-level meaning

A set of automated and manual checks performed by software, services, or relying parties against regulatory criteria.

### Instance-level meaning

A specific act of checking a given signature, certificate, or attestation at a particular time.

## 🧑‍💼 Role-Based Meaning

### Legal or regulatory roles

- **Relying party** - Assesses validity for legal reliance.
- **Court or authority** - Performs or reviews validation retrospectively.

### Technical or protocol roles

- **Validator** - Software or service executing validation logic.
- **Trust Service Provider (TSP)** - Supplies data and services enabling validation.

### Ecosystem actors

- Banks.
- Public authorities.
- Courts.
- Wallet providers.
- Online platforms.

## 🎨 Analogy & Contrasts

Validation is like a structured legal inspection of digital evidence. Technical checks (verification) are the tools. Validation is the final inspection report that says whether the evidence meets the regulatory standard.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Validation](/glossary/terms/validation/) is the legally defined process of verifying and confirming that electronic data - such as an electronic signature, certificate, or attestation - meet the requirements of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and can be relied upon for their intended legal effect.

Validation sits where technical results meet legal consequences. It takes cryptographic outcomes, certificate status information, and trust service context and turns them into a decision about whether an electronic act should benefit from the legal effects that eIDAS attaches to signatures, seals, and related services.

## 🧠 Memory Hook

**Validate = “Does this meet the rules?”**

## 💬 Super Simple Version

Validation checks whether digital data follow the law and can be trusted.

### 🔍 Difference in One Sentence

Verification checks whether data are mathematically correct. Validation confirms whether they are legally acceptable.

## ⭐ Why This Matters

- Determines whether electronic signatures are legally effective.
- Enables courts and authorities to rely on digital evidence.
- Reduces the risk of relying on invalid or compromised data.
- Connects technical operations to liability and regulatory compliance.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS and eIDAS 2.0

### **Definition of validation**

[**Article 3(41)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of validation**

‘validation’ means the process of verifying and confirming that data in electronic form are valid in accordance with this Regulation;

<aside>
💡

**Commentary**

- The Definition
    
    The definition of **"validation"** describes a legally structured process through which electronic data - most notably electronic signatures and electronic seals - are assessed for compliance with the standards and requirements laid down by the Regulation.
    
    - Not Simply Technical
        
        At a general level, *validation* means the **process of verifying and confirming that data in electronic form are valid**. Crucially, [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) does not treat validity as a purely technical notion. Validation is not limited to checking whether a cryptographic operation succeeds. It is a broader assessment that asks whether the electronic data meet the **legal and technical criteria prescribed by the Regulation**.
        
        This is evident when validation is read together with the substantive provisions governing electronic signatures and seals. For example, Article 32 specifies what must be verified when validating a Qualified Electronic Signature (QES), including the correctness of the signature, the validity of the certificate at the time of signing, and the integrity of the signed data. Validation therefore combines **technical verification** (for example, cryptographic integrity) with **regulatory compliance** (for example, certificate status and Trust Service Provider requirements).
        
    - Timing
        
        Doctrinally, validation performs an **ex post control function**. While signature or seal creation occurs at a single moment in time, validation occurs later - by a relying party, authority, or court - to determine whether the electronic data should be trusted and what legal effects should follow. Validation thus enables electronic evidence to be assessed systematically and consistently across Member States.
        
    - "in accordance with this Regulation"
        
        Finally, the reference to "in accordance with this Regulation" is decisive. It confirms that validation is not defined by private standards or ad hoc practices, but by **EU law itself**. Validation is the mechanism through which eIDAS operationalises legal trust. Only data that pass validation under the Regulation’s criteria can benefit from the legal presumptions and effects that eIDAS attaches to electronic signatures, seals, and related trust services.
        
</aside>

<aside>
💡

**Commentary - Authentication vs verification vs validation**

- Authentication - a defined process of identity, origin, and integrity confirmation
    - Authentication is an expressly defined legal term in eIDAS (Article 3(5)). It refers to an electronic process that enables confirmation of either:
        - the electronic identification of a natural or legal person, or
        - the origin and integrity of data in electronic form.
    - Legally, authentication answers the question - can we be confident who is behind this electronic act, or where this data comes from, and that it has not been altered? Authentication is therefore fact-establishing. It produces electronic assurance about identity or data, but it does not assess whether that assurance meets any particular regulatory threshold or legal standard beyond the fact of confirmation itself.
    - Authentication is used across multiple eIDAS contexts, including electronic identification schemes, electronic signatures and seals, and website authentication.
- Verification - a technical activity without autonomous legal status
    - Verification is not defined as a standalone legal concept in eIDAS, but it is used descriptively throughout the Regulation. It refers to technical or factual checking operations, such as cryptographically checking a signature, confirming certificate status, or testing data integrity.
    - Legally, verification is instrumental. It is a means by which authentication and validation are carried out, but it has no independent legal effect. Verification produces technical results, not legal conclusions. Courts and relying parties do not ask whether something has merely been verified, but whether it has been authenticated or validated under the Regulation.
    - In doctrinal terms, verification is subordinate to both authentication and validation.
- Validation - a defined, legally normative assessment
    - Validation is also an expressly defined term (Article 3(40)). It is the process of verifying and confirming that data in electronic form are valid in accordance with this Regulation.
    - The decisive feature here is the reference to compliance with eIDAS itself. Validation incorporates authentication and verification steps but goes further. It assesses whether all legally relevant conditions such as certificate validity, Trust Service Provider status, and integrity requirements are met so that the data can benefit from the Regulation’s legal effects.
    - Validation is therefore law-facing and consequence-producing. It is the process that determines whether an electronic signature, seal, or related data should enjoy evidential presumptions or equivalence to handwritten signatures.
- Conclusion
    - Under eIDAS, the law carefully distinguishes between technical correctness, factual trust, and legal recognition. Verification addresses technical correctness, authentication establishes factual trust in identity or data, and validation translates those technical and factual elements into legal certainty by measuring them against the Regulation’s standards. This structured differentiation is essential to eIDAS’s role in harmonising electronic trust across the EU internal market.
    - Seen together, the concepts form a layered structure:
        - Verification - technical checks (no legal status on their own).
        - Authentication - confirmation of identity, origin, or integrity (fact-establishing process).
        - Validation - normative assessment against eIDAS requirements (legally decisive process).
    - Each layer builds on the previous one, but only validation directly triggers the legal effects harmonised by eIDAS.
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- **ETSI EN 319 102-1 and ETSI TS 119 102-2** - Procedures for signature validation and signature validation reports.
- **ETSI EN 319 132, 142, and 122** - Format-specific validation rules for XAdES, PAdES, and CAdES.
- **ETSI TS 119 441 & ETSI EN 319 401** - Policy and security requirements for qualified signature validation service providers.

---

# 🟨 Layer 3 — Technical Overview - How it Works

## 🔧 Example Architecture

### Process flow - verification, authentication, validation

```
Diagram - eIDAS conceptual process map (data in electronic form)

[V] VERIFICATION  = technical checking operations
[A] AUTHENTICATION = confirmation of identity or origin plus integrity (built using verification outputs)
[VAL] VALIDATION   = confirmation of validity under eIDAS rules (built using verification, authentication, and legal criteria)

```

Input - data in electronic form (for example, signed document, sealed data, timestamped data)

→ [V] verification of cryptographic correctness and integrity

→ [A] authentication of identity or origin and integrity

→ [VAL] validation against eIDAS legal requirements

Output - decision on whether the data benefit from eIDAS legal effects and presumptions

```
Under the hood, a validation service usually performs several chained operations. It collects the signed or sealed data, the associated certificates, revocation data, timestamps, and any additional signature validation data.
It then applies verification algorithms, checks policy rules and profiles, and finally evaluates whether the overall result satisfies the relevant eIDAS criteria for the claimed assurance level.
In practice, this logic may live in a dedicated validation service, in a Trust Service Provider platform, or inside a wallet or relying party application.
The crucial point is that the service can explain, with evidence, why a particular electronic act is treated as valid or not under eIDAS.
```

---

# 🔎 Continue Learning

---

- [Signature Validation Data](/glossary/terms/signature-validation-data/) - Explains the specific data elements required to validate signatures under eIDAS.
- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).