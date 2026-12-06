---
title: "Holder Binding"
description: "Holder Binding is a combination of legal, identity-proofing, and cryptographic mechanisms that ensures a digital Credential is bound to a specific subject and can only be used by that subject through their wallet and associated cryptographic keys."
section: "Glossary"
draft: true
---

# Holder Binding

Short Definition: Holder Binding is a combination of legal, identity-proofing, and cryptographic mechanisms that ensures a digital [Credential](/glossary/terms/credential/) is bound to a specific subject and can only be used by that subject through their wallet and associated cryptographic keys.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Cryptography, Verifiable Credential, Wallet Security
Status: Draft
Jurisdiction: Global
Last Reviewed: December 6, 2025
Next Review: June 1, 2026
Slug: glossary-holder-binding

# 📘 Quick Overview

Holder Binding is the combination of legal assurance, identity proofing, and cryptographic controls that makes sure a digital [Credential](/glossary/terms/credential/) can only be used by its rightful holder through their [Wallet](/glossary/terms/wallet/) and keys.

---

## 🔗 Closely Related Terms

- [Holder](/glossary/terms/holder/) - The person or entity controlling a [Wallet](/glossary/terms/wallet/). Holder Binding adds assurance that only this actor can use the credential.
- **Proof of Possession - PoP** - The cryptographic proof the holder sends to a verifier. PoP is the action, while Holder Binding is the property that the action demonstrates.
- [Credential](/glossary/terms/credential/) - Signed data containing [Attribute](/glossary/terms/attribute/)s. Holder Binding ties this credential to a specific person and their keys.
- [Authentication](/glossary/terms/authentication/) - Process that checks who is using a service. By itself it does not guarantee that the person is the lawful holder of a particular credential.
- [Wallet](/glossary/terms/wallet/) - Software and hardware that protect the holder keys. Holder Binding relies on the wallet to enforce secure key control.

### 🔍 Difference in One Sentence

Holder Binding proves that the person presenting a credential is the lawful holder using their own keys, while identity binding focuses on who the credential is about and device binding focuses on which device runs the wallet.

## ❌ Common Misunderstandings

### Misconception #1 - Same as identity proofing

**Misunderstanding** Holder Binding is only about how carefully the issuer checks identity.

**Reality** Identity proofing links attributes to a person at issuance, while Holder Binding ensures only that same person can later use the credential in practice.

### Misconception #2 - Proof of Possession is enough on its own

**Misunderstanding** Any PoP signature proves Holder Binding.

**Reality** PoP is necessary but not sufficient. Holder Binding also depends on correct legal identity binding and secure wallet and device controls that prevent key theft or sharing.

### Misconception #3 - Defined word for word in eIDAS 2.0

**Misunderstanding** Holder Binding is a formal term with its own definition in eIDAS 2.0.

**Reality** eIDAS 2.0 requires the outcome that only the lawful holder can use wallet credentials, but it does not define the phrase Holder Binding directly.

### Misconception #4 - Only a technical security feature

**Misunderstanding** Holder Binding is just a cryptographic feature of wallets.

**Reality** Holder Binding spans legal, procedural, and technical layers, combining identity proofing, user authentication, device integrity, and key control.

### Misconception #5 - The same as device binding

**Misunderstanding** Binding a wallet to a single device is the full story.

**Reality** Device binding helps, but Holder Binding focuses on the lawful person. A person may use more than one device while still remaining the sole lawful holder.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under eIDAS 2.0, Holder Binding is not defined as a standalone term, but the concept appears across rules on wallets and identity assurance. In practice it means that a credential issued to a natural person can only be lawfully used by that same person.

Relevant obligations include provisions on

- unique correspondence between PID and the natural person,
- identity assurance and enrolment,
- wallet security that limits use to the lawful holder,
- liability of issuers, wallet providers, and relying parties.

In short, Holder Binding at the legal layer is a requirement that credentials and attributes be used only by the correct person who passed identity checks, not by a different user who gained access to the data.

### 🛠 Technical Meaning

Technically, Holder Binding is the property that only someone controlling specific cryptographic keys can generate valid presentations for a credential.

Typical design patterns include

- each credential references a public key under holder control,
- the wallet protects the matching private key in secure hardware or a trusted execution environment,
- every presentation includes a PoP signature over a verifier challenge,
- protocol flows prevent key export, replay, and cloning.

Standards that support this include W3C Verifiable Credentials, OpenID for Verifiable Credentials, ISO mobile driving licence profiles, and ETSI wallet security and identity assurance norms.

### 💬 Common / Industry Use

In day to day language, Holder Binding often means that the wallet proves the person presenting a credential is the real owner. The term is sometimes used as a loose synonym for PoP or wallet binding, even though strict Holder Binding also includes identity binding and legal obligations.

### 🧾 One Meaning or Several?

For this term, there is one core concept that runs through legal, technical, and industry usage. All focus on ensuring that only the rightful holder can make a credential work, even though law, standards, and implementations describe different parts of that assurance.

## 🧭 Multi-Level Abstraction

## **Concept-level meaning**

At the level of concepts and trust frameworks, Holder Binding is a multi layer assurance that a credential is tied to a specific person so that no one else can use it successfully.

## **Implementation-level meaning**

At implementation level, Holder Binding covers how wallets, keys, devices, and protocols enforce that only the holder can trigger a valid presentation. This includes key storage, PoP signatures, secure user authentication, and defence against malware and cloning.

## **Instance-level meaning**

At instance level, Holder Binding looks like a real person unlocking a specific wallet instance on their phone, using a biometric or PIN, and generating a PoP proof for a verifier using a private key that never leaves the secure hardware on that phone.

## 🧑‍💼 Role-Based Meaning

## **Legal actor - regulatory role**

- **Issuer** makes sure that the credential and PID are issued to the correct natural person through robust identity proofing.
- **Wallet provider** ensures only the lawful holder can use stored credentials, by enforcing strong authentication and secure key management.
- **Relying party** depends on Holder Binding when accepting credentials for regulatory duties such as AML and KYC.

## **Technical actor - protocol role**

- **Holder** controls the private keys used to sign PoP challenges.
- **Verifier** checks that presentations are signed with keys that match the credential and applies policy based on that result.

## **Ecosystem actor**

- **Banks, government portals, and service providers** rely on Holder Binding to trust that the person interacting with their service is the same person that the credential describes.

## 🎨 Analogy & Contrasts

Holder Binding is like a passport that only opens when it reads the correct fingerprint. The printed data on the passport shows who it belongs to, while the fingerprint reader ensures only that person can present it at the border.

Compared with related ideas

- Identity binding links attributes to a person at enrolment.
- Device binding links a wallet to one or more devices.
- Holder Binding links the power to use a credential to the lawful holder who controls the keys.

---

# 🟦 Layer 1 - Meaning & Explanation

Holder Binding brings together legal identity checks and technical key control so that only the rightful holder can use a digital credential. It closes the gap between who a credential is about and who can actually present it. Without Holder Binding, copied or stolen credentials could be used by someone else, even if the original identity proofing was strong.

## 🧠 Memory Hook

**Identity gives the name, Holder Binding gives the key.**

## 💬 Super Simple Version

Only the rightful owner of a credential can use it, because only that person has the keys that make the credential work.

## ⭐ Why This Matters

- Protects against impersonation when credentials are copied, leaked, or stolen
- Supports high assurance authentication in wallet based identity systems
- Helps issuers, wallet providers, and relying parties meet eIDAS 2.0 and similar regulatory obligations

---

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS - eIDAS 2.0

Holder Binding is not a defined term in eIDAS 2.0, but the regulation requires the same outcome through several obligations. Under eIDAS 2.0, the EUDI Wallet and related trust services must ensure that

- PID and other core attributes correspond to the correct natural person,
- wallet use is restricted to the lawful holder,
- identity proofing and assurance levels support this restriction,
- relying parties can trust that the person presenting credentials is the rightful holder.

In effect, Holder Binding under eIDAS 2.0 is the combined result of identity assurance rules, wallet security requirements, and liability rules for misuse.

## 📜 Other Laws

In many sectors Holder Binding also supports compliance with

- anti money laundering and counter terrorist financing rules,
- financial services regulation on strong customer authentication,
- sector specific KYC and identity assurance frameworks.

Even when these laws do not use the phrase Holder Binding, they assume that only the correct person can use credentials for onboarding, login, or transaction approval.

### **Definition of Holder Binding in related frameworks**

**Commentary**

Most frameworks describe obligations for strong authentication, prevention of credential sharing, and protection of authentication devices, rather than defining Holder Binding directly.

Across these regimes, Holder Binding functions as a bridge between identity proofing and strong authentication. It reassures regulators that digital identity systems do not allow anonymous or transferable use of high assurance credentials.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. General references are below.

- **W3C Verifiable Credentials Data Model 2.0** - uses cryptographic proofs and verification methods to bind credentials and presentations to keys that the holder controls.
- **OpenID for Verifiable Credential Issuance and Presentation** - defines flows where the holder proves control of keys when receiving and presenting credentials.
- **ETSI TS 119 461 and ETSI TS 119 462** - specify identity assurance and wallet security measures that support Holder Binding in eIDAS aligned ecosystems.
- **ISO IEC 18013 series - mobile driving licence profiles** - introduce device and session binding techniques for mobile credentials that are conceptually similar to Holder Binding.

---

# 🟨 Layer 3 - Technical Overview - How it Works

From a technical viewpoint, Holder Binding comes from three linked building blocks.

**First - key binding**  A credential references a public key that belongs to the holder. The wallet keeps the matching private key in secure storage such as a secure enclave or hardware security module.

**Second - proof of possession**  When a verifier sends a challenge, the holder wallet signs the challenge with the private key. The verifier checks the signature with the public key referenced in the credential or associated metadata.

**Third - wallet and device assurance**  The wallet enforces strong user authentication and resists key export and cloning. Even if someone copies the credential data, they cannot generate valid signatures because they do not control the keys.

Together, these steps make sure that valid presentations can only come from the lawful holder, not from someone who has copied files or intercepted messages.

## 🔧 Example Architecture

### Diagram - Issuer holder verifier

```
Issuer -issues credential that references- public key pk_H
                                      |
                                      v
                             Holder wallet
                           stores private key sk_H
                                      |
                     signs challenge from verifier
                                      v
                                  Verifier
                     checks PoP signature using pk_H

```

### Diagram - Subset relationship

```
┌──────────────────────────────────────┐
│           Bound credentials         │
│   ┌──────────────────────────────┐  │
│   │        Holder bound          │  │
│   └──────────────────────────────┘  │
└──────────────────────────────────────┘

```

## 📖 Example - Story

**Simple example**  A student receives a digital diploma that references a key stored in their phone wallet. Someone else can copy the diploma file, but only the student phone can sign a valid PoP challenge, so only the student can use the diploma with a university portal.

**Advanced example**  In an EUDI Wallet deployment, a bank asks for employment attributes. The wallet authenticates the user with biometrics, prepares a selective disclosure presentation, and signs the verifier challenge with the holder key. The verifier checks the signature and trusts that the lawful holder is present, which satisfies both eIDAS and banking KYC expectations.

---

# 🔎 Continue Learning

- [Glossary](/glossary/) - hub page that links Holder Binding to other terms and architectures.
- [Terms](/glossary/) - structured database of term entries that shows Holder Binding among related cryptography and wallet security topics.
- [Wallet](/glossary/terms/wallet/) - explains how wallets protect keys and implement Holder Binding in practice.
- [Credential](/glossary/terms/credential/) - defines what is being bound to the holder and how attributes are represented.
- [Holder](/glossary/terms/holder/) - focuses on the actor that controls the wallet and keys and benefits from Holder Binding.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).