---
title: "PID Alias"
description: "PID Alias is a privacy-preserving, context-specific identifier derived from a person’s Person Identification Data (PID) and used for electronic identification without revealing Person Identification Data (PID) directly."
section: "Glossary"
draft: true
---

# PID Alias

Short Definition: PID Alias is a privacy-preserving, context-specific identifier derived from a person’s [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) and used for electronic identification without revealing [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) directly.
Audience Level: Intermediate → Expert
Category: What Flows:  Credentials Evidence and Trust Services
Tags: PID, PID Credential, Person Identification Data, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Draft
Jurisdiction: EU
Last Reviewed: December 5, 2025
Next Review: June 1, 2026
Slug: glossary-pid-alias

# 📘 Quick Overview

A [PID Alias](/glossary/terms/pid-alias/) is a privacy-preserving [Identifier](/glossary/terms/identifier/) derived from a person’s [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) that allows them to identify themselves to services without revealing their actual [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/).

---

## 🔗 Closely Related Terms

- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - The authoritative identity dataset and the source of PID Aliases.
- Pseudonymisation - The data-protection concept most closely aligned with the function of a PID Alias.
- Selective Disclosure - The mechanism by which only limited identity information is revealed.

### 🔍 Difference in one sentence

A PID Alias is **not** a new identity or credential, but a **derived identifier** that lets a person be strongly identified while exposing as little underlying PID as possible.

## ❌ Common Misunderstandings

### Misconception #1 - A PID Alias is a separate identity

**Misunderstanding:** A [PID Alias](/glossary/terms/pid-alias/) is a completely new identity that is independent from the person’s PID.

[Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/)

### Misconception #2 - PID Alias is anonymous

**Misunderstanding:** Using a PID Alias makes the person anonymous in all circumstances.

**Reality:** A PID Alias is pseudonymous, not anonymous - it can be linked back to the real person under the conditions and safeguards defined in eIDAS 2.0 and other applicable law.

### Misconception #3 - PID Alias is a QEAA or attribute credential

**Misunderstanding:** A PID Alias is the same as a Qualified Electronic Attestation of Attributes or other attribute credential.

**Reality:** A PID Alias does not itself attest to attributes - it is an identifier that can be used together with attribute attestations or selective disclosure of PID-derived attributes.

### Misconception #4 - PID Alias is just a username or DID

**Misunderstanding:** A PID Alias is just a user-chosen username or a generic DID.

**Reality:** A PID Alias is a **context-bound, privacy-focused identifier** derived from a PID Credential and governed by eIDAS 2.0 rules; it is not a free-form username, and its purpose and governance differ from typical DIDs.

## 🧩 Multiple Meanings

This term has **legal, technical, and privacy-context meanings**, which must be distinguished.

### 🏛 Legal meaning

A PID Alias is an alternative identifier derived from Person Identification Data and recognized under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) as a means to enable interaction with relying parties while minimising direct disclosure of PID.

### 🛠 Technical meaning

A PID Alias is a wallet-generated or issuer-provided identifier (for example, a pairwise or context-specific identifier) that is cryptographically bound to the underlying PID Credential and scoped to a relying party or context.

### 💬 Common - industry use

In industry discussion a PID Alias is often referred to as a "wallet alias", "pseudonymous ID" or "derived identifier", although these terms are not formally defined in law.

### 🧾 One meaning or several

For this term, there is **one core legal and architectural concept** - a pseudonymous identifier derived from PID - with different technical realisations across wallet and protocol implementations.

## 🧭 Multi-Level Abstraction

The term exists at multiple abstraction layers.

### Concept-level meaning

A mechanism to reconcile strong, PID-based identification with data minimisation and non-correlation across services.

### Implementation-level meaning

A derived, context-bound identifier generated and managed by the wallet or issuer, often using cryptographic techniques such as pairwise identifiers, keyed hashing or encrypted references.

### Instance-level meaning

A concrete alias value that a person’s wallet presents to a particular service or verifier so that:

- the service can recognise the same user over time, and
- different services cannot correlate that user across contexts without legal authority.

## 🧑‍💼 Role-Based Meaning

The term carries different implications depending on actor role.

### Legal actor - regulatory role

- **Member State and notified eID scheme operator** - define whether and how PID Aliases may be derived, used and linked back to the underlying PID, including safeguards for de-pseudonymisation.
- **Supervisory and data protection authorities** - oversee lawful use of PID Aliases and prevent misuse for tracking or discrimination.

### Technical actor - protocol role

- **Wallet provider** - implements PID Alias generation, storage and presentation.
- **Issuer** - may define how PID data can be transformed into aliases and under what policy constraints.
- **Verifier endpoint - relying party** - consumes PID Alias values instead of raw PID and uses them as stable identifiers inside a given context.

### Ecosystem actor

- **Public service portals and cross-border services** that must recognise strong identity while complying with privacy law.
- **Private-sector providers** (for example, banks, telecoms, platforms) that want high assurance without storing full PID.
- **Identity wallet ecosystem providers** that design how PID Aliases behave across jurisdictions and sectors.

## 🎨 Analogy & Contrasts

**Analogy**

A PID Alias is like using a **different, verified nickname** for every shop you visit so no one can track you between shops, but each shop knows that the nickname corresponds to a real person whose identity has been checked.

**Contrasts**

- **PID** - your official data in the population register.
- **PID Credential** - the digital, signed representation of that official data issued to your wallet.
- **PID Alias** - a per-service or per-context "nickname" derived from the PID Credential.
- **DID** - a decentralised identifier with different governance and purposes; it is not automatically tied to a PID Credential.

---

# 🟦 Layer 1 - Meaning & Explanation

A PID Alias allows a person to identify themselves to a service through their wallet **without revealing their official PID attributes**.

It enhances privacy by:

- breaking correlation across services
- minimising exposure of personal data
- enabling selective disclosure
- protecting against tracking and profiling.

## 🧠 Memory hook

If PID Aliases are implemented without strict context binding or are reused across services, they can increase tracking risk instead of reducing it. That is why wallet and relying party design choices matter as much as the legal rules.

## 🧠 Memory hook

PID Alias = **"your private identity nickname, generated per service"**.

## 💬 Super simple version

A PID Alias is a privacy-protecting ID created from your PID Credential so that services do not see your underlying identity data.

## ⭐ Why this matters

- Prevents correlation of a person across unrelated services.
- Lets services meet KYC and AML needs without storing full PID.
- Reduces the amount of PID each service ever sees or stores.
- Makes high-assurance identification compatible with GDPR data minimisation and purpose limitation.

---

# 🟥 Layer 2 - Legal & Standards References

## 📜 eIDAS - eIDAS 2.0

### **Use of pseudonyms**

**Article 5 and 5(b)(9)**

**Use of pseudonyms not prohibited**

"…the use of pseudonyms that are chosen by the user shall not be prohibited".

"…Relying parties shall not refuse the use of pseudonyms, where the identification of the user is not required by Union or national law."

### **Pseudonyms in the EUDI Wallet**

**Article 5a(4)(b)**

**Use of pseudonyms in EUDI Wallet to be enabled**

European Digital Identity Wallets shall enable the user, in a manner that is user-friendly, transparent and traceable by the user, to:

….

generate pseudonyms and store them encrypted and locally within the European Digital Identity Wallet;

**Commentary**

Not only is a [PID Alias](/glossary/terms/pid-alias/) not to be prohibited unnecessarily, a [PID Alias](/glossary/terms/pid-alias/) is explicitly required under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) to prevent correlation and protect privacy by enabling pseudonymous identification through the wallet.

## 📜 Other laws

For PID Alias, the most relevant parallel legal frameworks include:

- **GDPR** - principles of data minimisation, purpose limitation and pseudonymisation, plus rules on when pseudonymised data are still personal data.
- **National eID and sectoral laws** - which may specify when full identification (PID) is required and when pseudonymous identifiers such as PID Aliases are sufficient.

These laws help determine in which use cases a PID Alias can be used on its own and when it must be combined with additional identification or attribute evidence.

For PID Alias specifically, the key legal hooks are **Article 5**, **Article 5a(4)(b)**, and future implementing acts that will specify detailed wallet functionalities.

## 🌐 Technical standards

See [PID Alias Technical Standards](/learn/reference-standards/reference-standards/pid-alias-technical-standards/) for a curated list of relevant standards.

PID Aliases are typically implemented using:

- **Pairwise identifiers** in identity protocols, scoped to a relying party.
- **Derived identifiers in W3C verifiable credential ecosystems** - bound to PID-based credentials.
- **OpenID4VP - OpenID4VCI subject identifiers** - including pairwise subject identifiers for verifiers.

These standards provide the building blocks for aliasing and non-correlation **at the protocol level** - the legal meaning and mandatory use of PID Alias comes from [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) and related law.

---

# 🟨 Layer 3 - Technical Overview - How it Works

This layer describes how PID Alias works in real systems.

## 🔧 Example architecture

### Diagram - PID - PID Credential - PID Alias flow

```
PID (registry data)
        ↓
PID Credential (signed - in wallet)
        ↓
PID Alias (context-bound pseudonymous ID)

```

### Diagram - per-service aliasing

```
Bank A       → PID Alias A
Store B      → PID Alias B
University C → PID Alias C

```

No party can link the person across services using the alias values alone.

### Diagram - issuer - wallet - verifier

```
PID Issuer ──issues──► PID Credential
Wallet    ──derives──► PID Alias (per context)
Verifier  ──receives alias, not PID──► validates proof

```

## Process description

### 1. PID Credential - alias generation

The EUDI Wallet generates PID Aliases using for example:

- cryptographic hashing or keyed derivation functions
- derived secrets or keys bound to the PID Credential
- context binding to a relying party ID or service category
- anti-correlation mechanisms and non-replay properties.

### 2. Context binding

Aliases may be generated based on combinations of:

- relying party identifier or sectoral identifier
- domain or endpoint information
- use case (one-time alias vs long-lived alias for recurring services)

This ensures that a PID Alias at one service cannot be reused for tracking at another.

**Global vs pairwise aliasing**

- **Global alias** - the same alias reused across many services, which creates a high correlation and tracking risk.
- **Pairwise or context-bound alias** - a distinct alias per relying party or context, which is the privacy-by-design pattern that eIDAS 2.0 expects for PID Aliases.

### 3. Storage and use

PID Aliases are stored securely in the wallet and:

- included in presentation flows to the verifier
- allow the verifier to recognise the same user over time within that context
- prevent linking across different services unless lawful reidentification is triggered.

### 4. Selective disclosure

PID Alias supports presentation of PID-derived attributes with:

- minimal disclosure of underlying PID
- the option to use zero-knowledge or unlinkable proofs
- separation between the alias value and the full identity record.

### 5. Verification

Verifiers:

- receive the PID Alias and associated proofs
- validate the credential chain back to the PID issuer
- never directly see or store the underlying PID, unless the use case and law require full identification.

## 📖 Example - story

**Simple example**

Alice’s wallet creates a different PID Alias for:

- her bank
- her university
- her health service.

Each organisation knows Alice is a verified person, but **none can track her across the others** using the alias alone.

**Advanced example**

During cross-border onboarding, a verifier receives from the wallet:

- a PID Alias scoped to that service, and
- PID-derived attributes (for example, over 18, nationality) presented via verifiable credentials.

The verifier achieves high-assurance identification for its legal purposes **without ever storing or directly seeing the underlying PID**.

---

# 🔎 Continue Learning

- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.
- [Person Identification Data (PID)](/glossary/terms/person-identification-data-pid/) - Explains the underlying identity dataset.
- [Authentication](/glossary/terms/authentication/) - Shows how PID Alias fits into authentication flows.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).