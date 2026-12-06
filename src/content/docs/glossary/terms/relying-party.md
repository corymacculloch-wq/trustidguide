---
title: "Relying Party"
description: "Relying Party is, in the context of eIDAS 2.0, a person or entity that relies upon electronic identification, electronic signatures, or other electronic identification means or trust services; more broadly, in federated identity systems it is an application or service that depends on an external identity provider to authenticate users and obtain identity claims."
section: "Glossary"
draft: true
---

# Relying Party

Short Definition: Relying Party is, in the context of eIDAS 2.0, a person or entity that relies upon electronic identification, electronic signatures, or other electronic identification means or trust services; more broadly, in federated identity systems it is an application or service that depends on an external identity provider to authenticate users and obtain identity claims.
Audience Level: Beginner → Intermediate
Category: Actors
Tags: Verifier, eIDAS 2.0
Status: Draft
Jurisdiction: Global
Last Reviewed: December 28, 2025
Slug: glossary-relying-party
Acronym: RP

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Relying Party](/glossary/terms/relying-party/) is a natural or legal person that relies upon electronic identification, the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) or other electronic identification means, or upon a [Trust Services](/glossary/terms/trust-services/) to provide access to a service or complete a transaction.

A [Relying Party](/glossary/terms/relying-party/) matters because it sits at the point where legal accountability, technical verification and user experience meet. It decides which data to request, which credentials to trust and how to enforce regulatory obligations such as Know Your Customer (KYC), Anti-Money Laundering (AML) and data minimization.

---

## 🔗 Closely Related Terms

- [Authentication](/glossary/terms/authentication/) - The process whose result the [Relying Party](/glossary/terms/relying-party/) evaluates to decide whether to grant access.
- [Issuer](/glossary/terms/issuer/) - The entity that issues the credential or trust instrument that the [Relying Party](/glossary/terms/relying-party/) relies on.
- [Trust Services](/glossary/terms/trust-services/) - Services such as signatures and seals whose outputs the [Relying Party](/glossary/terms/relying-party/) can rely on as legal evidence.
- Verifier - In the W3C Verifiable Credentials model, the technical component that performs cryptographic checks on behalf of the [Relying Party](/glossary/terms/relying-party/).

### 🔍 Difference in One Sentence

A [Relying Party](/glossary/terms/relying-party/) is the legal and business entity that decides to rely on identity or trust services for a transaction, while a Verifier is the technical endpoint that performs the cryptographic checks needed to support that reliance.

## ❌ Common Misunderstandings

### Misconception #1 - The Relying Party is always the same as the Verifier

**Misunderstanding:** The [Relying Party](/glossary/terms/relying-party/) is just the server that verifies signatures or credentials.

**Reality:** Under eIDAS 2.0, the [Relying Party](/glossary/terms/relying-party/) is a legal person (for example, a bank or public authority) that carries legal responsibility for relying on credentials. The Verifier may be a technical component operated by that entity or by a service provider, but liability still rests with the [Relying Party](/glossary/terms/relying-party/).

### Misconception #2 - Relying Parties can ask for any data they want

**Misunderstanding:** If a [Relying Party](/glossary/terms/relying-party/) integrates the EUDI Wallet, it can freely request any attributes the wallet can provide.

**Reality:** Under eIDAS 2.0 and data protection law, a [Relying Party](/glossary/terms/relying-party/) must register its intended use and declare which attributes it will request. It is legally barred from requesting data beyond that scope and must respect data minimization.

### Misconception #3 - The Wallet or Issuer is responsible for all fraud

**Misunderstanding:** If a credential turns out to be forged or misused, the issuing authority or the wallet provider is automatically responsible.

**Reality:** eIDAS 2.0 places an active duty on the [Relying Party](/glossary/terms/relying-party/) to authenticate and validate Person Identification Data (PID) and attributes. If it fails to perform required cryptographic checks or ignores revocation information, the [Relying Party](/glossary/terms/relying-party/) may bear the liability.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

In legal texts such as eIDAS 2.0, a [Relying Party](/glossary/terms/relying-party/) is a natural or legal person that relies upon electronic identification means, the EUDI Wallet or trust services to provide services. This definition emphasizes accountability, registration and compliance obligations.

### 🛠 Technical Meaning

In technical architectures, the term often overlaps with or is replaced by **Verifier**. Here the focus is on the endpoint that receives a Verifiable Presentation, validates signatures, checks revocation and decides whether to accept or reject the transaction.

### 💬 Common or Industry Use

In industry discussions, **Relying Party** can loosely mean any service that uses "Login with X", OpenID Connect or wallet-based logins. This informal use can blur the line between the legal actor, the underlying service and the specific verification component.

### 🧾 One Meaning or Several?

The safest approach is to treat [Relying Party](/glossary/terms/relying-party/) as a legal role that is always present, and Verifier as an implementation role that may be performed by the same or a different system.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

At a conceptual level, a [Relying Party](/glossary/terms/relying-party/) is the actor that chooses to trust a digital assertion about a person or entity and uses that assertion to grant or deny a service.

### Implementation-level meaning

At an implementation level, this role is realized through backend services that send presentation requests, receive proofs, validate cryptographic material and enforce business rules such as risk scoring and access control.

### Instance-level meaning

For a concrete deployment, an individual bank website, government portal or telecom onboarding flow acts as an instance of a [Relying Party](/glossary/terms/relying-party/), even if it reuses shared verification infrastructure.

## 🧑‍💼 Role-Based Meaning

### For legal and policy readers

A [Relying Party](/glossary/terms/relying-party/) is the entity that must register, define its purposes, justify its data requests and demonstrate that it has properly authenticated and validated credentials under eIDAS 2.0 and related laws. It is the focal point for supervisory oversight and liability.

### For technical and architecture readers

A [Relying Party](/glossary/terms/relying-party/) is the system that translates legal obligations into technical controls: which issuers are trusted, what assurance level is required, how to implement revocation checking, how to enforce selective disclosure and pseudonymity, and how to log evidence.

### Connecting the perspectives

Designing a [Relying Party](/glossary/terms/relying-party/) correctly means ensuring that legal requirements for registration, transparency and data minimization are enforced through technical mechanisms such as presentation definitions, trust lists and policy engines.

## 🎨 Analogy & Contrasts

### Analogy - The gatekeeper at the door

A [Relying Party](/glossary/terms/relying-party/) is like a gatekeeper at the entrance of a secure building. The gatekeeper asks to see an ID card, checks that it is genuine and decides whether to let the person in. The EUDI Wallet and trust services replace the physical ID card, but the gatekeeper role and the responsibility to check it properly remain.

### Paper vs digital

On paper, a bank clerk or official visually inspects ID documents, compares photos and signatures and manually interprets rules. In a digital wallet and credential ecosystem, the [Relying Party](/glossary/terms/relying-party/) performs the same function through cryptographic checks, trust lists and automated decision logic - but the legal obligation to verify and to request only necessary data is clearer and more enforceable.

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Relying Party](/glossary/terms/relying-party/) is a natural or legal person that relies upon electronic identification, the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) or other electronic identification means, or upon a [Trust Services](/glossary/terms/trust-services/). This is the entity that requests identity data or trust services in order to provide access to a service or complete a transaction.

More broadly, in federated identity systems such as Security Assertion Markup Language (SAML), OAuth 2.0 and OpenID Connect, a [Relying Party](/glossary/terms/relying-party/) is an application or service that depends on an external Identity Provider to authenticate users and obtain identity claims. The [Relying Party](/glossary/terms/relying-party/) trusts the Identity Provider's assertions about a user's identity without directly managing credentials itself.

The [Relying Party](/glossary/terms/relying-party/) acts as the demand side of the digital identity ecosystem. When a user attempts to log in, prove their age or authenticate their credentials, it is the [Relying Party](/glossary/terms/relying-party/) that initiates the request, evaluates the response and decides whether to grant access.

## 🧠 Memory Hook

The gatekeeper who asks "Show me your ID" — and is legally responsible for checking it properly.

## 💬 Super Simple Version

The website, app or service that asks you to prove who you are or share information before letting you in.

## ⭐ Why This Matters

- [Relying Party](/glossary/terms/relying-party/) are the front line of digital trust - they decide what data is needed and whether you gain access.
- Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), they must register, limit data requests and validate credentials cryptographically - shifting legal liability onto them.
- Understanding the [Relying Party](/glossary/terms/relying-party/) role helps users know who is asking for their data, why, and what protections exist against misuse.

---

# 🟥 Layer 2 — Legal & Standards References

### **Definition of relying party**

**Article 3 (6)**

**Definition of relying party**

‘relying party’ means a natural or legal person that relies upon electronic identification, European Digital Identity Wallets or other electronic identification means, or upon a trust service;

<aside>
💡

**Commentary**

- Broad scope of the relying party
    
    The definition is intentionally broad to encompass any entity that uses electronic identification or [Trust Services](/glossary/terms/trust-services/) to facilitate a transaction.
    
    - **Public sector bodies:** Government agencies requiring identity for tax filing, university enrollment or social security.
    - **Private sector entities:** Banks, telecom providers, utilities and large e-commerce platforms.
    - **Mandatory acceptance:** Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), certain [Relying Party](/glossary/terms/relying-party/) such as banks and public bodies are, or will be, obligated to accept the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) as a valid form of identification.
- The legal duty - registration and transparency
    
    The most significant change in [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) is the formalization of [Relying Party](/glossary/terms/relying-party/) responsibilities.
    
    - **Mandatory registration:** Any [Relying Party](/glossary/terms/relying-party/) intending to use the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) for digital interactions must register in the Member State where it is established.
    - **Data minimization (the purpose rule):** Upon registration, a [Relying Party](/glossary/terms/relying-party/) must declare its intended use and the specific data (attributes) it will request. It is legally barred from requesting data outside this declared scope.
    - **Authentication of the [Relying Party](/glossary/terms/relying-party/):** The relationship is now reciprocal. The [Wallet](/glossary/terms/wallet/) must be able to authenticate the [Relying Party](/glossary/terms/relying-party/), ensuring the user is not sharing private data with a malicious or unregistered actor. See The Burden of Cryptographic Verification.
- Relying party vs verifier - role ambiguity
    
    In technical frameworks such as the W3C Verifiable Credentials model, the [Relying Party](/glossary/terms/relying-party/) is often called the **Verifier**.
    
    - **Legal relying party:** The legal person (for example, "XYZ Bank") responsible for the service and compliance.
    - **Technical verifier:** The software endpoint that cryptographically checks the digital signature of the identity data.
    - **Liability:** Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the [Relying Party](/glossary/terms/relying-party/) carries the ultimate legal responsibility for the authentication and validation of the data it receives.
- Strategic value to the business
    
    For the [Relying Party](/glossary/terms/relying-party/), relying on an eIDAS-compliant service offers significant legal protections.
    
    - **KYC and AML compliance:** Using a notified electronic identification means or a qualified trust service provides a high degree of legal certainty for Know Your Customer and Anti-Money Laundering requirements.
    - **Mutual recognition:** A bank in France must accept a Dutch citizen's electronic identification if it is part of a notified scheme, eliminating the need for the French bank to build its own Dutch identity verification logic.
</aside>

### Obligation of relying parties

[**Article 5b (2)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Registration of relying party**

Where a relying party intends to rely upon European Digital Identity Wallets for the provision of public or private services by means of digital interaction, the relying party shall register in the Member State where it is established.

<aside>
💡

**Commentary**

- The mandatory registration requirement
    
    The phrase "shall register" transforms what was once a technical choice into a pre-condition for market participation.
    
    - **End of anonymity for service providers:** Under the previous eIDAS 1.0 regime, relying parties were largely invisible to the regulator until a dispute arose. Article 5b(1) mandates that any relying party - whether a bank, a telecom or a government portal - must announce its presence and intent to the State before interacting with a user's wallet.
    - **Establishment-based jurisdiction:** By requiring registration in the Member State where it is established, the law follows the country of origin principle familiar in European Union internal market law. This ensures that every relying party has a clear supervisory authority responsible for its conduct.
- Scope - digital interaction for public and private services
    
    The scope of this article is intentionally broad, covering almost the entire digital economy.
    
    - **Public and private parity:** The law explicitly removes any distinction between a government department and a private corporation regarding registration obligations. If an entity relies on the wallet, it is a regulated actor regardless of its sector.
    - **The digital interaction threshold:** Registration is triggered by the intent to provide services via digital interaction. This includes traditional web logins and proximity-based interactions such as near-field communication (NFC) or quick response (QR) codes where a digital handshake occurs between the wallet and the relying party's terminal.
- The gatekeeper function and user safety
    
    From a rights-protection perspective, Article 5b(1) is the mechanism that enables transparency and enforcement.
    
    - **Prevention of unauthorized data harvesting:** Registration is the prerequisite for obtaining the technical access certificates defined in standards such as ETSI TS 119 475. Without these certificates, the wallet can identify the relying party as unregistered or untrusted and alert the user to a potential phishing or unauthorized data harvesting attempt.
    - **Enabling the common dashboard:** For a user to exercise the right to report a suspicious request or request data erasure under Article 17 of the General Data Protection Regulation (GDPR), the relying party must exist in a machine-readable register. Article 5b(1) provides the data backbone for the wallet's common dashboard, allowing users to see which registered entities they have shared data with.
</aside>

[**Article 5b (3)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Amount of data requested**

Relying parties shall not request users to provide any data other than that indicated pursuant to paragraph 2, point (c).

[**Article 5b (8)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Amount of data requested**

Where relying parties intend to rely upon European Digital Identity Wallets, they shall identify themselves to the user.

[**Article 5b (9)**](/learn/legal-sources/primary-sources/eidas-2-0/)

**Responsible for authentication and validation of PID**

Relying parties shall be responsible for carrying out the procedure for authenticating and validating person identification data and electronic attestation of attributes requested from European Digital Identity Wallets. Relying parties shall not refuse the use of pseudonyms, where the identification of the user is not required by Union or national law.

<aside>
💡

**Commentary**

- The burden of cryptographic verification
    
    The first sentence of the provision shifts the legal risk of validation squarely onto the relying party.
    
    - **Active duty of care:** In traditional systems, a service provider might rely on a "Login with Provider" button where the platform handles the truth of the identity. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the [Relying Party](/glossary/terms/relying-party/) is legally responsible for carrying out the procedure for authenticating and validating the data.
    - **Technological competence:** This implies that the [Relying Party](/glossary/terms/relying-party/) must have the technical infrastructure to verify digital signatures against the European List of Trusted Lists (LOTL). If a [Relying Party](/glossary/terms/relying-party/) accepts a forged credential because it failed to perform the cryptographic check, it cannot claim the issuer is at fault.
    - **Anti-fraud responsibility:** By making validation a mandatory responsibility, the law ensures that the security of the ecosystem is not weakened by implementations that accept data without verifying its provenance.
- The mandate for pseudonymity - privacy by default
    
    The second sentence represents a significant shift in European digital rights: "Relying parties shall not refuse the use of pseudonyms, where the identification of the user is not required by Union or national law".
    
    - **Reversing the identification norm:** Historically, online services have demanded real-name policies as a default. This provision flips that norm. Unless there is a specific law such as AML or KYC regulations requiring a legal name, the relying party is legally prohibited from forcing a user to reveal their true identity.
    - **Selective disclosure:** This supports the principle of data minimization. For example, if a user is accessing a public forum or a streaming service, the service may need to know the user is a unique human or over 18, but it does not need the user's legal name. The relying party must accept a cryptographically bound pseudonym provided by the wallet.
    - **Check on corporate power:** This prevents private sector gatekeepers from using the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/) as a tool for universal tracking and profiling.
</aside>

<aside>
📖

- [Reference Standards](/learn/reference-standards/reference-standards/reference-standards/)
    
    Further implementing acts will set out reference standards and, where necessary, specifications and procedures for the requirements referred to in this paragraph.
    
</aside>

## 📜 Other Laws

### National administrative, evidence and sectoral law

**Commentary**

[Relying Party](/glossary/terms/relying-party/) remain subject to sector-specific obligations such as AML and licensing even when using eIDAS-compliant identity or trust services.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition.  

---

# 🟨 Layer 3 — Technical Overview - How it Works

This layer describes how a [Relying Party](/glossary/terms/relying-party/) operates in a modern decentralized identity ecosystem such as the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/). The operation is a high-stakes cryptographic handshake involving three primary phases - request generation, proof reception and trust validation.

## The verification process

### Phase 1 - Request generation (presentation definition)

The [Relying Party](/glossary/terms/relying-party/) constructs a structured request specifying exactly which attributes it needs. Rather than asking generically for "ID", it sends a machine-readable request using standards such as the Decentralized Identity Foundation (DIF) Presentation Exchange format.

The request includes:

- Required attributes such as "age_over_18", "legal_name" or "address".
- Acceptable credential types and issuers.
- Required assurance levels such as high under eIDAS.
- Purpose of data collection for data protection compliance.

### Phase 2 - Proof reception

The user's [Wallet](/glossary/terms/wallet/) receives the request, prompts the user for consent and constructs a Verifiable Presentation containing only the requested attributes. This presentation is cryptographically signed by the wallet to prove authenticity and prevent tampering.

### Phase 3 - The verification pipeline

Once the [Relying Party](/glossary/terms/relying-party/) receives the presentation, its backend executes a validation pipeline:

- **Signature verification** - verify the cryptographic signature on the presentation using the wallet's public key.
- **Issuer trust check** - verify that the credential was issued by a trusted authority listed in the European List of Trusted Lists (LOTL).
- **Revocation check** - query revocation registries to ensure the credential has not been revoked or suspended.
- **Validity period check** - confirm the credential is within its validity period.
- **Attribute schema validation** - verify that the received attributes conform to the expected schema and data types.
- **Replay attack prevention** - check nonces and timestamps to prevent reuse of old presentations.

### Phase 4 - Session establishment

If all validation checks pass, the [Relying Party](/glossary/terms/relying-party/) maps the verified attributes to a local user account or creates a new session. The relying party typically issues its own session cookie or access token for subsequent interactions with the internal application.

## Example architecture or flow

### Diagram - actor roles and verification flow

```
User with EUDI Wallet (holder)
       ↓ initiates login
Legal actor - Relying Party (for example, online bank)
       ↓ operates
Technical actor - verifier endpoint
       ↓ sends presentation request
User's wallet
       ↓ user consents and presents credentials
Verifier endpoint
       ↓ validates against
Trust anchor registry (LOTL)
       ↓ checks revocation via
Credential status list
       ↓ upon success
Session token issued to user
```

### Simple example - age verification for a streaming service

A user wants to watch age-restricted content on a streaming platform. The platform, acting as a [Relying Party](/glossary/terms/relying-party/), sends a request to the wallet asking only for proof that the user is over 18. The wallet shows the request and the user approves. The wallet sends back a cryptographically signed attestation stating "age_over_18: true" without revealing the actual birthdate or name. The streaming service verifies the signature, checks that the attestation came from a trusted government issuer and grants access.

### Advanced example - cross-border banking KYC

A German citizen applies for a mortgage with a Spanish bank. Under eIDAS 2.0, the Spanish bank, acting as [Relying Party](/glossary/terms/relying-party/), requests the customer's German electronic identification credentials via the [European Digital Identity (EUDI) Wallet](/glossary/terms/european-digital-identity-eudi-wallet/). The request specifies a high assurance level and requires legal name, date of birth, address and tax identification number. The wallet authenticates the user using biometrics, then constructs a presentation containing only those attributes, signed with the wallet's key. The bank's verification system checks the presentation signature, verifies that the German government is listed as a qualified issuer in the European List of Trusted Lists, confirms that the credential has not been revoked and that it meets the required assurance level. Upon successful verification, the bank creates the customer's profile and proceeds with the mortgage application.

---

# 🔎 Continue Learning

[Trust Services](/glossary/terms/trust-services/)

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).