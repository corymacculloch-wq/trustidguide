---
title: "Electronic Signature"
description: "Electronic Signature is data in electronic form which is attached to or logically associated with other data in electronic form and which is used by a natural person to sign, providing a digital method for legally confirming approval or acceptance of the signed content under eIDAS 2.0."
section: "Glossary"
draft: true
---

# Electronic Signature

Short Definition: Electronic Signature is data in electronic form which is attached to or logically associated with other data in electronic form and which is used by a natural person to sign, providing a digital method for legally confirming approval or acceptance of the signed content under eIDAS 2.0.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: Global
Last Reviewed: December 11, 2025
Next Review: July 1, 2026
Slug: glossary-electronic-signature

# 📘 Quick Overview

An [Electronic Signature](/glossary/terms/electronic-signature/) is data in electronic form which is attached to or logically associated with other data in electronic form and which is used by a natural person to to sign. 

---

## 🔗 Closely Related Terms

- [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) - A higher-assurance form of [Electronic Signature](/glossary/terms/electronic-signature/) with strict technical requirements.
- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - The **highest** legal assurance form of [Electronic Signature](/glossary/terms/electronic-signature/); equivalent to a handwritten signature under EU law.
- **Electronic Seal** - Similar to an [Electronic Signature](/glossary/terms/electronic-signature/) but used by **legal persons**, not natural persons.
- [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/) - An Electronic Attestation file upon which an [Electronic Signature](/glossary/terms/electronic-signature/) may be based.
- **Electronic signature creation data** - Unique data which is used by the signatory to create an electronic signature.

### 🔍 Difference in One Sentence

An [Electronic Signature](/glossary/terms/electronic-signature/) is the broad category of any electronic data used to sign, while [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) and [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) are progressively more secure and legally assured forms that meet specific technical and regulatory requirements.

## ❌ Common Misunderstandings

### Misconception #1 - Just a Scanned Handwritten Signature

**Misunderstanding:** An [Electronic Signature](/glossary/terms/electronic-signature/) is just a scanned handwritten signature, or it must be cryptographically secured.

**Reality:** There are many forms of [Electronic Signature](/glossary/terms/electronic-signature/)s under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and other similar legislation, ranging from simple typed names to cryptographically secured signatures.

### Misconception #2 - All Electronic Signatures Are Legally Equivalent to Handwritten Signatures

**Misunderstanding:** All [Electronic Signature](/glossary/terms/electronic-signature/)s have presumptive legal equivalence to a handwritten signature.

**Reality:** Only a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) guarantees that presumptive status in the EU.

### Misconception #3 - Electronic Signature Is the Same as an Electronic Signature Certificate

**Misunderstanding:** An [Electronic Signature](/glossary/terms/electronic-signature/) is the same as an [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/).

**Reality:** Certificates support signatures but are not signatures themselves. A certificate is used to verify the signature, while the signature is the data that represents the act of signing.

### Misconception #4 - Electronic Signature Is the Same as Authentication

**Misunderstanding:** An [Electronic Signature](/glossary/terms/electronic-signature/) is the same as authentication.

**Reality:** Authentication identifies you, while signing expresses **intent or approval**. Signing is a distinct act that conveys agreement or consent.

## 🧩 Multiple Meanings

The term has legal and technical connotations, which differ from common industry usage.

### 🏛 Legal Meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), an electronic signature is any **data in electronic form** which is attached to or logically associated with other data in electronic form and which is used by the signatory to sign.

### 🛠 Technical Meaning

An **Electronic Signature** is the result of a signing process, often involving cryptographic operations, that produces verifiable evidence of origin and integrity. Often implemented through signature algorithms such as RSA, ECDSA, Ed25519, or CMS/PKCS#7 formats.

### 💬 Common / Industry Use

Any electronic action used to sign, approve, or consent-clicking "I Agree" typed signatures, stylus-based signatures, or cryptographic signatures.

## 🧭 Multi-Level Abstraction

### **Concept-level meaning**

An electronic signature is a legally recognized mechanism allowing people to express consent, approval, or intent electronically in a trustable, verifiable way.

### **Implementation-level meaning**

Software implements e-signatures using algorithms (CMS, CAdES, XAdES, PAdES), secure key storage, timestamps, integrity checks, and cryptographic hashes.

### **Instance-level meaning**

For a user, it is a digital action—typing a name, tapping a screen, or approving via a wallet—that legally binds them to a document or transaction.

## 🧑‍💼 Role-Based Meaning

### **Legal actor / regulatory role**

- **Signatory -** Natural person who uses an [Electronic Signature](/glossary/terms/electronic-signature/) to express acceptance of content or a document.
- **[Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) -** Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a provider of [Trust Services](/glossary/terms/trust-services/) that *may* issue qualified certificates enabling [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/).

### **Technical actor / protocol role**

- **Signer module -** Uses private keys to generate signature.
- **Validation service -** Confirms integrity and certificate chain.

### **Ecosystem actor**

Banks, governments, e-commerce platforms, document-signature vendors, and courts may rely on such signatures in connection with their contracts or actions.

## 🎨 Analogy & Contrasts

A handwritten signature on paper becomes a **digital fingerprint** applied to electronic content.

---

# 🟦 Layer 1 - Meaning & Explanation

An [Electronic Signature](/glossary/terms/electronic-signature/) allows a natural person to sign documents or transactions digitally. Depending on its form, it can range from a simple click-to-accept to a fully cryptographically verifiable signature with strong legal assurance. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the stronger forms of [Electronic Signature](/glossary/terms/electronic-signature/)  (AdES and QES) provide integrity, traceability, and high trust.

## 🧠 Memory Hook

E-signature = **digital intent + integrity**.

## 💬 Super Simple Version

An electronic signature is how you sign something digitally to show you agree.

## ⭐ Why This Matters

- Enables legally valid digital transactions
- Reduces reliance on paper-based processes
- Supports cross-border digital commerce

---

# 🟥 Layer 2 — Legal & Standards References

## 📜  eIDAS / eIDAS 2.0

### **Definition of electronic signature**

**Article 3 (10)**

**Definition of electronic signature**

‘electronic signature’ means data in electronic form which is attached to or logically associated with other data in electronic form and which is used by the signatory to sign;

<aside>
💡

**Commentary**

- Definition and Foundation for Signature Hierarchy
    
    The definition of [Electronic Signature](/glossary/terms/electronic-signature/) under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) is extremely broad. It covers everything from simple typed signatures to cryptographically signed documents. However, broadness comes with weak evidentiary value unless additional safeguards exist. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) there are three tiers of signatures, each with with their own legal effect. 
    
    - **Simple Electronic Signature (SES) -** Any electronic data used for signing (e.g., typing a name in a form, clicking "I Agree"). It is admissible as evidence but has the lowest assurance.
    - [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) - Must be uniquely linked to the signatory, capable of identifying the signatory, created using electronic signature creation data that the signatory can, with a high level of confidence, use under their sole control, and linked to the data signed in such a way that any subsequent change in the data is detectable.
    - [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - An AdES created by a **Qualified Signature Creation Device (QSCD)** and based on a **qualified certificate** for electronic signatures issued by a [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/). A QES is the only signature level that is **legally equivalent to a handwritten signature** in all EU Member States.
- Significance of Definition - Non-Discrimination and Admissibility
    
    The primary relevance of this definition is found in **Article 25(1)** of the Regulation.
    
    - **The Mandate:** It prevents courts and public administrations from dismissing a signature solely because it is in an electronic format.
    - **Admissibility:** Even if a signature is "simple" (falling under this base definition), it must be admissible as evidence in legal proceedings. This provides the "legal floor" for all digital commerce in the EU.
- The Principle of Technology Neutrality
    
    This definition is intentionally "minimalist." By defining a signature simply as data "logically associated" with other data, the law remains **technology-neutral**.
    
    - **Legal Durability:** Because it doesn't specify "cryptography" or "biometrics," the law does not become obsolete when technology changes. Whether it is a typed name in an email or a sophisticated blockchain-based hash, it fits under this broad umbrella.
    - **Low Barrier to Entry:** This creates the category of the **Simple Electronic Signature (SES)**. It ensures that even the most basic digital agreements have a baseline of legal recognition.
- The *Animus Signandi* (Intent to Sign)
    
    The most critical legal phrase in the definition is **"used by the signatory to sign"**.
    
    - **Data vs. Signature:** Not all data associated with a document is a signature. Metadata (like a file size or creation date) is "logically associated" with a file, but it is not a signature because it was not used *by the signatory* with the intent to sign.
    - **The Act of Will:** In court, this definition forces the focus onto the **intent**. The legal relevance is that the signature serves as evidence that a specific person deliberately approved the content of the document.
- Interaction with the EUDI Wallet
    
    In [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), this definition takes on new life through the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/).
    
    - **Free for Citizens:** Member States must now ensure that natural persons can use their Wallets to create "qualified" versions of these signatures for non-professional use, free of charge.
    - **Democratization:** By embedding the ability to sign into the Wallet, the "electronic signature" moves from being a niche corporate tool to a standard civic right for every European citizen.
</aside>

### **Legal Effect — Valid in proceedings**

**Article 25 (1)**

**Legal Effect — Valid in proceedings**

**Legal effect of qualified electronic signatures**

**Commentary**

Article 25 confirms that electronic signatures cannot be denied legal effect or admissibility solely because they are in electronic form or because they are not qualified, but grants [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) a special status: a QES must be given the same legal effect as a handwritten signature. This creates a strong presumption in litigation and administrative practice and greatly simplifies cross-border acceptance, since a court or authority does not need to re-evaluate the technical implementation if qualification is established.

## 📜 Other Laws

For many use cases, sectoral or national laws specify when a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) is required or preferred - for example in land registries, corporate filings, or certain consumer contracts. These frameworks typically rely on the eIDAS definition but may add context specific formalities.

## 📜 Other Laws

- **EU consumer contract laws** accept electronic signatures unless a special legal form is required.
- **National civil procedure rules** often assign **higher evidentiary weight** to signatures fulfilling the criteria for AdES and QES.
- **AML/KYC onboarding** may require advanced or qualified signatures for account opening.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for technical standards applicable to this term.  Electronic signatures are supported by standards such as:

- **ETSI signature formats** (PAdES, XAdES, CAdES)
- **ETSI validation standards**
- **PKI (X.509 certificates)** for higher-assurance signatures

Technical standards specify *how [Electronic Signature](/glossary/terms/electronic-signature/)s are created and verified*; [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and other electronic transactions laws determines *their legal effect*.

---

# 🟨 Layer 3 — Technical Overview - How it Works

How an [Electronic Signature](/glossary/terms/electronic-signature/) works depends on the signature assurance type. At the technical level, most high-assurance implementations follow the same broad pattern - keys, signature algorithms, binding to data, and evidence.

### 🔑 Core technical ingredients

- A **signing key** held or controlled by the signatory (directly or via a secure device or wallet)
- A **verification key** or certificate that others can use to verify signatures
- A **signature algorithm** (for example, RSA, ECDSA, or EdDSA) and a signature format (for example, CMS, CAdES, XAdES, or PAdES)
- A **hash of the signed data** that is fed into the signature algorithm
- Optional **time-stamping, revocation, and status information** to show that the key and certificate were valid at the time of signing

These ingredients exist in Simple Electronic Signatures (SES), but they become more structured and constrained in [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) and [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/).

### 🧱 Example - simple click-to-sign (SES)

Imagine a basic SaaS e-signature flow with a low-assurance **Simple Electronic Signature (SES)**:

- The user logs in to the service and reviews a PDF contract in a browser.
- The user types their name in a signature box and clicks a **Sign** button.
- The service records a set of data - user ID, email, IP address, timestamp, document hash, and the typed name.
- The service computes a cryptographic hash of the document and stores it with the audit trail.
- When challenged later, the provider can show the audit log, the document, and the hash to demonstrate that the user was authenticated and expressed intent at a specific time.

Technically, this may or may not involve the user holding any private key at all. The "signature" is mostly a combination of **audit data + document hash + workflow records**, which still counts as an [Electronic Signature](/glossary/terms/electronic-signature/) under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) because it is data used by the signatory to sign.

### 🧱 Example - cryptographic AdES

For an [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/), the technical picture tightens:

- The signatory has **signature creation data** (for example, a private key in a secure token, smart card, HSM, or secure enclave on a device).
- The signing application prompts the user to approve a specific document or transaction and shows at least a hash or summary of what will be signed.
- The application computes a **hash** of the document (or a canonical representation of it).
- Using the private key and a signature algorithm (for example, ECDSA over a defined curve), the device generates a digital signature over the hash.
- The resulting signature object is packaged with the signatory’s certificate and relevant metadata using a standard format like CAdES, XAdES, or PAdES.
- Anyone can later verify the signature by checking the certificate chain, revocation status, and that the document has not changed.

Here, the **binding between private key, certificate, and person** is much stronger. The technical process is designed so that if the document or data changes, the signature verification fails.

### 🧱 Example - QES via an EUDI Wallet

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) created through the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) adds more structure:

- A [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) issues a **qualified certificate for electronic signature** and ensures that the signatory’s identity has been verified to a high level.
- The signatory’s **qualified signature creation device (QSCD)** is embedded in or connected to the Wallet. The private key cannot be exported and is protected by strong local controls (for example, PIN, biometric, secure hardware).
- A relying party (for example, a bank) sends a signing request to the Wallet, including a hash or canonical representation of the document, plus context (who is signing, for which transaction).
- The Wallet displays a clear summary of what is being signed and requests explicit confirmation from the user.
- When the user approves, the QSCD generates a digital signature over the document hash using the private key associated with the qualified certificate.
- The Wallet returns a signed object that includes the QES, the qualified certificate, time-stamp information, and any required policy or profile identifiers.
- Verifiers check the signature, confirm that the certificate is qualified and not revoked, and rely on the **EU trust list and supervision regime** to treat the signature as equivalent to a handwritten signature.

From a technical point of view, this QES flow looks similar to other cryptographic signatures, but:

- The **key protection** is stricter (QSCD requirements).
- The **certificate** carries qualified status and is traceable to a supervised QTSP.
- The **Wallet and QTSP** together provide strong evidence of who signed, when, and under which legal framework.

### 🔍 How Layer 3 connects back to trust and liability

- For SES-style flows, most trust comes from **context and evidence** (logs, IP, UX flows), so disputes focus on whether the person really acted and intended to sign.
- For AdES, trust shifts towards **key management and certificate binding** - did the right person control the key, and were integrity checks properly implemented.
- For QES, the relying party can lean on the **regulatory framework and supervision of QTSPs and QSCDs**, which is why courts treat QES differently in practice.

In all three cases, an [Electronic Signature](/glossary/terms/electronic-signature/) is ultimately a combination of **data, keys, and process** that creates verifiable evidence a person approved specific content at a specific time.

---

# 🔎 Continue Learning

---

- [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) - Explains the next tier of signature assurance with stronger technical and legal requirements.
- [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) - The highest assurance level, legally equivalent to handwritten signatures across the EU.
- [Qualified Trust Service Provider (QTSP)](/glossary/terms/qualified-trust-service-provider-qtsp/) - The regulated entity that issues qualified certificates enabling QES.
- [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) - The citizen tool that will enable free qualified signatures for all Europeans.
- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).