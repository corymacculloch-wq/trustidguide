---
title: "Verifiable Presentation"
description: "A tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification. Certain types of verifiable presentations might contain data that is synthesized from, but does not contain, the original verifiable credentials (for example, zero-knowledge proofs)."
section: "Glossary"
draft: true
---

# Verifiable Presentation

Short Definition: A tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification. Certain types of verifiable presentations might contain data that is synthesized from, but does not contain, the original verifiable credentials (for example, zero-knowledge proofs).
Audience Level: Intermediate → Expert
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Authentication, Credential, Cryptography, Foundational Concepts, Verifiable Credential, Verification, Verifier
Primary Source(s): [W3C Verifiable Credentials Data Model v2.0](/learn/legal-sources/primary-sources/w3c-verifiable-credentials-data-model-v2-0/)
Status: Draft
Jurisdiction: Global
Last Reviewed: January 26, 2026
Slug: verifiable-presentation

# 📘 Quick Overview

[Verifiable Presentation](/glossary/terms/verifiable-presentation/) is a tamper-evident, cryptographically verifiable package of information that a [Holder](/glossary/terms/holder/) assembles and sends to a [Verifier](/glossary/terms/verifier/), usually derived from one or more [Verifiable Credential](/glossary/terms/verifiable-credential/)s. It is structured so that the verifier can check who authored the underlying data, whether it has been altered, and whether it is still valid.

In practice, verifiable presentations matter because they are the unit of "evidence in motion". They determine what a verifier actually sees, which claims are selectively disclosed, how much correlation is possible across transactions, and what technical evidence a relying party can keep on file to support its legal and regulatory obligations.

### Why this matters

- They are the main object that a verifier and [Relying Party](/glossary/terms/relying-party/) will actually process at run time, not raw verifiable credentials.
- They are the primary place where **selective disclosure** and **zero-knowledge proofs** are applied in privacy-preserving architectures.
- Their structure and signing model affect how a relying party can demonstrate due diligence, audit trails, and compliance under regimes such as eIDAS 2.0 and data protection law.
- Design mistakes in verifiable presentations (for example, over-disclosure or correlating identifiers) can quietly undermine privacy and change the risk profile of an entire scheme.

## 🔗 Closely Related Terms

- Verifiable credential - A tamper-evident credential whose authorship can be cryptographically verified. A verifiable presentation is assembled **from** one or more verifiable credentials, often with additional holder- or verifier-specific data.
- Presentation - A more general term for any set of claims or documents presented to a verifier. A verifiable presentation is a **presentation with cryptographic verifiability** as defined by the W3C Verifiable Credentials Data Model.
- Holder - The role that creates verifiable presentations from stored credentials, often in a wallet or credential repository.
- Verifier - The role that receives a verifiable presentation and runs verification and validation steps before relying on the claims.
- Relying party - A legal or contractual role that relies on the result of verification. In many systems the verifier and relying party are the same system, but they can also be distinct.

## ❌ Common Misunderstandings

### Misconception #1 - A verifiable presentation is just a bundle of verifiable credentials

**Misunderstanding:** A verifiable presentation is nothing more than several verifiable credentials sent together.

**Reality:** A verifiable presentation is a **signed wrapper** that can include derived proofs, selective disclosure, and extra context such as terms of use. It can change how much information is revealed, what is linkable across sessions, and how the verifier ties the evidence to a specific transaction.

### Misconception #2 - Verifiable presentations always contain the full verifiable credentials

**Misunderstanding:** A verifiable presentation must embed the original verifiable credentials in full.

**Reality:** Under the W3C data model, a verifiable presentation can contain **data synthesized from, but not containing, the original verifiable credentials**, for example through zero-knowledge proofs or selective disclosure schemes. The verifier still gets cryptographic evidence, but does not necessarily see the full credential content.

### Misconception #3 - Only issuers control what goes into a verifiable presentation

**Misunderstanding:** Since issuers define verifiable credentials, they also fully control what is presented to verifiers.

**Reality:** The **holder** (or the holder's wallet) constructs verifiable presentations. Issuers control the structure and semantics of credentials they issue, but the holder decides how to combine them, which attributes to disclose, and to whom they are presented, subject to the verifier's policy.

### Misconception #4 - Verifiable presentations prove that the claims are true

**Misunderstanding:** If verification succeeds, the claims in the verifiable presentation must be true.

**Reality:** Successful verification shows that the presentation and its underlying credentials are authentic, unaltered, and current **according to the chosen trust framework**. Whether a relying party should treat the claims as sufficient for a decision is a separate validation and risk question.

## 🧩 Multiple Meanings

### 🔍 Difference in one sentence

A **verifiable presentation** is both a formal term in the W3C Verifiable Credentials Data Model and a more loosely used phrase in industry for "whatever a wallet sends to a verifier"; careful design must reconcile the standard's precise semantics with local implementations and legal roles.

### 🧾 One meaning or several?

- **Standards meaning (W3C VC Data Model v2.0)** - A verifiable presentation is "a tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification", and it may contain data synthesized from, but not containing, the original verifiable credentials.
- **Implementation meaning** - Implementers often use "presentation" or "VP" for concrete protocol messages (for example, an OpenID for Verifiable Presentations response, or a DIDComm message) that carry verifiable credential data plus transport-specific metadata.
- **Legal and governance meaning** - From a legal perspective, the same artefact might be characterised as an **electronic statement**, **evidence package**, or **electronic document** issued or transmitted in the context of a particular scheme or trust framework, with consequences for retention, evidence, and liability.

When designing systems, it is important to specify both the **data model meaning** (W3C VC) and the **protocol or legal meaning** (how local laws and contracts treat the evidence).

## 🧭 Multi-Level Abstraction

### Concept-level meaning

At the concept level, a verifiable presentation is the **thing shown to a verifier** to prove claims about a subject, derived from one or more authoritative credentials and bound to a particular transaction or interaction.

### Implementation-level meaning

At the implementation level, a verifiable presentation is a **signed JSON(-LD) or similar structure** that references credential data, potentially includes zero-knowledge proofs or selective disclosure proofs, and is carried over a protocol such as HTTP, OpenID for Verifiable Credential Issuance/Presentation, DIDComm, or wallet-specific APIs.

### Instance-level meaning

For a particular transaction, the instance of a verifiable presentation includes:

- The **specific credential-derived data** disclosed for that interaction.
- **Proofs and signatures** that allow the verifier to check issuer, holder, and integrity.
- **Contextual data** such as timestamps, audience or nonce values, and terms of use.

Changing the abstraction level changes what counts as "the same" presentation. Two protocol messages may be different at instance level (different nonces) but represent the same conceptual presentation of underlying claims.

## 🧑‍💼 Role-Based Meaning

### 🏛 Legal and policy readers

For legal and policy readers, a verifiable presentation is an **evidentiary artefact**: a structured, cryptographically protected package of data on which a relying party bases a decision (for example, admitting someone to a service, concluding a contract, or granting cross-border access).

Key questions include:

- Who is legally responsible for the content of the presentation and the underlying credentials (issuer, holder, wallet provider, scheme operator)?
- How does the presentation relate to consent, data minimisation, and purpose limitation under data protection law?
- What evidence from the presentation must be retained to demonstrate that the relying party acted with appropriate diligence and relied on supervised or qualified trust services where applicable?

### 🛠 Technical and architecture readers

For technical and architecture readers, a verifiable presentation is a **message format and proof container** that must:

- Support **binding to the verifier's challenge** (for example, via nonces and audience restriction) to prevent replay.
- Enable **selective disclosure** and, where required, unlinkable presentations across different verifiers.
- Integrate with key management (for issuer keys, holder keys, and potentially device keys) and trust anchors (for example, PKI, DIDs, or eIDAS trust lists).

The design choices at this level (proof format, binding to transport protocols, handling of revocation state) directly affect what a court or regulator later sees as evidence of proper verification.

## 🎨 Analogy & Contrasts

### Analogy - Envelope with notarised extracts

Think of a verifiable credential as a **full paper file** about you kept in a secure archive, and a verifiable presentation as a **sealed envelope** containing only notarised extracts that are relevant to a specific transaction, together with a cover note explaining how and why they are being used.

The verifier only receives the envelope. The archive (credentials) might remain with the issuer or in your personal vault (wallet), but the presentation is what the relying party sees and stores.

### Paper vs digital contrasts

- On paper, you typically photocopy or scan the whole document and hand it over, making over-disclosure and correlation easy.
- With verifiable presentations, you can **derive proofs** that reveal only the attributes needed (for example, "over 18" instead of full date of birth), yet still allow cryptographic verification of issuer, integrity, and status.
- On paper, it is hard to prove later that a verifier followed the correct procedure. With well-designed verifiable presentations, evidence of correct verification and terms of use can be recorded in a structured way.

# 🟦 Layer 1 - Meaning & Explanation

### Plain-language definition

In this glossary, a **verifiable presentation** is a **cryptographically verifiable package of claims** that a holder assembles from one or more verifiable credentials and sends to a verifier for a specific purpose. It is tamper-evident, can be tied to a particular transaction, and can support selective disclosure and privacy-preserving proofs.

The W3C Verifiable Credentials Data Model v2.0 defines a verifiable presentation as:

> A tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification. Certain types of verifiable presentations might contain data that is synthesized from, but does not contain, the original verifiable credentials (for example, zero-knowledge proofs).
> 

### Why this matters for trust, risk, and regulation

- **Trust at a distance** - Verifiable presentations enable verifiers and relying parties to trust digital evidence at a distance, without direct contact with the issuer, provided they use an appropriate trust framework and verification policy.
- **Evidence and accountability** - They provide structured, machine-verifiable evidence that can support audit trails, dispute resolution, and liability analysis when things go wrong.
- **Privacy and proportionality** - Because they can be constructed using selective disclosure and zero-knowledge techniques, verifiable presentations are a key tool for meeting data minimisation and proportionality requirements.
- **Interoperability** - Standardised data model and proof formats (for example, W3C VC Data Model, VC-JOSE-COSE, VC Data Integrity) allow different wallets, issuers, and verifiers to interoperate while still enforcing local legal and policy constraints.

# 🟥 Layer 2 - Legal & Standards References

### Under eIDAS 2.0 and related frameworks

Under **eIDAS 2.0**, there is no single, formal legal definition of "verifiable presentation". Instead:

- The Regulation focuses on **European Digital Identity Wallets**, **electronic attestation of attributes (EAA)**, **qualified electronic attestation of attributes (QEAA)**, and **electronic identification means**.
- In many EU architectures, the artefact that a wallet sends to a relying party - often based on the W3C Verifiable Credentials Data Model - functions as the **presentation** of those electronic attestations of attributes.
- The legal effects (for example, equivalence to paper documents, evidentiary weight, or liability of trust service providers) attach primarily to:
    - the **trust services** (such as providers issuing QEAAs or operating wallet infrastructure), and
    - the **decision** taken by the relying party based on the evidence in the presentation.

When a scheme uses W3C verifiable credentials and verifiable presentations under an eIDAS 2.0 framework, it should:

- Specify how the **data model terms** (credential, presentation, holder, verifier) map to the legal roles and trust services defined in the Regulation.
- Define retention, logging, and evidence requirements for relying parties when storing or reproducing verifiable presentations (or their essential elements) for audit and dispute resolution.
- Clarify how revocation or status information for underlying credentials must be checked at the time of verification.

### Standards and technical specifications

Core standards that define or shape the meaning of a verifiable presentation include:

- **W3C Verifiable Credentials Data Model v2.0** - Defines "verifiable presentation", roles (holder, verifier), and the relationship to verifiable credentials, including support for zero-knowledge proofs and selective disclosure.
- **W3C VC Data Integrity** and **W3C VC JOSE-COSE** - Define securing mechanisms and proof formats (embedded and enveloping proofs) that can be used to construct verifiable presentations.
- **OpenID for Verifiable Credential Issuance (OID4VCI) and OpenID for Verifiable Presentations (OID4VP)** - Define protocol flows where a wallet creates and sends a presentation in response to a verifier's request.
- **DID-based and PKI trust frameworks** - Provide the underlying verification material (keys, certificates, DID Documents, or trust lists) used to verify proofs in verifiable presentations.

For any concrete deployment, local **scheme rules** or **governance frameworks** should specify which of these standards are in scope, required profiles, and any constraints (for example, mandatory selective disclosure, limits on correlation identifiers, or mandatory logging).

# 🟨 Layer 3 - Technical Overview - How it Works

### High-level mechanics

At a high level, creating and using a verifiable presentation involves:

1. **Credential issuance** - One or more issuers create verifiable credentials about a subject and deliver them to a holder's wallet or credential repository.
2. **Presentation request** - A verifier sends a request for specific claims or credential types, often including a nonce and audience restriction.
3. **Presentation construction** - The holder's wallet selects relevant credentials, applies selective disclosure or zero-knowledge proof mechanisms where available, and builds a verifiable presentation object.
4. **Proof and binding** - The presentation is signed or otherwise bound to:
    - the holder (for example, a key controlled by the wallet or device), and
    - the verifier's challenge (nonce, audience, or session identifier),
    
    so that replay and man-in-the-middle attacks are mitigated.
    
5. **Verification** - The verifier checks:
    - conformance to the expected data model and profile,
    - cryptographic validity of proofs,
    - trust in issuers and key material (for example, through trust lists or DID resolution), and
    - revocation or status of the underlying credentials.
6. **Validation and decision** - The relying party applies business rules and compliance checks, then decides whether to accept the claims for the specific purpose.

### Example text-described diagram

```
Diagram - Verifiable presentation flow

[Issuer] --issues credential--> [Holder wallet]
[Verifier] --presentation request (nonce, policy)--> [Holder wallet]
[Holder wallet] --verifiable presentation (proofs, disclosed attributes)--> [Verifier]
[Verifier] --status and trust checks--> [Trust infrastructure]
```

This diagram abstracts over implementation details such as transport protocols, but highlights that the presentation is created at the holder side, in response to a verifier's policy.

### Lifecycle and status

A verifiable presentation is typically **short-lived**:

- It is constructed for a specific transaction or session.
- It may embed time-limited information (nonces, expiry times, proof freshness requirements).
- The long-term validity and revocation model lives at the **credential** or **trust framework** level (for example, status lists, certificate revocation lists), which the verifier must consult when processing the presentation.

From an architectural perspective, this separation allows:

- **Wallets** to focus on correct, policy-compliant construction of presentations.
- **Verifiers** to specialise in status checking, risk scoring, and integration with relying party systems.

# 🔎 Continue Learning

- **W3C Verifiable Credentials Data Model v2.0** - See the sections defining verifiable credentials, verifiable presentations, and the roles of holder and verifier.
- **OpenID for Verifiable Presentations (OID4VP)** - For examples of protocol flows where wallets construct presentations in response to verifier requests.
- **Privacy and selective disclosure guidance** in VC-related specifications and implementation guidelines, especially around unlinkability and correlation.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).