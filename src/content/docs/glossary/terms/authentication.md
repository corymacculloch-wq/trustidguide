---
title: "Authentication"
description: "Authentication is the process of proving that a subject is the same person or entity who was previously identified, or of proving the integrity or origin of data in electronic form."
section: "Glossary"
draft: true
---

# Authentication

Short Definition: Authentication is the process of proving that a subject is the same person or entity who was previously identified, or of proving the integrity or origin of data in electronic form.
Audience Level: Beginner → Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Access Control, Authentication, Credential, Cryptography, FIDO, Identity, Verifier, Wallet, eIDAS 2.0
Status: Draft
Jurisdiction: Global
Last Reviewed: December 5, 2025
Next Review: June 1, 2026
Slug: glossary-authentication

# 📘 Quick Overview

[Authentication](/glossary/terms/authentication/) is the process that enables verification that a person or system is the same entity previously identified or registered, typically by validating control over authentication factors or electronic identification means. Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the term also refers to the process that enables the confirmation of the origin and integrity of data in electronic form.

---

## 🔗 Closely Related Terms

The terms below are commonly confused with [Authentication](/glossary/terms/authentication/). Each plays a related but distinct role in digital identity and trust services.

### Identification

[Identification](/glossary/terms/identification/) establishes who an entity is through identity proofing and registration, while [Authentication](/glossary/terms/authentication/) later proves continued control over something bound to that established identity.

### Validation

[Validation](/glossary/terms/validation/) is a normative assessment against eIDAS requirements to determine whether data in electronic form (for example, an electronic signature) are valid under the Regulation, whereas [Authentication](/glossary/terms/authentication/) is a fact-establishing process that confirms identity, origin, or integrity.

### Verification

Verification refers to technical checking operations (such as cryptographic signature verification or certificate status checks). It is a building block used inside [Authentication](/glossary/terms/authentication/) and [Validation](/glossary/terms/validation/), but does not by itself have the same legal status.

### Authorization

Authorization determines what an authenticated entity is permitted to do (roles, permissions, entitlements) after [Authentication](/glossary/terms/authentication/) has succeeded. [Authentication](/glossary/terms/authentication/) answers "who is this subject?"; authorization answers "what is this subject allowed to do?".

### Electronic Signature

Electronic signatures (for example, [Qualified Electronic Signature (QES)](/glossary/terms/qualified-electronic-signature-qes/) or [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/)) rely on [Authentication](/glossary/terms/authentication/) mechanisms but serve a different legal function - they create a persistently verifiable record of intent and attribution for a specific act or document, whereas [Authentication](/glossary/terms/authentication/) focuses on proving control in a particular session or interaction.

### Verifier

The [Verifier](/glossary/terms/verifier/) is the technical role that performs checks over authentication evidence (for example, cryptographic proofs, credentials, or assertions). [Authentication](/glossary/terms/authentication/) describes the process; the verifier is the actor that executes that process.

## ❌ Common Misunderstandings

### Misconception #1 - Authentication Creates Identity

**Misunderstanding:** Authentication establishes a person's identity from scratch.

**Reality:** Authentication only proves control over authentication material previously bound to an identity during identification or registration.

### Misconception #2 - Authentication and Authorization Are the Same

**Misunderstanding:** Successfully authenticating automatically grants access to resources.

**Reality:** Authentication proves who you are; authorization determines what you can do. They are separate processes.

### Misconception #3 - Biometric Authentication Is Always More Secure

**Misunderstanding:** Using biometrics guarantees high assurance authentication.

**Reality:** Biometrics typically unlock a possession factor locally and must be combined with other factors and meet technical standards to achieve high assurance levels.

### Misconception #4 - Authentication Is the Same as Electronic Signature

**Misunderstanding:** Authenticating to a system is equivalent to creating a legally binding signature.

**Reality:** Authentication proves control now for session access, while electronic signatures prove intent then for legal attribution and are persistently verifiable.

## 🧩 Multiple Meanings

The term has distinct legal and technical meanings, which must be distinguished.

### 🏛 Legal Meaning

[Authentication](/glossary/terms/authentication/) is the legally relevant process by which a relying party verifies that an entity presenting electronic identification means or credentials is the same entity previously identified under an electronic identification scheme.

### 🛠 Technical Meaning

[Authentication](/glossary/terms/authentication/) is a protocol-driven verification process that validates possession, control, or knowledge of authentication factors (for example, cryptographic keys, biometrics, passwords).

### 💬 Common / Industry Use

Often used loosely to mean "logging in" or "signing in" without distinguishing it from identification or authorization.

### 🧾 One Meaning or Several?

For this term, there is one core concept expressed differently in legal and technical language - legally, it confirms continuity of identity or data origin and integrity; technically, it verifies control over authentication material bound to that identity or data.

## 🧭 Multi-Level Abstraction

The term exists at multiple abstraction layers.

### Concept-level meaning

A gatekeeping function ensuring continuity between an identified entity and a current interaction.

### Implementation-level meaning

A challenge-response process that verifies live control over authentication material previously bound to an identifier, producing a time-bound assurance result.

### Instance-level meaning

A single login or verification event for a specific user session.

## 🧑‍💼 Role-Based Meaning

Authentication involves different actors depending on perspective.

### 🏛 Legal actor / regulatory role

- Relying Party - Determines whether authentication is sufficient for access or reliance.
- EU Member State - Defines authentication requirements within an identification scheme.

### 🛠 Technical actor / protocol role

- Verifier / Authentication Server - Executes authentication checks.
- Authenticator - The device or method used by the user (for example, key, wallet, biometric).

### 🌐 Ecosystem actor

- Banks and financial institutions
- Government service portals
- Online platforms and applications

## 🎨 Analogy & Contrasts

[Identification](/glossary/terms/identification/) is like introducing yourself at a club entrance and receiving a wristband. [Authentication](/glossary/terms/authentication/) is showing that same wristband to the bouncer each time you re-enter to prove you're the same person who was already identified and admitted.

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the term also covers confirming the origin and integrity of data in electronic form - like verifying a sealed envelope has not been tampered with and actually came from the claimed sender.

---

# 🟦 Layer 1 - Meaning & Explanation

[Authentication](/glossary/terms/authentication/) is the process that follows [Identification](/glossary/terms/identification/) and describes the process that enables verification that a person or system is the same entity previously identified or registered, typically by validating control over authentication factors or electronic identification means. [Authentication](/glossary/terms/authentication/) does not need to reveal any [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/).

Strong [Authentication](/glossary/terms/authentication/) reduces fraud and impersonation risks.

## 🧠 Memory Hook

[Authentication](/glossary/terms/authentication/) = **"Prove you are still you"** by showing you control the key, code, device, or credential linked to your identity.

## 💬 Super Simple Version

[Authentication](/glossary/terms/authentication/) is proving you're the same person who registered earlier, usually by entering a password, using your phone, or providing a fingerprint.

## ⭐ Why This Matters

- Prevents unauthorized access to systems, accounts, and sensitive data
- Enables legally binding digital signatures and transactions under eIDAS 2.0
- Provides the foundation for trust in digital identity systems and online services
- Supports different assurance levels (Low, Substantial, High) based on authentication strength

---

# 🟥 Layer 2 — Legal & Standards References

This layer explains the legal meaning, regulatory context, and standards definitions, not technical workings.

## 📜 eIDAS / eIDAS 2.0

### **Definition of authentication**

**Article 3(5)**

**Definition of authentication**

‘authentication’ means an electronic process that enables the confirmation of the electronic identification of a natural or legal person or the confirmation of the origin and integrity of data in electronic form;

<aside>
💡

**Commentary**

- The definition and its significance
    
    Authentication is an electronic process that enables the confirmation of electronic identification (which itself is another electronic process). In this way, the [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) definition is consistent with the colloquial understanding of authentication being a step that occurs following initial identification and attribute attestation.
    
    Under [**Article 5b(9)**](/learn/legal-sources/primary-sources/eidas-2-0/), the Relying Party is responsible for carrying out the procedure for authenticating and validating Person Identification Data (PID) and electronic attestation of attributes requested from European Digital Identity Wallets.
    
- The binary nature of authentication
    
    The definition is unique because it encompasses two distinct legal functions within a single electronic process:
    
    - Identity confirmation - The first part refers to confirming the electronic identification of a person. This is the process of proving that the person currently interacting with a service is the same person previously identified and uniquely represented by the PID.
    - Data integrity and origin - The second part refers to confirming the origin and integrity of data. This is the legal basis for electronic signatures and seals. It ensures that a document or attestation has not been altered (integrity) and that it truly came from the claimed source (origin).
- The enabler of high assurance
    
    The definition is the prerequisite for the Levels of Assurance (LoA) – Low, Substantial, and High – that dictate how much trust a Relying Party can place in a digital interaction.
    
    - Security requirements - For a process to enable confirmation, it must meet the technical security standards defined by eIDAS 2.0 and relevant implementing acts.
    - Mutual recognition - Because authentication is a defined legal term, Member States are required to recognize the authentication processes of other states, provided they meet the notified assurance levels.
</aside>

<aside>
💡

**Commentary - Authentication vs verification vs validation**

- Authentication - a defined process of identity, origin, and integrity confirmation
    - Authentication is an expressly defined legal term in eIDAS (Article 3(5)). It refers to an electronic process that enables confirmation of either:
        - the electronic identification of a natural or legal person, or
        - the origin and integrity of data in electronic form.
    - Legally, authentication answers the question - can we be confident who is behind this electronic act, or where this data comes from, and that it has not been altered? Authentication is therefore fact-establishing. It produces electronic assurance about identity or data, but it does not assess whether that assurance meets any particular regulatory threshold or legal standard beyond the fact of confirmation itself.
    - Authentication is used across multiple eIDAS contexts, including electronic identification schemes, electronic signatures and seals, and website authentication.
- Verification - a technical activity without autonomous legal status
    - Verification is not defined as a standalone legal concept in eIDAS, but it is used descriptively throughout the Regulation. It refers to technical or factual checking operations, such as cryptographically checking a signature, confirming certificate status, or testing data integrity.
    - Legally, verification is instrumental. It is a means by which authentication and validation are carried out, but it has no independent legal effect. Verification produces technical results, not legal conclusions. Courts and relying parties do not ask whether something has merely been verified, but whether it has been authenticated or validated under the Regulation.
    - In doctrinal terms, verification is subordinate to both authentication and validation.
- Validation - a defined, legally normative assessment
    - Validation is also an expressly defined term (Article 3(40)). It is the process of verifying and confirming that data in electronic form are valid in accordance with this Regulation.
    - The decisive feature here is the reference to compliance with eIDAS itself. Validation incorporates authentication and verification steps but goes further. It assesses whether all legally relevant conditions such as certificate validity, Trust Service Provider status, and integrity requirements are met so that the data can benefit from the Regulation’s legal effects.
    - Validation is therefore law-facing and consequence-producing. It is the process that determines whether an electronic signature, seal, or related data should enjoy evidential presumptions or equivalence to handwritten signatures.
- Conclusion
    - Under eIDAS, the law carefully distinguishes between technical correctness, factual trust, and legal recognition. Verification addresses technical correctness, authentication establishes factual trust in identity or data, and validation translates those technical and factual elements into legal certainty by measuring them against the Regulation’s standards. This structured differentiation is essential to eIDAS’s role in harmonising electronic trust across the EU internal market.
    - Seen together, the concepts form a layered structure:
        - Verification - technical checks (no legal status on their own).
        - Authentication - confirmation of identity, origin, or integrity (fact-establishing process).
        - Validation - normative assessment against eIDAS requirements (legally decisive process).
    - Each layer builds on the previous one, but only validation directly triggers the legal effects harmonised by eIDAS.
</aside>

## 📜 Other Laws

At present, this entry focuses on the definition of authentication under eIDAS 2.0. Additional references to other legal frameworks (for example, national eID laws, sectoral regulations, or GDPR) can be added where those frameworks provide specific definitions or conditions for authentication.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- **ISO/IEC 29115** — Authentication assurance framework
- **NIST SP 800-63** — Digital identity guidelines
- **FIDO2 / WebAuthn** — Strong, phishing-resistant authentication
- **OpenID Connect** — Federated authentication protocols

Technical standards define how authentication is performed; eIDAS defines when authentication is legally sufficient.

---

# 🟨 Layer 3 — Technical Overview - How it Works

[Authentication](/glossary/terms/authentication/) is not a single action, but a structured verification process that proves control over an identifier, credential, or secret at a specific moment in time.

## 🔧 Example architecture

```
Diagram - High-level authentication flow

```

User

↓ presents authentication factor

Authentication service / verifier

↓ validates factor and assurance level

Authenticated session

↓ relied upon by

Relying party

```

```

This high-level flow illustrates how authentication evidence is collected and evaluated before a relying party makes an access or transaction decision.

### Diagram - Party and interaction flow

```
Person
  ↓ provides evidence
Identity provider / scheme
  ↓ validates and issues identifiers
Electronic identity
  ↓ used by
Relying party (online service)
```

### Diagram - Issuer-holder-verifier pattern

```
Diagram - Issuer-holder-verifier

Issuer ──issues──► Credential ──held by──► Holder ──presents──► Verifier
```

### Diagram - Authentication data as subset of credential

```
Diagram - Authentication data subset

┌──────────────────────────────┐
│          Credential          │
│   ┌────────────────────────┐ │
│   │   Authentication data  │ │
│   └────────────────────────┘ │
└──────────────────────────────┘
```

### Diagram - Access control hierarchy

```
Diagram - Access control hierarchy

Access control
  ├── Authentication
  ├── Authorization
  └── Accounting / auditing
```

### Diagram - Legal and technical actor roles

```
Diagram - Actor roles

Legal actor - Relying party
       ▲
       │ interacts
       ▼
Technical actor - Verifier endpoint
       ▲
       │ receives presentation from
       ▼
Holder (wallet user)
```

## 📖 Examples and stories

**Simple example - consumer login**

A user registers for an online banking service by providing identity documents and setting up a password and a mobile authenticator app. Later, when the user logs in, the bank asks for the password and a one-time code from the app. By successfully entering both, the user proves control over the knowledge and possession factors that were bound to the account. The bank treats this as successful authentication and grants access to the account dashboard.

**Advanced example - wallet-based authentication under eIDAS 2.0**

A European Digital Identity Wallet holds credentials bound to a specific holder and associated Person Identification Data. When the holder accesses a government service, the service (as relying party) sends an authentication request to the wallet. The wallet prompts the holder to unlock it using a biometric factor, then generates a cryptographic response based on keys and credentials previously bound to that holder. The verifier validates the cryptographic proof, issuer trust, and assurance level. If all checks pass, the relying party accepts the authentication result without necessarily receiving full identity attributes, relying instead on high-assurance confirmation of control.

---

# 🔎 Continue Learning

The following related terms are useful follow-ups:

- [Identification](/glossary/terms/identification/) - Establishes who the subject is before authentication.
- [Validation](/glossary/terms/validation/) - Normative legal assessment of whether data in electronic form meet eIDAS requirements.
- [Verifier](/glossary/terms/verifier/) - The technical role that performs authentication checks and evaluates evidence.
- [Credential](/glossary/terms/credential/) - Data structure or token used as the basis for authentication.
- [Wallet](/glossary/terms/wallet/) - A holder-controlled environment that stores credentials and performs high-assurance authentication operations.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).