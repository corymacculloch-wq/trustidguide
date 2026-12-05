---
title: "W3C Verifiable Credentials Data Model v2.0"
section: "Learn"
draft: false
---

# W3C Verifiable Credentials Data Model v2.0

Document Type: Specification
Glossary Terms: Verifiable Credential (../../../Glossary/Terms/Verifiable%20Credential%20a60fd19129124414916a1eaf21c9ea48.md), Verifiable Presentation (../../../Glossary/Terms/Verifiable%20Presentation%207ebf18d0d460443ab7f936b074d8f4f9.md)
Issuing Body: W3C
Official URL: https://www.w3.org/TR/vc-data-model-2.0/
Reference Code: W3C Recommendation – Verifiable Credentials Data Model v2.0 (15 May 2025)
Status: In Force
eiDAS Measures: Technical Specifications

### W3C Verifiable Credentials Data Model v2.0

> A W3C Recommendation that defines the core data model for **verifiable credentials** and **verifiable presentations**, including roles (issuer, holder, verifier), core objects, and how credentials and presentations are secured, transported, and verified.
> 

#### What this document does

- Defines the **core data structures** for verifiable credentials, presentations, claims, subjects, and identifiers.
- Specifies how credentials and presentations become **"verifiable"** through cryptographic proofs (for example, VC Data Integrity, JOSE/COSE, SD-JWT).
- Describes the **roles and ecosystem** – issuer, holder, verifier, and verifiable data registry – and how information flows between them.
- Provides guidance on **privacy, selective disclosure, and unlinkability**, including support for zero-knowledge proofs.
- Establishes the conformance model for **credential documents**, **presentations**, and **issuer / verifier implementations**.

#### Why it matters for digital identity and trust

- Acts as the **reference data model** that many wallet and credential ecosystems (including eIDAS 2.0-aligned architectures) build on, even when local formats or profiles differ.
- Provides a common language for **credentials vs verifiable credentials vs presentations**, which is crucial when mapping legal terms (for example, electronic attestation of attributes) to technical artefacts.
- Embeds privacy considerations directly in the model, influencing how schemes design **data minimisation**, **selective disclosure**, and correlation controls.
- Underpins higher-level protocols (for example, OpenID for Verifiable Credentials) that define **how** credentials and presentations move between wallets and verifiers.

#### Key sections to focus on

- **Section 2 – Terminology**: Formal definitions of claim, credential, verifiable credential, verifiable presentation, holder, issuer, verifier, and verifiable data registry.
- **Section 3 – Core Data Model**: Introduces the graph-based model of claims, credentials, and presentations, and explains the difference between plain credentials/presentations and verifiable ones.
- **Section 4 – Basic Concepts**: Details the main properties of verifiable credentials and presentations (`@context`, `id`, `type`, `issuer`, `credentialSubject`, `validFrom`, `validUntil`, `status`, `credentialSchema`, `termsOfUse`, `evidence`, and securing mechanisms).
- **Section 8 – Privacy Considerations**: Discusses correlation risks, identifier design, selective disclosure, and unlinkable presentations.

<aside>
💡

**Commentary – How to read this for eIDAS 2.0 work**

- Linking legal roles to VC roles
    
    When working under eIDAS 2.0, treat **verifiable credentials** and **verifiable presentations** as the technical artefacts that can instantiate concepts like electronic attestations of attributes, while **issuers, holders, and verifiers** must be mapped onto regulated roles such as trust service providers, wallet providers, and relying parties.
    
</aside>