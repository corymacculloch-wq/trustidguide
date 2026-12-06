---
title: "Verification"
description: "Verification is the evaluation of whether a verifiable credential or verifiable presentation is an authentic and current statement of the issuer or presenter, including conformance, securing mechanism, and status checks, without assessing the truth of the underlying claims."
section: "Glossary"
draft: true
---

# Verification

Short Definition: Verification is the evaluation of whether a verifiable credential or verifiable presentation is an authentic and current statement of the issuer or presenter, including conformance, securing mechanism, and status checks, without assessing the truth of the underlying claims.
Audience Level: Beginner → Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Foundational Concepts, Verification
Status: Draft
Jurisdiction: Global
Slug: glossary-verification

# 📘 Quick Overview

In the context of digital ID technical implementation and systems, **Verification** is the evaluation of whether a [Verifiable Credential](/glossary/terms/verifiable-credential/) or **verifiable presentation** is an authentic and current statement of the [Issuer](/glossary/terms/issuer/) or presenter, respectively.[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification) It checks that the credential or presentation conforms to the W3C’s Verifiable Credentials Data Model, that the securing mechanism (for example, signatures or proofs) is correctly satisfied, and that any status checks (for example, revocation or suspension) succeed.

Crucially, **verification of a credential or presentation does not evaluate whether the underlying claims are true**.[[2]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-claims) It tells a relying party that the data structure and cryptography are sound, and that the credential is not known to be invalid. The relying party still needs separate [Validation](/glossary/terms/validation/) and risk assessment to decide whether, and under what conditions, to rely on the claims.

---

## 🔗 Closely Related Terms

- **Verifiable credential** - a tamper-evident credential whose authorship can be cryptographically verified.[[3]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-credential) Verification consumes a verifiable credential and checks its authenticity and current status, but does not by itself decide whether to rely on its claims.
- **Verifiable presentation** - a tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification.[[4]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-presentation) Verification checks the presentation’s integrity and status and that its proofs are correct.
- [Claim](/glossary/terms/claim/) - an assertion about a subject. Verification confirms that a claim appears in an authentic, current [Credential](/glossary/terms/credential/) or presentation, but not that the claim itself is factually correct.
- **Validation** - the assurance that a claim from a specific issuer satisfies a verifier’s business requirements for a particular use.[[5]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-validation) Verification is a technical and structural precondition; validation is where business rules and risk come in.
- [Verifier](/glossary/terms/verifier/) - the role that receives verifiable credentials or verifiable presentations and performs verification.[[6]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifier) Verification is the core function this role performs.

---

## ❌ Common Misunderstandings

### Misconception #1 - Verification means the claims are true

**Misunderstanding:** Once a verifiable credential or verifiable presentation has been verified, the information it contains must be factually correct.

**Reality:** Verification only establishes that the credential or presentation is **authentic, structurally correct, properly secured, and not marked invalid or revoked** under the applicable mechanisms.[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification) Whether the **claims** are true is a separate question addressed by **validation** and relying-party policy.

---

### Misconception #2 - Verification is just checking a digital signature

**Misunderstanding:** Verification is equivalent to checking that a digital signature matches a public key.

**Reality:** Signature checking is only one part. Verification also includes **conformance to the data model**, evaluation of the **securing mechanism** (for example, proof formats, envelopes, cryptosuites), and, if available, **status checks** such as revocation lists or status endpoints.[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification) Without these, the verification step is incomplete.

---

### Misconception #3 - Verification and validation are the same

**Misunderstanding:** If a credential has been “verified,” it can automatically be used for any business decision.

**Reality:** Verification is about **authenticity and currency** of a credential or presentation. **Validation** is about **suitability for a particular use**, like meeting KYC requirements or a specific assurance level.[[5]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-validation) A credential can be verified but still fail a relying party’s validation rules.

---

### Misconception #4 - Verification is independent of context

**Misunderstanding:** Verification always gives the same yes-or-no outcome, regardless of who is verifying or why.

**Reality:** The **low-level cryptographic outcome** (for example, signature valid / invalid) is context-independent, but the overall verification process often depends on **which contexts, trust anchors, and profiles** are in scope. Implementations typically wire verification to **specific registries, trust lists, and policies**, which means the effective result depends on configuration and use case.

---

## 🧩 Multiple Meanings

### 🔍 One word, several layers

- **Narrow W3C sense** - in the Verifiable Credentials Data Model, **verification** is precisely the evaluation of whether a verifiable credential or verifiable presentation is authentic, conforms to the specification, satisfies its securing mechanism, and passes any status checks.[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification)
- **Broader industry sense** - implementations and business stakeholders often use “verification” loosely to cover both:
    - the W3C verification step, and
    - **validation** against business rules and risk policies.
- **Regulatory / legal sense** - regulations may use “verification” to describe the **entire process** of checking identities and attributes, including evidence, supervision of providers, and assessment against legal thresholds.

For this glossary term, **verification** is anchored in the **W3C definition**: a structured, technical check on authenticity and currency of verifiable credentials and presentations, with an explicit boundary that it **does not attest to claim truth**.

---

## 🧭 Multi-Level Abstraction

### Concept-level meaning

At concept level, verification answers: **“Is this verifiable credential or verifiable presentation a genuine, current, and properly secured statement from the claimed issuer or presenter, according to the relevant specification and status information?”**

### Legal / regulatory level

- Legal frameworks (including eIDAS 2.0) often assume that relying on digital identity evidence is **preceded by defined verification steps**, such as:
    - confirming that evidence comes from a **recognized scheme or trust service**,
    - ensuring that any **revocation or status information** has been checked, and
    - using mechanisms aligned with **specified technical standards**.
- However, most legal documents **do not copy the W3C verification definition verbatim**. Instead, they rely on broader phrases such as “appropriate checks,” “verification procedures,” or “reliance under defined conditions.”

In an ecosystem where eIDAS-style trust services and W3C verifiable credentials coexist, W3C-aligned verification of VCs and VPs provides the **technical substrate** on which eIDAS-mandated or other regulatory checks can be layered.

### Institutional / governance level

- Organizations operationalize verification by:
    - choosing **which trust frameworks and trust lists** they accept,
    - defining **minimum verification steps** for particular products or risk levels, and
    - deciding which parts of the process must be **automated, logged, and periodically reviewed**.
- Here, verification becomes a set of **mandatory controls** mapped to the W3C mechanisms (conformance, securing mechanism, status) for VCs and VPs.

### Technical level

- For implementers, verification is a **concrete algorithmic pipeline** that:
    - parses and validates that the document is a **conforming VC or VP**,
    - checks **proofs or signatures** according to cryptographic profiles,
    - consults **status mechanisms** (for example, status lists, registries, or revocation endpoints),
    - enforces **data model rules** (contexts, types, required fields), and
    - outputs a **result object** (for example, success / failure plus reasons).
- Changes in legal or governance requirements (for example, new mandatory status mechanisms) map to **changes in this pipeline**: additional checks, stricter profiles, or different trust anchors.

---

## 🧑‍💼 Role-Based Meaning

### For legal / policy readers

From a legal and policy standpoint, verification is the **structured set of checks** a verifier is expected to undertake before relying on a verifiable credential or verifiable presentation. In a VC-based system, this includes demonstrating that:

- The document **conforms to the VC Data Model and profiles** that are in scope.
- The **securing mechanism is valid and correctly applied**.
- Required **status checks** (such as revocation) have been performed and passed.

Verification, in this sense, helps answer whether a relying party has exercised **reasonable and compliant reliance** on a digital credential, but it must be distinguished from **judging the substantive truth of the claims** and from **business-level validation**.

### For technical / architecture readers

For implementers and architects, verification is a **well-defined verification function** in code that:

- Takes as input:
    - a purported verifiable credential or verifiable presentation,
    - configuration about relevant contexts, trust anchors, and profiles.
- Produces as output:
    - a structured **verification result**, including:
        - success or failure,
        - reasons,
        - evidence (for example, which keys and status sources were used).

This is where engineers ensure that the system:

- Implements the W3C definition faithfully.
- Keeps cryptographic algorithms and status mechanisms up to date.
- Produces artefacts needed by legal and compliance functions (for example, logs that show that **verification** actually happened).

---

## 🎨 Analogy & Contrasts

### Paper vs digital

On paper, a verifier might:

- Inspect security features on a physical credential (holograms, watermarks).
- Check expiry date and any visible tampering.
- Optionally contact the issuer or check against a registry.

In the **VC world**, verification is the digital analogue:

- We inspect **data model conformance** instead of layout rules.
- We check **cryptographic securing mechanisms** instead of holograms.
- We consult **digital status mechanisms** instead of manual revocation lists.

Just as a paper check does not guarantee the truth of every fact printed on a document, VC **verification does not guarantee claim truth**. It ensures that a verifier is not relying on **obviously invalid or tampered evidence**.

### Everyday analogy

Think of verification as the process of:

> "Making sure an official-looking email really came from your bank, was not altered, and has not been revoked by them"
> 

It involves checking:

- The **format** of the message,
- the **security features** (for example, DKIM, SPF, cryptographic signatures),
- and any **recall or revocation signals**.

Whether you then **act** on the content – for example, clicking a link or wiring funds – is the separate step of **validation and risk acceptance**.

---

# 🟦 Layer 1 - Meaning & Explanation

**Verification** is the process, defined in the Verifiable Credentials Data Model, of evaluating whether a **verifiable credential** or **verifiable presentation** is an authentic and current statement of the issuer or presenter, respectively.[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification) It has three main components:

1. **Conformance** - the document matches the VC Data Model and any required profiles or schemas.
2. **Securing mechanism** - the cryptographic protections (for example, proofs, signatures, envelopes) are correctly formed and validate against the appropriate verification material.
3. **Status** - if the credential or presentation has a status mechanism, that mechanism indicates that it is still valid and usable.

Verification, by definition, **does not determine whether the claims are factually true**.[[2]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-claims) It only establishes that they are carried within a **conforming, properly secured, and non-revoked verifiable credential or verifiable presentation**. Decisions about whether to rely on those claims for a particular business, legal, or regulatory purpose are handled by **validation**, additional checks, and risk policies.

In terms of trust, verification is the step that turns a blob of data into something that can be treated as **evidence from a specific issuer or presenter, at a specific point in time, under known technical and status conditions**. It provides a shared, interoperable basis for higher-level reasoning about identity, attributes, and entitlements.

---

# 🟥 Layer 2 - Legal & Standards References

### 🏛 Under eIDAS 2.0 and related frameworks

Under eIDAS 2.0 and similar frameworks, verification is not defined in the same narrow way as in the Verifiable Credentials Data Model, but the law implicitly assumes that relying on digital credentials or identity evidence is preceded by **structured verification steps**, including:

- Ensuring that the evidence originates from a **recognized scheme or trust service** (for example, an electronic identification scheme, a qualified or non-qualified trust service).
- Ensuring that applicable **technical and status checks** have been performed according to referenced standards.
- Ensuring that the relying party’s use of the evidence fits within the **scope and conditions** under which the provider and scheme are recognized or supervised.

In an ecosystem where eIDAS-style trust services and W3C verifiable credentials coexist, W3C-aligned verification of VCs and VPs provides the **technical substrate** on which eIDAS-mandated or other regulatory checks can be layered.

### 📚 W3C Verifiable Credentials Data Model v2.0

The **Verifiable Credentials Data Model v2.0** defines verification as:

> *"The evaluation of whether a verifiable credential or verifiable presentation is an authentic and current statement of the issuer or presenter, respectively. This includes checking that the credential or presentation conforms to the specification, the securing mechanism is satisfied, and, if present, the status check succeeds. Verification of a credential does not imply evaluation of the truth of claims encoded in the credential."*[[1]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification)
> 

Key supporting definitions:

- **Verifiable credential** - *"A tamper-evident credential whose authorship can be cryptographically verified."*[[3]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-credential)
- **Verifiable presentation** - *"A tamper-evident presentation of information encoded in such a way that authorship of the data can be trusted after a process of cryptographic verification."*[[4]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-presentation)
- **Claim** - *"An assertion made about a subject."*[[2]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-claims)
- **Validation** - assurance that a claim satisfies a verifier’s business requirements for a particular use.[[5]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-validation)

Together, these definitions sharply separate:

- **Verification** - structural and cryptographic checks plus status.
- **Validation** - business and policy evaluation of claims after verification.

### 🔧 Profiles and securing mechanisms

Verification behavior is further shaped by:

- **Securing mechanisms** - such as Data Integrity proofs or JOSE / COSE profiles, which specify:
    - how proofs are constructed,
    - how verification material is referenced,
    - which cryptosuites and algorithms are allowed.
- **Profiles and extensions** - including status list formats, extended contexts, and credential schemas that add constraints on how verification should be performed in particular communities or ecosystems.

Standards and profiles map the abstract W3C definition into **specific algorithmic and interoperability requirements** that verifiers must implement.

---

# 🟨 Layer 3 - Technical Overview - How it Works

### Actors and artefacts

- **Issuer** - creates verifiable credentials and applies securing mechanisms.
- **Holder** - stores verifiable credentials and composes verifiable presentations.
- **Verifier** - receives VCs or VPs, runs the verification process, and (separately) applies validation and business logic.
- **Verifiable data registry** - provides verification material, schemas, status information, and trust anchors.[[7]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verifiable-data-registry)

The main technical artefacts are:

- **Verifiable credential (VC)** - carries claims, metadata, contexts, and proofs.
- **Verifiable presentation (VP)** - packages one or more VCs (or derived proofs) for a specific verifier.
- **Verification material** - keys and other data used to check securing mechanisms.[[8]](https://www.w3.org/TR/vc-data-model-2.0/#dfn-verification-material)
- **Status mechanisms** - structures that indicate current status (for example, active, revoked, suspended).

### Verification pipeline

A typical verification function for a VC or VP has these steps:

1. **Parsing and context resolution**
    - Parse the input JSON(-LD).
    - Ensure `@context` includes the required credentials context (for example, [`https://www.w3.org/ns/credentials/v2`](https://www.w3.org/ns/credentials/v2)).[[9]](https://www.w3.org/TR/vc-data-model-2.0/#contexts)
    - Resolve any additional contexts needed to interpret terms.
2. **Conformance checks**
    - Confirm the presence and types of required properties (for example, `type`, `issuer`, `credentialSubject` for VCs; `type`, `verifiableCredential` for VPs).[[10]](https://www.w3.org/TR/vc-data-model-2.0/#basic-concepts)
    - Verify that IDs, types, and structural relationships satisfy the **VC Data Model** and relevant profiles.
    - Reject non-conforming documents as **not verifiable** under the spec.
3. **Securing mechanism verification**
    - Identify the proof or signature mechanisms used:
        - Data Integrity proofs, JOSE / COSE proofs, SD-JWT, or others defined by profiles.
    - Fetch or resolve **verification material** (for example, public keys, verification methods) from controlled identifier documents or registries.
    - Verify:
        - that the secured payload matches the reconstructed canonical form of the credential or presentation,
        - that the cryptographic checks succeed, and
        - that any proof-specific constraints (for example, proof purpose, allowed algorithms, timestamps) are satisfied.
4. **Status checks (if present)**
    - Inspect the `status` or equivalent property (for example, bitstring status lists, registry references).
    - Query the referenced status list or service.
    - Confirm that the VC or VP is **not revoked or otherwise marked unusable**.
5. **Result assembly**
    - Aggregate all outcomes into a verification result object, for example:
        - `verified: true/false`,
        - failure reasons,
        - references to verification material and status sources.
    - Make this result available to the caller (for example, a higher-level validation function).
6. **Logging and evidence**
    - Record:
        - which credential or presentation was verified,
        - which keys and status records were used,
        - timestamps and outcomes.
    - These logs are important for **audit, dispute resolution, and regulatory evidence**.

### Text-described diagram

```
Diagram - Verification of a verifiable credential

Issuer      -> issues VC + proof ->   Holder
Holder      -> presents VC or VP ->   Verifier
Verifier    -> parse + context check
            -> conformance check (VC/VP structure)
            -> verify securing mechanism (proof/signature)
            -> check status (revocation / status list)
            -> output verification result (success/failure + reasons)
            -> pass result to validation / policy engine
```

In this diagram:

- Verification is the **structured set of technical checks** inside the verifier.
- The **validation / policy engine** is a distinct layer that makes business and legal decisions using the verification result plus local rules.

---

# 🔎 Continue Learning

- Read the **Verifiable Credentials Data Model v2.0** definitions for:
    - *verification*, *verifiable credential*, *verifiable presentation*, *claim*, and *validation*.[[11]](https://www.w3.org/TR/vc-data-model-2.0/)
- Examine how a specific implementation you care about:
    - represents verification results,
    - wires in status mechanisms,
    - and separates verification from validation.
- Map your **existing KYC, onboarding, or signing flows** to:
    - W3C-style verification (authenticity and currency), and
    - separate validation steps (risk, eligibility, regulatory checks).

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).