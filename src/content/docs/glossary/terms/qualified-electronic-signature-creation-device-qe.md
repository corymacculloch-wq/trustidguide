---
title: "Qualified Electronic Signature Creation Device (QESCD)"
description: "Qualified Electronic Signature Creation Device (QESCD) is, in the context of eIDAS 2.0, an electronic signature creation device that meets the security and control requirements laid down in Annex II of eIDAS, ensuring that signature creation data remain under the sole control of the signatory."
section: "Glossary"
draft: true
---

# Qualified Electronic Signature Creation Device (QESCD)

Short Definition: Qualified Electronic Signature Creation Device (QESCD) is, in the context of eIDAS 2.0, an electronic signature creation device that meets the security and control requirements laid down in Annex II of eIDAS, ensuring that signature creation data remain under the sole control of the signatory.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Wallet Security, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 26, 2025
Next Review: April 24, 2026
Slug: glossary-qualified-electronic-signature-creation-device
Acronym: QESCD

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/) is an electronic signature creation device that meets the security and control requirements laid down in [Annex II](/learn/legal-sources/primary-sources/eidas-2-0/) of eIDAS, ensuring that signature creation data remain under the sole control of the signatory.

---

## 🔗 Closely Related Terms

- **Electronic Signature Creation Device (ESCD)** — The general category of devices used to create electronic signatures.
- [Electronic Signature Creation Data (ESCD)](/glossary/terms/electronic-signature-creation-data-escd/) - The private cryptographic data used within a QESCD.
- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - The signature type that legally requires use of a QESCD.
- [**Qualified Certificate for Electronic Signature (QCES)**](/glossary/terms/qualified-certificate-for-electronic-signature-qc/) - The certificate used together with a QESCD to create a QES.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - May manage or operate QESCDs, including remote QESCDs.

## ❌ Common Misunderstandings

### Misconception #1 - QESCD is the signature itself

**Misunderstanding:** A QESCD is the qualified electronic signature.

**Reality:** A QESCD is the secure environment used to create the signature, not the signature itself.

### Misconception #2 - QESCD must be physical hardware

**Misunderstanding:** A QESCD must be a physical device like a smart card or USB token.

**Reality:** Remote and cloud-based QESCDs are permitted under eIDAS, provided they meet Annex II requirements.

### Misconception #3 - Strong authentication makes a device a QESCD

**Misunderstanding:** Using strong authentication alone qualifies a device as a QESCD.

**Reality:** A device is only a QESCD if it complies with all requirements in Annex II - strong authentication is necessary but not sufficient.

## 🧩 Multiple Meanings

For this term, there is one primary legal meaning, but multiple technical implementations.

### 🏛 Legal Meaning

Under eIDAS, a QESCD is an electronic signature creation device that satisfies the mandatory requirements of **Annex II**, particularly regarding sole control, confidentiality and protection of signature creation data.

### 🛠 Technical Meaning

Technically, a QESCD is a **certified secure environment** - hardware, software or remote system - designed to generate electronic signatures without exposing private keys.

### 💬 Common / Industry Use

Often referred to as a **qualified signing device**, **secure signing device** or **remote QESCD**.

### 🔍 Difference in One Sentence

Legally, QESCD status depends entirely on Annex II compliance, while technically it can be implemented using different secure hardware or remote architectures as long as those legal requirements are met.

## 🧭 Multi-Level Abstraction

### **Concept-level meaning**

A legal and technical safeguard ensuring that high-value electronic signatures cannot be forged or misused because the signing keys are created and used in a protected environment under the signatory's sole control.

### **Implementation-level meaning**

A certified signing environment that enforces key protection, access control and integrity guarantees, such as smart cards, secure elements, hardware security modules or remote signing services that pass conformity assessment.

### **Instance-level meaning**

A specific device or service - such as a smart card, USB token, secure element in a device, or remote signing service operated by a QTSP - used by an individual to generate a qualified electronic signature.

## 🧑‍💼 Role-Based Meaning

### **Legal actor / regulatory role**

- **Signatory** - must retain sole control over signature creation data.
- **QTSP** - may provide and manage QESCDs as a qualified trust service and is subject to supervision and liability if Annex II is not met.

### **Technical actor / protocol role**

- **Signing device or environment** - executes cryptographic signing operations without exposing the private key.
- **Authentication system** - ensures that only the signatory can trigger the signing operation (for example strong multi-factor authentication).

### **Ecosystem actor**

- Wallet providers that integrate or rely on QESCD capabilities.
- Trust service platforms that operate remote QESCDs.
- Public authorities, banks and courts that rely on outputs of QES created by QESCDs.

## 🎨 Analogy & Contrasts

A QESCD is like a **tamper-proof signing room** - only you can enter, only you can sign and no one can copy your signing tool. In contrast, an ordinary electronic signature tool is more like signing in a shared office - others might see, copy or misuse your signing instrument.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Qualified Electronic Signature Creation Device (QESCD)](/glossary/terms/qualified-electronic-signature-creation-device-qe/) is an electronic signature creation device that meets the security and control requirements laid down in [Annex II](/learn/legal-sources/primary-sources/eidas-2-0/) of eIDAS, ensuring that signature creation data remain under the sole control of the signatory.

## 🧠 Memory Hook

**QESCD = qualified device for signatures + sole control of keys.**

## 💬 Super Simple Version

It is a secure device or service that keeps your signing keys safe and lets you create the strongest legally recognised digital signatures.

## ⭐ Why This Matters

- Required to create qualified electronic signatures with the highest legal effect under eIDAS.
- Prevents key theft and impersonation by protecting signature creation data.
- Enables courts and relying parties to presume that the signature was created under the signatory's sole control.

---

# 🟥 Layer 2 — Legal & Standards References

This layer explains the legal meaning, regulatory context and standards definitions - not technical workings.

## 📜 eIDAS / eIDAS 2.0

Article 3 provides the core definition. [Annex II](/learn/legal-sources/primary-sources/eidas-2-0/) sets the detailed requirements that determine whether a device is "qualified".

### **Definition of qualified electronic signature creation device**

<aside>
📌

- **Notes**
    
    The EU Commission is required to establish, publish and maintain a list of certified qualified electronic signature creation devices.
    
    See [Current QESCDs](/learn/additional-content/current-qescds/).
    
</aside>

[**Article 3 (23)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of qualified electronic signature creation device**

‘qualified electronic signature creation device’ means an electronic signature creation device that meets the requirements laid down in Annex II;

**Definition of electronic signature creation device**

‘electronic signature creation device’ means configured software or hardware used to create an electronic signature;

<aside>
💡

**Commentary**

- Analysis
    
    The definition of a **qualified electronic signature creation device (QESCD)** establishes the **technical and legal cornerstone** of qualified electronic signatures. Although brief, the definition performs a **normative gatekeeping function** - it determines which devices are legally capable of producing signatures with the strongest legal effects in EU law.
    
    - Function of the definition - qualification by [Annex II](/learn/legal-sources/primary-sources/eidas-2-0/) compliance
        
        The definition makes qualification **entirely conditional** on compliance with **Annex II**. A device is not qualified because of branding, market reputation or contractual assurances. It is qualified **only if it meets every requirement laid down in Annex II**.
        
        Doctrinally, this means:
        
        - Annex II is **constitutive**, not illustrative.
        - Qualification is **binary** (either Annex II is met or it is not).
        - Courts, supervisors and conformity assessment bodies must assess QESCD status **by reference to Annex II alone**.
    - What a QESCD is legally meant to guarantee
        
        Annex II requirements are designed to ensure that the device enforces, **by technical means**, the core elements of a qualified electronic signature, especially:
        
        - **Sole control** - the electronic signature creation data (typically the private key) must be used only by the signatory.
        - **Confidentiality** - the signature creation data must not be disclosed, extracted or derived.
        - **Integrity of signing** - the device must reliably bind the signature to the signed data.
        - **Resistance to compromise** - the device must prevent forgery and misuse even under advanced attack scenarios.
        
        The law delegates enforcement of trust to the device itself. Rather than asking a court to reconstruct whether control existed, eIDAS allows the law to presume control because the device has been certified to enforce it.
        
    - Relationship to qualified electronic signatures
        
        This definition must be read together with the definition of a **qualified electronic signature**. A signature is qualified only if:
        
        1. It is an advanced electronic signature.
        2. It is **created by a QESCD**.
        3. It is **based on a qualified certificate**.
        
        The QESCD therefore performs a **non-substitutable role**. Even perfect identity verification and certificates cannot produce a qualified electronic signature unless the signing device itself meets Annex II.
        
    - Technology neutrality, with legal certainty
        
        The definition is **technology-neutral**. It does not specify:
        
        - Hardware vs software.
        - Local vs remote devices.
        - Specific cryptographic algorithms.
        
        Instead, it specifies **outcomes and guarantees**, leaving room for innovation while anchoring qualification in **certifiable compliance**.
        
        This allows:
        
        - Smart cards.
        - Secure elements.
        - Hardware security modules.
        - Remote QESCD architectures.
        
        provided they are certified as meeting Annex II.
        
    - Systemic and liability implications
        
        Because QESCDs underpin signatures that are **legally equivalent to handwritten signatures**, their definition has systemic consequences:
        
        - Certification of QESCDs is subject to **conformity assessment**.
        - QTSPs operating QESCDs are subject to **heightened supervision and presumed-fault liability**.
        - Failure of a QESCD to meet Annex II requirements may invalidate qualified status and trigger liability.
        
        Thus, the definition is not merely descriptive - it **allocates legal risk**.
        
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. Key references include:

- **ETSI EN 419 241-1 and EN 419 241-2** - Protection profiles and security requirements for QESCDs, especially for remote signing.
- **ETSI TS 119 431 and TS 119 432** - Policy and security requirements for remote QESCDs operated by QTSPs.
- **Common Criteria (ISO/IEC 15408)** - General security certification framework used as the basis for evaluating QESCD conformity claims.

---

# 🟨 Layer 3 — Technical Overview - How it Works

QESCDs isolate and protect signature creation data throughout the signing process so that only the signatory, acting through a protected environment, can cause a valid qualified signature to be produced.

## 🔧 Example Architecture

### Process Flow

```
Person (Signatory)
   ↓ authenticates with strong authentication
QESCD (local device or remote service)
   ↓ generates signature using protected private key
Qualified Electronic Signature
   ↓ used by
Relying Party (online service, court, bank)

```

### Local vs Remote QESCD

```
Local QESCD
Signer → Smart Card or USB Token (QESCD) → Qualified Signature

Remote QESCD
Signer → Strong Authentication → QTSP Remote QESCD Service → Qualified Signature

```

## 📖 Example / Story

**Simple example**

A person receives a digital contract from a bank. They insert a qualified smart card into a reader and enter a PIN. The smart card, acting as a QESCD, uses the protected private key to generate a qualified electronic signature on the contract without ever exposing the key to the computer.

**Advanced example**

A lawyer uses a EUDI Wallet integrated with a remote QESCD operated by a QTSP. When the lawyer approves a filing, the wallet triggers strong multi-factor authentication. If successful, the remote QESCD inside the QTSP's secure infrastructure uses the lawyer's protected signing key to create a qualified electronic signature on the filing. The private key never leaves the secure module, but courts and public authorities can rely on the resulting qualified signature with a presumption of validity under eIDAS.

---

# 🔎 Continue Learning

---

- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - Legal effects and relationship to QESCDs.
- [**Qualified Certificate for Electronic Signature (QCES)**](/glossary/terms/qualified-certificate-for-electronic-signature-qc/) - Certificates required for QES.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - Providers that may operate QESCDs.
- [Reference Standards](/learn/reference-standards/) - Underlying technical and evaluation standards for QESCDs.

---

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).