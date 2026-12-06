---
title: "Holder"
description: "Holder is the person or entity who receives a credential, stores it in a digital wallet, and controls when, how, and to whom it is presented."
section: "Glossary"
draft: true
---

# Holder

Short Definition: Holder is the person or entity who receives a credential, stores it in a digital wallet, and controls when, how, and to whom it is presented.
Audience Level: Beginner
Category: Actors
Tags: Credential, Holder Binding, Wallet
Status: Draft
Jurisdiction: Global
Last Reviewed: December 6, 2025
Next Review: June 1, 2026
Slug: glossary-holder
Notes:

# 📘 Quick Overview

[Holder](/glossary/terms/holder/) is the person or entity who receives a credential, stores it in a digital wallet and controls when, how and to whom it is presented.

---

## 🔗 Closely Related Terms

- [Issuer](/glossary/terms/issuer/) - creates and signs credentials; the holder only receives and controls them.
- [Verifier](/glossary/terms/verifier/) - checks presentations received from the holder and decides whether to accept them.
- [Wallet](/glossary/terms/wallet/) - the software agent that stores credentials and acts on behalf of the holder during presentations.
- **Credential** - the signed data object that the holder stores and presents.
- **Holder Binding** - the mechanism that proves a presentation comes from the legitimate holder rather than an attacker.

### 🔍 Difference in One Sentence

The holder uses and controls credentials, while the issuer creates them and the verifier checks them.

## ❌ Common Misunderstandings

### Misconception 1 - Holder equals subject

**Misunderstanding -** The holder is always the same as the subject of the credential.

**Reality -** The holder is the one who controls the credential and its disclosure; the subject is who the credential is about, and a parent, guardian or organisation can hold a credential on behalf of a subject.

### Misconception 2 - Holder is the wallet software

**Misunderstanding -** The holder is the wallet app or backend storage service.

**Reality -** The holder is the person or organisation using the wallet; the wallet is only a technical agent acting on the holder's instructions.

### Misconception 3 - Holder is a passive data subject

**Misunderstanding -** The holder is just a data subject whose credentials are shared automatically.

**Reality -** In user controlled identity models, the holder actively decides when, how and to whom to present credentials.

### Misconception 4 - Holder has no legal role

**Misunderstanding -** Only issuers, verifiers and providers have defined legal roles.

**Reality -** Under eIDAS 2.0, the holder has explicit rights around selective disclosure, use of PID aliases and control over wallet usage.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

eIDAS 2.0 does not explicitly define "holder" as a standalone term. Instead, the regulation refers to the "user" of the EUDI Wallet—the natural or legal person who controls the wallet and decides how credentials are used.

### 🛠 Technical Meaning

In W3C VC architectures and OpenID4VP flows, the holder is:

- the entity in possession of credentials,
- the creator of verifiable presentations,
- the party that performs holder binding proofs,
- the operator or delegate of the wallet that sends cryptographic responses to presentation requests.

Technically, the holder is an active presenter who proves control of keys associated with the credential.

### 💬 Common / Industry Use

In everyday language, holder often means:

- the user,
- the wallet owner,
- the person or organisation controlling the credential.

The term is sometimes misused for backend storage systems, but those systems are not holders in digital identity ecosystems.

### 🧾 One Meaning or Several?

For this term, there is one core idea: the entity that controls disclosure of credentials. Legal, technical and industry texts express this in different ways but rely on the same underlying concept of control.

## 🧭 Multi-Level Abstraction

### Concept-level meaning

The entity that exercises control over disclosure of digital credentials.

### Implementation-level meaning

A wallet or agent that stores credentials, constructs presentations, performs holder binding and manages cryptographic keys for the holder.

### Instance-level meaning

A person presenting a digital driving licence, age token, diploma or PID credential from a specific wallet in a specific transaction.

## 🧑‍💼 Role-Based Meaning

### Legal actor / regulatory role

The rights bearing participant in eIDAS 2.0 who has authority over sharing PID or attributes, including the right to use PID aliases and to consent to or refuse disclosure.

### Technical actor / protocol role

The wallet or agent that executes presentation flows and holder binding proofs in protocols such as OpenID4VP and in W3C VC based exchanges.

### Ecosystem actor

A citizen, customer, employee, student or organisation using credentials in real transactions, for example a person using a government wallet to authenticate to online services.

## 🎨 Analogy & Contrasts

A holder is like someone carrying a physical wallet: they own the cards, keep them secure and choose who to show them to; nobody else decides for them.

Contrast:

- Issuer - the authority that prints and signs the card.
- Verifier - the bouncer or clerk who checks the card.
- Holder - the person who decides when to show the card.

---

# 🟦 Layer 1 - Meaning & Explanation

A holder is the entity that controls a credential and decides when, how and to whom it is presented. The holder does not issue the credential and does not verify it; the holder stores it, protects it and chooses when to disclose it.

In digital identity ecosystems, the holder is central to user control. The holder uses a wallet or similar software agent to store credentials, respond to presentation requests and prove control of the keys associated with those credentials. Legal and technical frameworks are designed so that the holder's decisions about disclosure are respected and can be enforced.

## 🧠 Memory Hook

Holder - the one who decides.

## 💬 Super Simple Version

The holder is the wallet user who chooses when to share a credential.

## ⭐ Why This Matters

- Puts users in control of when and how their data is shared.
- Enables privacy, selective disclosure and use of aliases.
- Separates responsibility between issuers, holders and verifiers in digital identity ecosystems.

---

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

eIDAS 2.0 does not explicitly define "holder" as a standalone term. Instead, the regulation refers to the "user" of the EUDI Wallet—the natural or legal person who controls the wallet and decides how credentials are used.

Under eIDAS 2.0, the user:

- has the right to choose which attributes to disclose (selective disclosure),
- may use PID aliases to protect privacy,
- retains control over wallet configuration and consent settings,
- is protected by obligations on wallet providers and relying parties to respect these choices.

In practice, "holder" and "user" refer to the same role: the entity that controls credentials and their presentation.

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for a curated list of relevant standards. General references include for example:

- standards that specify the holder role in verifiable credential ecosystems and presentation protocols,
- standards that define how holder binding, key control and selective disclosure must work for conformance.

---

# 🟨 Layer 3 - Technical Overview - How it Works

This layer explains how the holder role operates in real systems, including data flows and trust assumptions.

## 🔧 Example Architecture

### Diagram - Issuer-Holder-Verifier

```
Issuer -issues-► Credential -held by-► Holder -presents-► Verifier
```

In a typical flow, an issuer creates and signs a credential, which the holder stores in a wallet. When a verifier requests proof, the holder's wallet builds a presentation, performs holder binding using cryptographic keys and sends the result to the verifier endpoint.

## 📖 Example / Story

**Simple example**

A student stores a digital diploma in a university issued wallet. When applying for a job through an online portal, the portal requests proof of graduation. The student, acting as holder, uses the wallet to present only the required attributes, such as degree and graduation year.

**Advanced example**

A citizen receives a PID credential and related QEAAs in an EUDI compliant wallet. When accessing an online banking service, the service sends an OpenID4VP presentation request. The citizen's wallet, acting on behalf of the holder, constructs a verifiable presentation using a PID alias and only the attributes needed for strong customer authentication, proving holder binding without exposing unnecessary personal data.

---

# 🔎 Continue Learning

- [Wallet](/glossary/terms/wallet/) - the technical agent that acts on behalf of the holder.
- [Issuer](/glossary/terms/issuer/) - the party that creates credentials for holders to store and use.
- [Verifier](/glossary/terms/verifier/) - the role that checks presentations received from holders.
- [Attestation](/glossary/terms/attestation/) - how attestations become objects that holders store and present.
- [Qualified Electronic Attestation of Attributes (QEAA)](/glossary/terms/qualified-electronic-attestation-of-attributes-qe/) - a high assurance example of attributes a holder may manage.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).