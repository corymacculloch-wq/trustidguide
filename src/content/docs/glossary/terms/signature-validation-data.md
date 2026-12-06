---
title: "Signature Validation Data"
description: "Signature Validation Data is, in the context of eIDAS 2.0, the unique set of electronic information—typically a public key and related parameters—that a recipient uses, often via an electronic signature certificate, to verify that an electronic signature is authentic and has not been altered since it was created."
section: "Glossary"
draft: true
---

# Signature Validation Data

Short Definition: Signature Validation Data is, in the context of eIDAS 2.0, the unique set of electronic information—typically a public key and related parameters—that a recipient uses, often via an electronic signature certificate, to verify that an electronic signature is authentic and has not been altered since it was created.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Authentication, Cryptography, Signature, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 21, 2025
Next Review: June 19, 2026
Slug: glossary-signature-validation-data

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Signature Validation Data](/glossary/terms/signature-validation-data/) is the unique set of electronic information - typically a public key and related parameters - that a recipient uses, often via an [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/), to verify that an electronic signature is authentic and has not been altered since it was created.

---

## 🔗 Closely Related Terms

- [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) - The private data used to create a signature - the counterpart to [Signature Validation Data](/glossary/terms/signature-validation-data/).
- [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/) - Binds [Signature Validation Data](/glossary/terms/signature-validation-data/) to a specific natural person.
- [**Qualified Certificate for Electronic Signature (QCES)**](/glossary/terms/qualified-certificate-for-electronic-signature-qc/) - Binds [Signature Validation Data](/glossary/terms/signature-validation-data/) to a natural person whose identity has been verified under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- **Public Key** - The core cryptographic element of [Signature Validation Data](/glossary/terms/signature-validation-data/) used to verify signatures.

### 🔍 Difference in one sentence

[Signature Validation Data](/glossary/terms/signature-validation-data/) are used to verify a signature after it is created, while [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) are used to generate the signature in the first place.

## ❌ Common Misunderstandings

### Misconception #1 - Signature Validation Data are secret

**Misunderstanding:** Signature Validation Data must be kept confidential like a password or private key.

**Reality:** Signature Validation Data are not secret - they are meant to be shared publicly so anyone can verify the signature.

### Misconception #2 - Validation Data prove intent or consent

**Misunderstanding:** If Signature Validation Data confirm a signature is valid, this proves the signer intended or consented to the content.

**Reality:** Signature Validation Data only show authenticity and integrity - they do not prove intent or consent, which must be established through other legal or contextual means.

### Misconception #3 - Validation Data alone establish legal identity

**Misunderstanding:** Signature Validation Data by themselves establish the legal identity of the signer.

**Reality:** Signature Validation Data alone do not establish legal identity - that requires a certificate or other binding mechanism issued by a trusted authority.

## 🧩 Multiple Meanings

### 🏛 Legal meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Signature Validation Data](/glossary/terms/signature-validation-data/) are the data used to validate an electronic signature and are typically referenced in the legal definitions of certificates and of signature validity. They are treated as the legal counterpart to Signature Creation Data and enable ex post verification by courts, authorities, and relying parties.

### 🛠 Technical meaning

Technically, [Signature Validation Data](/glossary/terms/signature-validation-data/) consist primarily of a **public key**, together with algorithm identifiers, parameters, and certificate metadata, used in cryptographic verification of a digital signature.

### 💬 Common or industry use

In practice, people often use the term to refer informally to "the public key", "the verification key", or "the key in the certificate" used to check signatures.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

A trust mechanism that allows third parties to independently verify the authenticity and integrity of an electronic signature or seal.

### Implementation-level meaning

In standards such as **ETSI TS 119 102-1**, [Signature Validation Data](/glossary/terms/signature-validation-data/) are typically realised as the **public key** and its associated metadata contained in an **X.509 digital certificate**, which verification software uses during signature checks.

### Instance-level meaning

The specific public key and certificate instance associated with a person’s signing key that validation software uses when checking a concrete signed document.

## 🧑‍💼 Role-Based Meaning

### Legal or regulatory roles

- **Signer** - The natural person to whom the [Signature Validation Data](/glossary/terms/signature-validation-data/) relate.
- **Relying party** - Uses the [Signature Validation Data](/glossary/terms/signature-validation-data/) to verify the authenticity and integrity of the signature.

### Technical or protocol roles

- **Verifier** - The software or service that performs the cryptographic validation using the validation data.
- **Issuer (CA or Trust Service Provider)** - Binds the validation data to an identity through a certificate.

### Ecosystem roles

- Courts and dispute resolvers relying on validated signatures.
- Public authorities and service portals accepting signed submissions.
- Businesses relying on electronically signed contracts and records.
- Wallets and validation services that fetch and process [Signature Validation Data](/glossary/terms/signature-validation-data/) during verification.

## 🎨 Analogy & Contrasts

[Signature Validation Data](/glossary/terms/signature-validation-data/) are like a **public autograph reference** - anyone can compare a signature against it, but only the signer, who holds the private creation data, can produce a matching original.

Another way to see it - Signature Creation Data are like the **pen and unique handwriting style** used to sign, while [Signature Validation Data](/glossary/terms/signature-validation-data/) are like the **reference card** that lets anyone tell whether a given signature matches that handwriting.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Signature Validation Data](/glossary/terms/signature-validation-data/) is the unique set of electronic information - typically a public key and related parameters - that a recipient uses, often via an [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/), to verify that an electronic signature is authentic and has not been altered since it was created. In practice, this information is usually contained in an X.509 digital certificate and is processed automatically by signature validation software.

## 🧠 Memory hook

**Validate = verify after the fact.**

## 💬 Super simple version

It is the data used to check if a digital signature is real.

## ⭐ Why this matters

- Enables independent verification of signatures.
- Prevents undetected tampering.
- Supports legal reliance on electronic signatures.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS or eIDAS 2.0

### Definition of validation data

**Article 3(40)**

**Definition of validation data**

‘validation data’ means data that is used to validate an electronic signature or an electronic seal;

<aside>
💡

**Commentary**

- Definition and significance
    - At its simplest, validation data refers to **the data used to verify that an electronic signature or electronic seal is valid**. In practical terms, this typically includes cryptographic elements such as a **public key**, together with associated parameters and certificates, which allow a relying party to check whether a signature or seal was created using the corresponding creation data and whether it has remained unaltered.
    - Legally, the importance of validation data lies in its **ex post verification function**. While signature or seal creation data is used at the moment of signing or sealing, validation data is used afterwards - by courts, authorities, or contractual counterparties - to assess authenticity, integrity, and attribution. Validation data therefore enables the law to treat an electronic act as provable and reviewable, rather than ephemeral.
- Linking role
    - Within [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), validation data also plays a crucial **linking role**. Certificates for electronic signatures and seals expressly connect validation data to a natural or legal person (see definition of [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/)).
    - This means that successful validation does not merely show that a technical operation occurred, but that it can be attributed to an identified and accountable subject. In this way, validation data transforms cryptographic verification into legally meaningful authentication.
- Technologically neutral
    - Finally, the definition is deliberately broad. eIDAS does not prescribe a single technical implementation, allowing validation data to evolve with technology while preserving its legal function. Doctrinally, validation data represents the bridge between **technical proof and legal trust** - it is the mechanism through which electronic signatures and seals become verifiable, contestable, and legally effective acts within the EU legal order.
    
</aside>

## 🌐 Technical standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- **ETSI EN 319 132 or 142 or 122 (XAdES, PAdES, CAdES)** - Use validation data during signature verification.
- **ETSI EN 319 411** - Governs how validation data are certified.
- **Public-key cryptography (RSA, ECDSA, EdDSA)** - Mathematical basis for validation.

---

# 🟨 Layer 3 — Technical Overview - How it Works

The operation of [Signature Validation Data](/glossary/terms/signature-validation-data/) relies on **asymmetric cryptography and public key infrastructure**. While the signer keeps their creation data (private key) secret, the validation data (public key) is shared openly so that anyone can verify the signature.

See [**Electronic Signature Certificate - Lifecycle Explanation**](/learn/additional-content/electronic-signature-certificate-lifecycle-expla/).

## 📖 Example or story

### Simple example

When you receive a PDF that has been digitally signed, your PDF reader automatically looks for the public key embedded in the document's certificate. This key is the Signature Validation Data. The software uses it to run a mathematical check - if the document was changed by even one character after signing, the Signature Validation Data will fail to produce a match and the software will warn you.

### Advanced real-world example - eIDAS cross-border

In a cross-border procurement scenario, a company in Estonia signs a contract with a qualified electronic signature. A government agency in France receives this. To trust it, the French agency’s system retrieves the Signature Validation Data (the public key inside the Estonian qualified certificate), verifies the certificate against the EU Trusted List, and then uses that key to validate the signature on the document. This ensures the Signature Validation Data was issued by a recognised Estonian [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/), confirming the signature is legally equivalent to a handwritten one across the EU.

---

# 🔎 Continue Learning

- [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/)
- [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/)
- [**Qualified Certificate for Electronic Signature (QCES)**](/glossary/terms/qualified-certificate-for-electronic-signature-qc/)
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/)

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).