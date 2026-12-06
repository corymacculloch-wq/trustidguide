---
title: "Verifiable Credential"
description: "A Verifiable Credential is a tamper-evident digital credential that contains claims about a subject, can be cryptographically proven to come from an issuer, and can be selectively disclosed by the holder."
section: "Glossary"
draft: true
---

# Verifiable Credential

Short Definition: A Verifiable Credential is a tamper-evident digital credential that contains claims about a subject, can be cryptographically proven to come from an issuer, and can be selectively disclosed by the holder.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Claims, Credential, Digital Identity, Foundational Concepts, Verifiable Credential
Primary Source(s): [W3C Verifiable Credentials Data Model v2.0](/learn/legal-sources/primary-sources/w3c-verifiable-credentials-data-model-v2-0/)
Status: Draft
Jurisdiction: Global
Slug: glossary-verifiable-credential
Acronym: VC

# 📘 Quick Overview

A [Verifiable Credential](/glossary/terms/verifiable-credential/) is a tamper evident digital [Credential](/glossary/terms/credential/) that contains claims about a subject, is cryptographically signed by an issuer, and can later be proven to be authentic from an author and unaltered. In practice, it is the digital counterpart to documents such as a passport, diploma, or licence, but expressed in a standardized data model so that different wallets, issuers, and verifiers can understand and validate it.

For trust and regulation, Verifiable Credentials matter because they separate **what is being asserted** (the claims) from **how trust is established** (cryptography, governance, and legal frameworks). Under eIDAS 2.0, Verifiable Credentials and related formats are a key way to carry [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) and electronic attestations of attributes in the European Digital Identity (EUDI) Wallet ecosystem.

## 🔗 Closely Related Terms

- Credential - A broader term for any evidence or document that proves something about a subject. A Verifiable Credential is a specific, digital, cryptographically protected form of credential.
- Claim - An individual statement or data element inside a Verifiable Credential (for example, date of birth, degree title, or licence status). Claims are the pieces of information that the Verifiable Credential packages and protects.
- Electronic Attestation of Attributes (EAA / QEAA) - Under eIDAS 2.0, a regulated kind of credential that attests to attributes with legal effect. Many implementations use Verifiable Credentials as the technical container for these attestations.
- European Digital Identity (EUDI) Wallet - The regulated wallet that stores and presents Verifiable Credentials, including PID credentials and QEAAs, in the EU framework.
- Person Identification Data (PID) - The core identity dataset that can be carried as a PID credential in formats aligned with the Verifiable Credentials Data Model.

### 🔍 Difference in One Sentence

- Verifiable Credential vs Credential - Every Verifiable Credential is a credential, but not every credential is verifiable, because only some are structured and signed so that any conforming verifier can check their authenticity and integrity.

## ❌ Common Misunderstandings

### Misconception #1 - A Verifiable Credential is just a PDF with a digital signature

**Misunderstanding:** A Verifiable Credential is simply any electronic document that has been signed electronically, for example a PDF with a digital signature.

**Reality:** A Verifiable Credential follows a specific, machine readable data model (such as the W3C Verifiable Credentials Data Model) where claims, subject identifiers, issuer identifiers, proofs, and status information are all structured in a standard way. While a PDF can be one of the data fields or attachments, the Verifiable Credential itself is a structured object designed for automated verification, selective disclosure, and reuse across many verifiers.

### Misconception #2 - Verifiable Credentials and digital identity wallets are the same thing

**Misunderstanding:** The term Verifiable Credential refers to the same thing as a digital identity wallet.

**Reality:** A Verifiable Credential is the data object that holds claims and cryptographic proofs. A wallet, such as the European Digital Identity (EUDI) Wallet, is the tool that requests, stores, manages, and presents Verifiable Credentials on behalf of the holder.

### Misconception #3 - A Verifiable Credential is always legally binding by itself

**Misunderstanding:** If information is issued as a Verifiable Credential, it automatically has full legal effect and replaces all other evidentiary requirements.

**Reality:** Legal effect depends on the surrounding framework. Under eIDAS 2.0, a Verifiable Credential used as a PID credential or electronic attestation of attributes must meet specific regulatory and standards based requirements before relying parties can treat it as legally equivalent to traditional paper or electronic documents. The Verifiable Credential format alone does not create legal status.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

For now, **Verifiable Credential** is more of a technical and policy term than a defined legal term in eIDAS itself. Under eIDAS 2.0, it appears indirectly through references to **electronic attestations of attributes**, **PID credentials**, and the standards that Member States must follow for the EUDI Wallet ecosystem. The legal meaning therefore depends on how a given jurisdiction incorporates or profiles the Verifiable Credentials Data Model within its implementing acts and national laws.

### 🛠 Technical Meaning

The term is found the W3C’s [**Verifiable Credentials Data Model**.](https://www.w3.org/TR/vc-data-model-2.0/#dfn-credential) ****Technically, a Verifiable Credential is a tamper-evident [Credential](/glossary/terms/credential/) whose authorship can be cryptographically verified. Verifiable credentials can be used to build [verifiable presentations](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-presentation), which can also be cryptographically verifiable.

### 💬 Common or Industry Use

In industry conversation, **Verifiable Credential** is often used loosely to mean any credential following the W3C Verifiable Credentials Data Model, even if it uses different encodings (JSON LD, JWT, SD JWT VC, or mdoc aligned structures). It is also used as shorthand for any credentials exchanged in OpenID4VCI and OpenID4VP based ecosystems, including the EUDI Wallet.

### 🧾 One Meaning or Several

There is one core technical idea - a cryptographically verifiable, machine readable credential - but multiple concrete profiles and legal wrappers. In practice, the exact meaning depends on the combination of: the data model and format, the proof mechanism, and the regulatory framework in which the credential is issued and relied upon.

## 🧭 Multi-Level Abstraction

### Concept level meaning

At the concept level, a Verifiable Credential is a **trust carrying container**: it packages claims about a subject together with enough cryptographic and governance context that another party can decide whether to rely on those claims.

### Implementation level meaning

At the implementation level, a Verifiable Credential is a JSON or binary object following a reference data model (for example, W3C VCDM) with fields for issuer, subject, issuance time, expiry, credential schema, claims, proof format, and status mechanisms. Implementers must choose specific encodings and libraries that match their ecosystem and regulatory requirements.

### Instance level meaning

For a real user or relying party, a Verifiable Credential is a specific item in the wallet - for example, a digital ID card, a diploma, or a professional licence - that can be presented and checked online just as a physical card or paper document would be checked in person.

## 🧑‍💼 Role-Based Meaning

### For legal and policy readers

For legal and policy readers, Verifiable Credentials are a way to **encode legal rights, identity information, and attributes** into digital artefacts that can be reliably checked across borders and systems. They raise questions about liability allocation between issuers, wallet providers, and relying parties, and they must be aligned with rules on identification, authentication, data protection, and evidence in court.

### For technical and architecture readers

For technical and architecture readers, Verifiable Credentials are a **building block for identity and authorisation flows**. They determine data structures, key management requirements, proof formats, and how wallets and verifiers communicate using protocols such as OpenID4VCI and OpenID4VP.

### Connecting the two perspectives

The legal side decides **what must be trustworthy and who is accountable**. The technical side decides **how that trust is achieved and demonstrated in code and protocols**. When specifications under eIDAS 2.0 profile Verifiable Credentials, they are translating legal expectations (for example, uniqueness of PID or reliability of attribute attestations) into constraints on schemas, proof mechanisms, and wallet behaviour.

## 🎨 Analogy & Contrasts

Think of a Verifiable Credential as a **digitally signed, tamper evident ID card** that lives in a secure app rather than in your pocket. The card is designed so that any authorised checker can quickly see who issued it, what it claims, and whether it is still valid.

On paper, trust in a credential often depends on visible security features, seals, and familiarity with the issuer. In a Verifiable Credential world, trust depends on cryptographic signatures, trust lists, conformance to standards, and the correct behaviour of wallets and verifiers. The human visual inspection is replaced by machine verification.

# 🟦 Layer 1 - Meaning & Explanation

A [Verifiable Credential](/glossary/terms/verifiable-credential/) is a digital credential that carries claims about a subject in a standardized structure and is protected by cryptographic proofs so that any conforming verifier can automatically check who issued it, whether it has been altered, and whether it is still valid. It normally includes information about the issuer, subject identifiers, the claims themselves, and a proof section that encodes signatures and related security data.

In real systems, Verifiable Credentials show up whenever a wallet needs to present reliable evidence about a person or organisation - for example, presenting a PID credential in the EUDI Wallet, proving age to an online service, or providing a professional qualification to a relying party. They matter because they provide a **portable, interoperable, and automatable** way to move trust in identity and attributes from paper and siloed systems into an open, multi party digital ecosystem.

## 🧠 Memory Hook

"Standardised digital ID cards for data - cryptographically signed, wallet ready, and machine verifiable."

## 💬 Super Simple Version

A Verifiable Credential is a digital card in your wallet that proves something important about you or your organisation, and that apps can automatically verify without having to trust screenshots or PDFs.

## ⭐ Why This Matters

- Lets identity and attribute data travel safely between different countries, sectors, and systems.
- Enables selective disclosure so users can prove exactly what is needed and no more.
- Provides a clear technical bridge between legal trust frameworks (like eIDAS 2.0) and everyday digital services.
- Reduces onboarding friction and manual document checks for banks, public services, employers, and many other relying parties.

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS or eIDAS 2.0

Under eIDAS 2.0, Verifiable Credentials appear mainly through their **use as containers** for:

- Person Identification Data (PID) credentials.
- Electronic attestations of attributes (EAA / QEAA).

The legal text defines obligations for:

- **Issuers** - such as designation, supervision, and assurance requirements.
- **Wallet providers** - including security, certification, and user rights.
- **Relying parties** - including when they must accept certain credentials and how they handle data protection.

Delegated and implementing acts, along with the EU Architecture and Reference Framework, then identify specific data models and proof mechanisms (for example, W3C Verifiable Credentials and ISO/IEC 18013 5 based mdoc formats) as compliant ways to represent these credentials.

## 🌐 Technical Standards

At the standards level, Verifiable Credentials are grounded in:

- **W3C Verifiable Credentials Data Model (VCDM) 2.0** - Defines the core concepts, data model, and ecosystem roles for Verifiable Credentials, including issuers, holders, verifiers, proofs, and status mechanisms.[[1]](https://www.w3.org/TR/vc-data-model-2.0/)
- **Verifiable Credentials Data Integrity and JOSE/COSE profiles** - Define how credentials are signed and verified using linked data proofs or JOSE/COSE based mechanisms.[[2]](https://www.w3.org/TR/vc-data-integrity/)[[3]](https://www.w3.org/TR/vc-jose-cose/)
- **OpenID for Verifiable Credential Issuance (OpenID4VCI)** and **OpenID for Verifiable Presentations (OpenID4VP)** - Define how credentials are requested, issued, and presented between issuers, wallets, and verifiers, without redefining the credential format itself.[[4]](https://eudi.dev/2.2.0/architecture-and-reference-framework-main/)
- **ISO/IEC 18013 5 and related mobile document standards** - Provide an alternative but converging model for mobile documents that is profiled alongside VCDM in the EUDI Wallet ecosystem.[[5]](https://www.nist.gov/blogs/cybersecurity-insights/digital-identities-getting-know-verifiable-digital-credential-0)

These standards are profiled in EU documentation, including the EUDI Wallet Architecture and Reference Framework and the PID Identification Manual, to ensure that credentials used for PID and attribute attestations meet legal and interoperability requirements.[[6]](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/930451131/PID+Identification+Manual)

# 🟨 Layer 3 - Technical Overview - How it Works

## How it Works - Issuer Holder Verifier

A typical Verifiable Credential flow involves three main roles:

1. **Issuer** - creates and signs the Verifiable Credential.
2. **Holder** - stores the credential in a wallet and controls its use.
3. **Verifier** - requests and validates presentations of the credential.

At a high level:

- The issuer performs identity proofing or attribute validation and then constructs a credential object following an agreed schema and data model.
- The issuer signs the credential using a key that verifiers can link back to a trust anchor (for example, a trust list or certificate chain).
- The holder receives the credential, typically via an issuance protocol such as OpenID4VCI, and stores it in a secure wallet.
- When needed, the verifier sends a request specifying the claims or credential types required.
- The wallet creates a **verifiable presentation**, optionally performing selective disclosure or zero knowledge proofs, and signs the presentation to prove possession and holder binding.
- The verifier checks the signatures, status information, schemas, and trust anchors, and then decides whether to rely on the claims.

```
Diagram - High level Verifiable Credential flow
Issuer ──issues signed VC──► Wallet (Holder)
Wallet ──presents verifiable presentation──► Verifier
Verifier ──checks signatures, status, and trust lists──► Decision to accept or reject
```

## How it Works - Under the Hood

Under the hood, a Verifiable Credential typically includes:

- **Metadata** - identifiers for the credential, issuer, and subject.
- **Claims** - the actual data about the subject, structured according to a schema.
- **Proof section** - cryptographic material such as signatures, public key references, and proof types.
- **Status information** - links to revocation or suspension status lists.

Systems that use Verifiable Credentials must also implement:

- **Key and trust management** - to know which issuer keys are trusted and how to update or revoke them.
- **Presentation logic** - to generate verifiable presentations and enforce selective disclosure.
- **Policy evaluation** - to map incoming credentials and claims to access control or onboarding rules.

In the EUDI Wallet context, these pieces are constrained by EU profiles so that wallets, issuers, and verifiers across Member States can interoperate while meeting legal and privacy requirements.

## Example Architecture or Flow - Age Verification with a PID Credential

Consider an online service that must check whether a user is over 18:

1. The user’s EUDI Wallet holds a PID credential as a Verifiable Credential issued by a Member State authority.
2. The online service, acting as verifier and relying party, sends a presentation request asking for proof that the user is over 18, not the full date of birth.
3. The wallet shows the request to the user, who consents.
4. The wallet constructs a verifiable presentation that either:
    - reveals a derived claim "ageOver18 - true" based on the PID date of birth, or
    - produces a zero knowledge proof that the date of birth encoded in the credential implies age over 18.
5. The online service verifies:
    - the issuer signature and credential status,
    - that the wallet has proven possession of the relevant key (holder binding),
    - that the credential and presentation conform to the required profiles and policies.
6. If everything is valid, the service grants access without ever seeing the user’s exact date of birth.

This flow illustrates how Verifiable Credentials let systems meet legal and policy requirements (such as age checks and data minimisation) using standardised, interoperable technical mechanisms.

# 🔎 Continue Learning

- [Identity](/glossary/terms/identity/) - Broader concept that Verifiable Credentials help to represent in digital systems.
- Claim - The atomic statements inside a Verifiable Credential. See the term entry for a deeper explanation.
- Credential - The general category that includes both traditional documents and their digital, verifiable counterparts.
- European Digital Identity (EUDI) Wallet - The regulated wallet that manages PID credentials and other Verifiable Credentials under eIDAS 2.0.
- EUDI Wallet Technical Standards - Reference standards and profiles for the EUDI Wallet and its supported credential formats.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).