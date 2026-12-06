---
title: "Qualified Electronic Signature (QES)"
description: "Qualified Electronic Signature (QES) is a legally defined electronic signature under eIDAS 2.0 that meets the highest assurance requirements and is legally equivalent to a handwritten signature across the EU."
section: "Glossary"
draft: true
---

# Qualified Electronic Signature (QES)

Short Definition: Qualified Electronic Signature (QES) is a legally defined electronic signature under eIDAS 2.0 that meets the highest assurance requirements and is legally equivalent to a handwritten signature across the EU.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Signature, Trust Services, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 7, 2025
Slug: glossary-qualified-electronic-signature-qes

# 📘 Quick Overview

A [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is the highest-assurance [Electronic Signature](/glossary/terms/electronic-signature/) defined in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and is legally equivalent to a handwritten signature across the EU when created using a qualified certificate and a qualified electronic signature creation device.

---

## 🔗 Closely Related Terms

- [Electronic Signature](/glossary/terms/electronic-signature/) - The broad category of all electronic signing methods - a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is a specific subset with the highest level of legal assurance.
- [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) - Every [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is an AdES, but strengthened by a qualified certificate and a qualified electronic signature creation device.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Only a QTSP may issue the qualified certificate required for a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/).
- **Qualified Certificate for Electronic Signature** - The certificate that binds the signature verification data to the signatory under eIDAS.
- **Qualified Electronic Seal** - A similar qualified concept for legal persons - a QES is strictly for natural persons.
- **Qualified Electronic Signature Creation Device (QSCD)** - A certified device or managed service that ensures the signer's private key remains under sole control.

### 🔍 Difference in One Sentence

A [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is an advanced electronic signature that adds a qualified certificate, a qualified electronic signature creation device, and regulatory supervision so that the signature must be treated as the legal equivalent of a handwritten signature across the EU.

## ❌ Common Misunderstandings

### Misconception 1 - Just a stronger electronic signature

**Misunderstanding:** A [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is just a more secure or modern [Electronic Signature](/glossary/terms/electronic-signature/).

**Reality:** A QES is a legally defined category that transforms an electronic signature into the legal equivalent of a handwritten signature across all EU Member States when requirements are met.

### Misconception 2 - Any provider can issue QES

**Misunderstanding:** Any reputable cloud signature provider can issue [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/).

**Reality:** Only a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) listed on the EU Trusted List can issue the qualified certificates needed for QES.

### Misconception 3 - No special device is needed

**Misunderstanding:** If a signature uses strong cryptography, it automatically counts as a QES.

**Reality:** A QES requires that signature creation data is managed by a certified qualified electronic signature creation device - without this specific device assurance, the signature cannot qualify.

### Misconception 4 - QES always satisfies every legal form requirement

**Misunderstanding:** Because QES is equivalent to a handwritten signature, it can always replace any formal signing requirement.

**Reality:** Some EU or national laws may still require a particular formality or [Attestation](/glossary/terms/attestation/) that goes beyond a handwritten or qualified electronic signature (for example, certain land registry entries or court filings).

## 🧩 Multiple Meanings

The term has **legal and technical meanings**, with the legal meaning being determinative.

### 🏛 Legal Meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is an electronic signature that satisfies all requirements for an advanced electronic signature and is additionally created by a qualified electronic signature creation device and based on a qualified certificate for electronic signatures, resulting in automatic legal equivalence to a handwritten signature across the EU.

### 🛠 Technical Meaning

From a technical perspective, a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is a cryptographic digital signature where the private key is generated and protected in a qualified electronic signature creation device and the corresponding certificate is a qualified certificate for electronic signatures issued by a QTSP, such that validation services can verify compliance with eIDAS requirements.

### 💬 Common - Industry Use

In everyday usage, practitioners often use "QES" to mean "the most legally reliable e-signature" and sometimes apply the label to implementations that aim for qualification even if all formal certification steps are not yet completed.

### 🧾 One Meaning or Several?

For this term there is one core legal concept of a qualified electronic signature under eIDAS 2.0, and technical and industry usage mainly reflect how that legal definition is implemented and offered in practice.

## 🧭 Multi-Level Abstraction

For this term, there are useful distinctions between concept, implementation, and individual instance based on how a QES is defined, built, and used.

## **Concept-level meaning**

At the concept level, a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is a statutory mechanism that elevates an [Electronic Signature](/glossary/terms/electronic-signature/) to the legal status of a handwritten signature by adding regulated safeguards around identity proofing, device assurance, and certification.

## **Implementation-level meaning**

At the implementation level, a QES is a signing system that combines a qualified certificate, a qualified electronic signature creation device (local or remote), and validation services that implement the legal checklist in eIDAS, often using ETSI standards for formats and profiles.

## **Instance-level meaning**

At the instance level, a QES is a specific electronic signature applied by a specific natural person to a specific document using qualified means at a specific time, and later validated by relying parties or validation services against eIDAS criteria.

## 🧑‍💼 Role-Based Meaning

The same term involves different roles depending on whether we look at the legal framework, technical protocols, or the broader ecosystem.

## **Legal actor - regulatory role**

- **Signatory** - The natural person whose identity has been verified and who is legally responsible for the signature.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Issues the qualified certificates and operates the qualified electronic signature creation environment under supervision.
- **Supervisory Authority** - National authority that audits QTSPs, maintains trusted lists, and enforces compliance with [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

## **Technical actor - protocol role**

- **Qualified Electronic Signature Creation Device (QSCD)** - Certified hardware or remote environment that generates and protects the private key and performs signature operations.
- **Signature creation application** - Client or service that orchestrates user interaction, document hashing, and calls to the QSCD.
- **Validation service** - Service that checks certificate status, trust anchors, timestamps, and profile compliance to confirm that a signature qualifies as QES.

## **Ecosystem actor**

- **Banks, courts, land registries, public administrations, and regulated industries** that rely on QES for high-stakes, cross-border, or formal legal acts.
- **Online service providers** that adopt QES to reduce legal risk in high-value or high-liability transactions.

## 🎨 Analogy & Contrasts

An [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) is like signing a contract with a personalized secure stamp that only you can use and that shows tampering if someone alters the document. A [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is like using that same secure stamp in front of a government-approved notary who verifies your identity, records the event in an official register, and guarantees to others that the stamp and record meet strict legal standards.

---

# 🟦 Layer 1 - Meaning & Explanation

A [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is a legally recognized electronic signature that meets the strictest requirements of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), combining cryptographic controls, certified devices, and supervised providers so that it must be treated as equivalent to a handwritten signature across the EU. It is built on top of an [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) and adds specific legal safeguards such as a qualified certificate and a qualified electronic signature creation device.

## 🧠 Memory Hook

**A QES is the legal twin of a handwritten signature under eIDAS.**

## 💬 Super Simple Version

The strongest form of electronic signature in the EU that law treats exactly like a handwritten signature.

## ⭐ Why This Matters

- Provides maximum legal certainty and evidential weight for high-value or regulated transactions.
- Required or preferred for many public sector procedures and formal acts across Member States.
- Forces strong identity proofing, secure key management, and standardized validation, reducing disputes about who signed and whether the document was altered.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS - eIDAS 2.0

### **Definition of qualified electronic signature**

**Article 3 - Definitions**

**Verbatim definition**

"qualified electronic signature" means an advanced electronic signature that is created by a qualified electronic signature creation device, and which is based on a qualified certificate for electronic signatures-

**Commentary**

The definition of a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) identifies the highest legally assured form of electronic signature in EU law by layering regulated safeguards on top of the four baseline requirements for an advanced electronic signature. The QES must first satisfy the technical and legal criteria of an advanced signature, then add two further elements: use of a qualified electronic signature creation device and reliance on a qualified certificate for electronic signatures issued by a QTSP. Together these components justify special legal effects, including equivalence to a handwritten signature and automatic cross-border recognition.

**Related definitions**

**Definition of certificate for electronic signatures**

"certificate for electronic signature" means an electronic attestation which links electronic signature validation data to a natural person and confirms at least the name or the pseudonym of that person-

**Definition of qualified certificate for electronic signatures**

"qualified certificate for electronic signature" means a certificate for electronic signatures that is issued by a qualified trust service provider and meets the requirements laid down in Annex I-

### Validation of qualified electronic signatures

**Article 32 - Validation of qualified electronic signatures**

**Commentary**

Article 32 of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) sets out the legal checklist for validation of a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/). Instead of prescribing a particular technology, it specifies what a validation process must confirm, including that the supporting certificate was qualified and Annex I-compliant at the time of signing, that it was issued by a QTSP, that the signature validation data corresponds to the signatory and the presented data, that any pseudonym is clearly indicated, that a qualified electronic signature creation device was used, that the signed data has not been altered, and that all advanced electronic signature requirements were satisfied when the signature was created. Each of these conditions is a legal predicate: failure of any element prevents a signature from being treated as a valid QES under eIDAS.

### Legal effect - validity in proceedings

**Article 25 - Legal effects of electronic signatures**

**Legal effect of electronic signatures in general**

**Legal effect of qualified electronic signatures**

**Commentary**

Article 25 confirms that electronic signatures cannot be denied legal effect or admissibility solely because they are in electronic form or because they are not qualified, but grants [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) a special status: a QES must be given the same legal effect as a handwritten signature. This creates a strong presumption in litigation and administrative practice and greatly simplifies cross-border acceptance, since a court or authority does not need to re-evaluate the technical implementation if qualification is established.

## 📜 Other Laws

For many use cases, sectoral or national laws specify when a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is required or preferred - for example in land registries, corporate filings, or certain consumer contracts. These frameworks typically rely on the eIDAS definition but may add context specific formalities.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of standards related to electronic signatures and trust services. Key standards relevant to QES include-

- **ETSI EN 319 401** - General Policy Requirements for Trust Service Providers supporting Electronic Signatures.
- **ETSI EN 319 411-1 and 319 411-2** - Requirements for trust service providers issuing certificates, including qualified certificates for electronic signatures.
- **CEN EN 419 221-5 / CEN EN 419 241 & ETSI TS 119 431** - Security and sole-control requirements for local and remote Qualified Signature Creation Devices (QSCDs).
- **ETSI EN 319 102-1 and ETSI TS 119 102-2** - Procedures for creation, validation, and validation reports of AdES and QES in formats such as CAdES, XAdES, and PAdES.

---

# 🟨 Layer 3 — Technical Overview - How it Works

Under the hood, a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) follows the same broad cryptographic pattern as other public key signatures but wraps that pattern in a certified device, a qualified certificate, and a standardized validation process.

1. **Identity proofing by QTSP** - The prospective signatory undergoes strong identity verification so that the QTSP can issue a qualified certificate linking signature validation data to that person.
2. **Key generation in QSCD** - A qualified electronic signature creation device generates and protects the private key, enforcing strong access controls and preventing key export.
3. **Document hashing** - When the user signs, the signature application computes a cryptographic hash of the document or data to be signed.
4. **Signature creation in the QSCD** - The QSCD signs the hash with the private key under the control of the signatory.
5. **Packaging with certificate and metadata** - The resulting signature object is bundled with the qualified certificate, certificate chain, revocation information, and timestamps in a standard signature format.
6. **Validation by the relying party or service** - A validation service or application checks the certificate status, QTSP listing, trust anchors, integrity of the signed data, compliance with AdES and QES profiles, and the conditions in Article 32 of eIDAS.

## 🔧 Example Architecture

### Diagram - Process flow

```
Diagram - Process flow

Signatory
   - strong identity proofing
   ▼
QTSP issues qualified certificate
   ▼
Qualified Electronic Signature Creation Device (local or remote)
   - generates and protects key
   - signs document hash
   ▼
Signed document with QES package
   ▼
Verifier - validation service checks certificate, QTSP status, integrity, and QES profile

```

### Diagram - Issuer-Holder-Verifier

```
Diagram - Issuer-Holder-Verifier

QTSP (Issuer) ──issues──► Qualified Certificate ──used by──► Signatory (Holder) ──presents signed document──► Verifier - relying party or validation service

```

## 📖 Example - Story

- **Simple example for a non-expert** - A person signs an online mortgage contract using a government-recognized signing app. The app uses a certified secure module to protect the signing key, and the certificate showing the person's identity comes from a QTSP on the EU Trusted List. When the bank checks the signature, its system confirms that the certificate was qualified and valid at signing time and that a QSCD was used, so the bank can treat the signature exactly like an in-person handwritten signature.
- **Advanced real-world scenario** - A cross-border procurement platform requires that all bids be signed with a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/). Bidders use remote QES services where their keys are held in certified hardware security modules operated by a QTSP. The platform integrates a validation service that automatically checks each bid signature against EU Trusted Lists, confirms QES status under ETSI profiles, and logs validation results for later audits, giving procurement authorities high confidence in the authenticity and integrity of bids.

---

# 🔎 Continue Learning

---

- [Electronic Signature](/glossary/terms/electronic-signature/) - Baseline category of electronic signatures that QES builds on.
- [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) - Intermediate assurance level and legal foundation for QES.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Regulated provider that issues qualified certificates and operates QES services.
- [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/) - Devices and services that create QES in a certified way.
- [Reference Standards](/learn/reference-standards/) - Further reading on ETSI standards and profiles that underpin QES formats and validation.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).