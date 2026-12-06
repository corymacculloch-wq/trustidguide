---
title: "Electronic Signature Creation Data (ESCD)"
description: "Electronic Signature Creation Data (ESCD) is, in the context of eIDAS 2.0, unique data—typically private data or a cryptographic key—used by the signatory to create an electronic signature."
section: "Glossary"
draft: true
---

# Electronic Signature Creation Data (ESCD)

Short Definition: Electronic Signature Creation Data (ESCD) is, in the context of eIDAS 2.0, unique data—typically private data or a cryptographic key—used by the signatory to create an electronic signature.
Audience Level: Intermediate → Expert
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Access Control, Cryptography, Foundational Concepts, Signature, Wallet, Wallet Security, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 19, 2025
Next Review: June 25, 2026
Slug: glossary-electronic-signature-creation-data

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) are the unique, secret data (typically a cryptographic private key or equivalent secret) that a signatory controls and uses to create an electronic signature.

From a trust perspective, ESCD are the **signing secret** at the heart of every electronic signature: how they are generated, stored, and protected determines whether a signature can be treated as basic, advanced, or qualified under eIDAS, and how strong the legal presumptions around that signature will be.

---

## 🔗 Closely Related Terms

- [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/) - ESCD are the **data** (for example, a private key), while a QESCD is the **certified device or managed environment** that generates, stores, and uses that data in a way that meets Annex II of eIDAS.
- [Electronic Signature](/glossary/terms/electronic-signature/) - The **resulting signature** created when ESCD are applied to data to be signed using a cryptographic algorithm.
- [Signature Validation Data](/glossary/terms/signature-validation-data/) - The **corresponding public data** (for example, a public key) used to verify a signature that was created with ESCD; the two are mathematically linked but serve opposite roles.
- [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/) - An electronic attestation that links signature validation data to a natural person and confirms at least that person’s name or pseudonym; it indirectly points to ESCD by binding the public key to an identity.
- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - A specific legal category of electronic signature that relies on ESCD being generated and used in a qualified device and under the signatory’s sole control.

### 🔍 Difference in One Sentence

Electronic Signature Creation Data are the **secret ingredient** used to create an electronic signature, while related concepts (such as signature validation data, certificates, and devices) either verify the signature, bind it to an identity, or provide the secure environment for using that data.

## ❌ Common Misunderstandings

### Misconception #1 - ESCD are the same as the electronic signature

**Misunderstanding:** ESCD are the same as the electronic signature.

**Reality:** ESCD are the **input secret data** used to create the signature; the **signature itself** is the cryptographic output applied to a document.

### Misconception #2 - ESCD always mean "private key" and nothing more

**Misunderstanding:** ESCD always mean "private key" and nothing more.

**Reality:** ESCD are defined at the **data level** in eIDAS; a private key is the most common technical realisation, but the legal concept focuses on **uniqueness, control, and use for signing**, not on a specific algorithm.

### Misconception #3 - Any copy of the ESCD is acceptable as long as it works

**Misunderstanding:** Any copy of the ESCD is acceptable as long as it works.

**Reality:** Legal requirements for advanced and qualified signatures emphasise that the signatory must have **sole control** over the ESCD; uncontrolled copies or shared secrets undermine this requirement.

### Misconception #4 - ESCD are only relevant for qualified signatures

**Misunderstanding:** ESCD are only relevant for qualified signatures.

**Reality:** ESCD are relevant **across all electronic signatures**, but the **assurance and protection level** of the data becomes critical when moving from basic to advanced and qualified signatures.

### Misconception #5 - Losing control over ESCD only creates a technical problem

**Misunderstanding:** Losing control over ESCD only creates a technical problem.

**Reality:** Compromise of ESCD has **direct legal consequences**, including disputes over who actually signed and whether presumptions of validity continue to apply.

## 🧩 Multiple Meanings

The term has **a legal meaning** and a narrower technical interpretation.

### 🏛 Legal Meaning

Under eIDAS, **electronic signature creation data** are unique data that are used by the signatory to create an electronic signature and that must remain under that signatory’s **sole control** for the stronger legal effects of advanced and qualified electronic signatures to apply.

### 🛠 Technical Meaning

From a technical perspective, ESCD are usually implemented as a **cryptographic private key or equivalent secret** generated and stored in a secure environment (for example, a smart card, secure element, or hardware security module) and invoked by signing software when the user approves a signing operation.

### 💬 Common or Industry Use

In industry practice, people commonly use “private key” as shorthand for ESCD, even though the legal concept also captures **control, generation, and protection requirements** that go beyond cryptography alone.

### 🧾 One Meaning or Several?

For this term, there is **one core legal concept** that is closely aligned with its technical implementation: both focus on unique, secret data controlled by the signatory and used to create an electronic signature, even though legal analysis adds requirements on governance and liability.

## 🧭 Multi-Level Abstraction

For this term, there is a useful distinction between **concept**, **implementation**, and **instance** levels.

### Concept-level meaning

At the concept level, ESCD represent the idea of **unique, secret signing power** that is bound to a particular natural person and used to express that person’s approval of electronic data.

### Implementation-level meaning

At the implementation level, ESCD are realised as specific **key material and control mechanisms** (for example, key generation functions, secure storage, and access controls) embedded in software, hardware tokens, smart cards, or cloud-based HSMs.

### Instance-level meaning

At the instance level, ESCD might be **one concrete private key** provisioned for a particular lawyer, judge, or notary, generated at a particular time, stored in a specific device or wallet, and invoked when that person signs a given document.

## 🧑‍💼 Role-Based Meaning

For this term, the same underlying data concept appears across legal, technical, and ecosystem descriptions, but the **responsibility for protecting ESCD** shifts between different actors.

### 🏛 Legal or regulatory role

Legally, ESCD sit at the intersection of the **signatory**, who must keep the data under sole control, and entities such as **Qualified Trust Service Providers (QTSPs)** operating [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/)s, which must implement and document controls that protect ESCD in line with eIDAS and related standards.

### 🛠 Technical or protocol role

Technically, ESCD are handled by the **signing component or endpoint** (for example, a wallet signing module, local token middleware, or remote signing service) that performs cryptographic operations on behalf of the signatory and ensures that the secret never leaves the secure boundary.

### 🌐 Ecosystem role

In the broader ecosystem, ESCD relate to the roles of **identity providers, wallet providers, and qualified trust service providers**, who design and operate systems so that end users can sign while maintaining legal control, and to **relying parties**, who must understand what level of assurance can be inferred from how ESCD are managed.

## 🎨 Analogy & Contrasts

Think of ESCD as the **unique ink and stamp pattern** that only one person can use to press a physical seal - the stamp device or desk drawer can be replaced, but the **pattern of the seal and the person allowed to use it** together express will and identity; by contrast, signature validation data are like the **public register** that lets others check that the seal impression really came from the authorised source.

---

# 🟦 Layer 1 - Meaning & Explanation

[Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) are the secret, unique data that a signatory uses to generate an electronic signature and that must remain under that person’s control for higher-assurance signatures under eIDAS.

In practice, this usually means a **cryptographic private key** or similar secret that is bound to an identified person and invoked when that person signs a document. The way that ESCD are generated, stored, and protected directly affects whether signatures built on top of them can be treated as advanced or qualified signatures, and therefore whether they benefit from legal presumptions under eIDAS.

## 🧠 Memory Hook

Remember ESCD as the **signing secret** - if someone else learns or controls that secret, they can sign as you.

## 💬 Super Simple Version

It is the **secret data you control and use to create an electronic signature**.

## ⭐ Why This Matters

- ESCD are the **foundation of trust** in electronic signatures - if the data are unique and well protected, signatures can support strong legal claims.
- How ESCD are handled determines whether a signature can qualify as **advanced or qualified** under eIDAS.
- Compromise or misuse of ESCD can lead to **identity theft, fraud, and disputes** about who actually signed a document.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Definition of electronic signature creation data**

[**Article 3(13)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of electronic signature creation data**

‘electronic signature creation data’ means unique data which is used by the signatory to create an electronic signature;

<aside>
💡

**Commentary**

- The role of ESCDs in [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/)
    
    The [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) is typically a cryptographically paired private key. For an electronic signature to meet the "Advanced" standard, the [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) is the critical link. [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) requires that:
    
    1. The signature is uniquely linked to the signatory.
    2. The signatory has **sole control** over the [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/).
    
    If the private key (the data) is compromised or shared, the "sole control" requirement is breached, and the legal presumption of the signature's integrity may collapse.
    
- The role of ESCDs in [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/)
    
    For a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/), the [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) must be generated and used within a **QESCD**, which provides certified protection against compromise, extraction, and misuse.
    
</aside>

## 📜 Other Laws

There is no single, uniform definition of ESCD outside eIDAS-equivalent regimes, but **national signature laws and sector-specific regulations** often incorporate the same idea - unique, secret signing data under the control of a person whose identity can be established. When analysing non-EU frameworks, it is useful to map local terminology (for example, "private signing key" or "authentication credential") back to the ESCD concept to understand comparability of assurance.

## 🌐 Technical Standards

ESCD appear across **public key infrastructure and signature-related standards** as the secret key material used for signing.

See [Reference Standards](/learn/reference-standards/) for a curated overview. Common patterns include:

- **ETSI EN 319 411-1 / 319 411-2 & CEN EN 419 221-5 / 419 241** - Specify requirements for certification authorities, qualified certificates, and Qualified Signature Creation Devices (QSCDs), including expectations about the generation and protection of signing keys that act as ESCD.
- **ETSI EN 319 401 and EN 319 411-1** - Define general policy and security requirements for trust service providers, including key management practices for signature creation data.
- **IETF RFCs for signature algorithms (for example, RFC 8017 for RSA, RFC 6979 for deterministic ECDSA)** - Define how private keys (ESCD in practice) are generated and used in cryptographic signing operations.

---

# 🟨 Layer 3 — Technical Overview - How it Works

## Key Pair Signature and Verification Lifecycle

### 1. Generation - the birth of uniqueness

The process begins with a key generation algorithm (such as RSA, ECDSA, or EdDSA). Two mathematically related but distinct keys are created.

- **The private key (technical instantiation of ESCD):** This is the electronic signature creation data. It is a large, random number generated within a secure environment (such as a HSM or secure enclave). Its uniqueness is guaranteed by the size of the key space - for example, for a 256-bit key, the number of possible combinations exceeds the number of atoms in the observable universe.
- **The public key:** This is derived from the private key using a one-way mathematical function. While mathematically linked, it is computationally infeasible to reconstruct the private key from the public key.

### 2. Usage - the signing handshake

When a signatory decides to sign a document (the "Data To Be Signed" or DTBS), the following technical steps occur:

- **Hashing:** The document is processed by a cryptographic hash function (for example, SHA-256). This produces an **original digest** - a unique string that represents the exact state of the document. Even changing a single comma in a long document will result in a completely different digest.
- **The signing act:** The signatory’s **private key (ESCD)** and the **original digest** are applied to a digital signature algorithm.
    - RSA - The digest is exponentiated with the private exponent modulo a large composite modulus.
    - ECDSA - A random nonce is combined with the private key and hash to produce a signature pair *(r, s)*.
- **Result:** The output is an [Electronic Signature](/glossary/terms/electronic-signature/) that is a unique string of bits that can only be generated by that specific private key acting upon that specific original digest. Technically, the signature is the cryptographic transformation of the digest, not the document itself.
- **Binding (packaging):** The signature is packaged with the document and typically includes the signer’s public key certificate.

### 3. Verification - the public audit

The [Relying Party](/glossary/terms/relying-party/) receives the document, the signature, and the signatory's public key and must perform an independent audit to move from "received data" to "legally binding trust".

- **Re-hashing - creating the expected digest:** The [Relying Party](/glossary/terms/relying-party/) takes the received document and runs it through the same hash algorithm. This produces the **expected digest**. It represents what the digest should be, and what the signature should contain, if there have been no alterations.
- **Decryption or validation - extracting the recovered digest:** The [Relying Party](/glossary/terms/relying-party/) uses the signer's public key to "unlock" the signature. The [Relying Party](/glossary/terms/relying-party/) does this by applying the signer's **public key** to the electronic signature. This mathematical operation reverses the signing act and "extracts" the value that was originally signed. This is the **recovered digest**. This is the mathematical "memory" of what the signer actually saw.
- **The comparison step:** The [Relying Party](/glossary/terms/relying-party/) compares the **expected digest** (from the document) against the **recovered digest**.
    - **If they match:** The signature is valid.
    - **If they differ:** The verification fails.
    - Why is the original digest not used in this step?
        
        The **original digest** is technically the "parent" of the recovered digest, but it exists only at the moment of creation. In a standard PKI workflow, the **original digest** stays with the signatory. It is a transient value.
        
        - **At creation:** The original digest is created and immediately transformed into the electronic signature.
        - **At verification:** The relying party has no way of knowing what the "original" was unless they extract it from the signature. Once they extract it, we call it the **recovered digest**.
    - Verification or validation?
        - If you are describing the **PKI technical workflow** (the digests), use **verification**. If you are describing the **relying party’s total obligation**, use **validation**.
        - **Verification** refers to the cryptographic "math test" we just analysed. It is the act of checking if the **expected digest** matches the **recovered digest**.
            - **Who does it:** Usually the software (the "verifier").
            - **What it proves:** It proves that the private key was used and that the bits of the document have not changed.
            - **The scope:** It is a "snapshot" in time. If the math works, the signature is *technically verified*.
        - **Validation** is a broader, more comprehensive process. In eIDAS (specifically Articles 32 and 33), validation includes verification but goes much further. It is the process of confirming that the signature was **legally valid** at the moment it was created. When you validate a signature, you are asking:
            - **Was the math correct?** (verification).
            - **Was the certificate active?** (check the revocation list or OCSP to ensure the signer had not reported their key as stolen).
            - **Was it a qualified certificate?** (check the trusted list to see if the issuer is a regulated entity).
            - **Is the timestamp valid?** (ensure the signature was made while the certificate was still within its expiration date).

**The audit proves two fundamental truths:**

1. **Authenticity (non-repudiation):** Because the math only "unlocks" with the correct public key, it proves that the unique **private key (ESCD)** under the signatory's sole control was used. No other key could have produced that specific mathematical result.
2. **Integrity (tamper-evidence):** Because the digests match, it proves the document is bit-for-bit identical to what the signer saw. If a single bit had been altered in transit, the relying party's expected digest would not match the digest recovered from the signature.

## 🔧 Example architecture

```
================================================================================
 PHASE 1 - USAGE (THE SIGNER'S SIDE)
================================================================================

   [ DOCUMENT ] (Data To Be Signed / DTBS)
        |
        v
   +---------------+
   | HASH FUNCTION | (for example, SHA-256)
   +-------+-------+
           |
           v
   [ 1. ORIGINAL DIGEST ]  ---+ 
   (Digital fingerprint)      |
                              | [SIGNING PROCESS]
                              | Signer applies private key (ESCD)
                              v
                   +----------------------+
                   | ELECTRONIC SIGNATURE | (the transformed digest)
                   +----------+-----------+
                              |
                              v
                   [ SIGNED BUNDLE ]
                   (doc + sig + public key cert)

================================================================================
 PHASE 2 - TRANSMISSION (THE NETWORK)
================================================================================
          
          [ SIGNED BUNDLE ]  ---(network)--->  [ RECEIVED BUNDLE ]

================================================================================
 PHASE 3 - VERIFICATION (TECHNICAL CRYPTO CHECK)
================================================================================

      [ RECEIVED DOCUMENT ]            [ RECEIVED SIGNATURE ]
               |                                |
       (A) RE-HASH PROCESS              (B) EXTRACTION PROCESS
               |                                |
       +-------v-------+                +-------v-------+
       | HASH FUNCTION |                | SIGNER PUBLIC |
       +-------+-------+                |      KEY      |
               |                        +-------+-------+
               v                                v
      [ 2. EXPECTED DIGEST ] <====MATCH?====> [ 3. RECOVERED DIGEST ]
      (Current state)                         (Historical intent)

          |                                         |
          +--------------------VERDICT--------------+
                               |
                  IF MATCH -  [ OK ] AUTHENTICITY & INTEGRITY

================================================================================
 PHASE 4 - VALIDATION (THE LEGAL CHECK)
================================================================================

   [ TECH VERIFIED ]  +  [ CERTIFICATE STATUS ]  +  [ TRUST LIST ]
            |                    |                    |
            +--------------------+--------------------+
                                 |
                                 v
                    [ FINAL LEGAL VALIDATION ]
================================================================================
```

## 📖 Example or story

- **Simple example:** When you approve a payment in a banking app using your phone’s secure element, the app calls on **hidden signing data** to authorise the transaction. That hidden data is playing the role of ESCD, even though you only see a "Confirm" button.
- **Advanced real-world example:** In a **remote qualified signing service**, a qualified trust service provider generates a unique private key for each customer inside a certified HSM cluster. The customer authenticates strongly (for example, multi-factor plus possession of a wallet or device), and the service uses that specific private key as ESCD to sign court filings or contracts. Audit logs and technical controls around that HSM are then used to demonstrate that the ESCD stayed under the customer’s sole control in line with Annex II.

---

# 🔎 Continue Learning

---

- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - Shows how ESCD must be managed within a qualified device and trust service.
- [Signature Validation Data](/glossary/terms/signature-validation-data/) - Explains the public counterpart to ESCD and how signatures are verified.
- [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/) - Describes the devices and managed services that securely generate and protect ESCD.
- [Electronic Signature](/glossary/terms/electronic-signature/) - Provides the broader legal and technical context in which ESCD are used.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).