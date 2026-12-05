---
title: "Big-Picture Introduction"
section: "Learn"
draft: false
---

# Big-Picture Introduction

# On digital identity and trust

This page is your **starting story** for [Digital Trust. Identity. Explained.](/learn/)

Digital identity and electronic trust services are the **plumbing of online trust**.

They decide **who is allowed to do what**, **on whose behalf**, and **with what legal effect** when everything happens through screens, apps, and APIs instead of paper and in-person meetings.

By the end of this introduction, you should:

- Recognize the main **actors** in a digital identity and trust ecosystem.
- See what actually flows between them – **credentials, attestations, and trust services**.
- Understand, at a high level, where legislative initatives, like **eIDAS 2.0** and the **European Digital Identity (EUDI) Wallet** fit in.

If you want precise term-by-term explanations, jump straight to the [Glossary](/glossary/). If you want the story first, read on.

---

## 1. From paper trust to digital trust

For most of the last century, trust in identity and signatures was **anchored in paper and people**:

- You met someone in person.
- You checked a passport or ID card.
- You signed a paper contract with a pen.
- A notary or witness attested that the signature came from the right person.
- Paper originals and wet signatures became the evidence.

Digital systems broke this pattern. Now:

- People onboard to services entirely **online**, sometimes from another country.
- Contracts are signed on a **phone, laptop, or tablet**, often without any human in the loop.
- Multiple systems and providers **exchange data and attestations** across borders.

The **problem** is that the **law, evidence rules, and liability frameworks** still care about *who* did *what*, *when*, and *on what legal basis*.

Digital identity and trust services are the **bridge** – they replace paper-based trust mechanisms with **structured credentials, signatures, and supervised providers** that can be evaluated in court, by regulators, and by relying parties.

---

## 2. The main actors – who does what

Most systems use different labels, but the **core roles** repeat across frameworks and implementations:

- **Holder / End user**
    
    The person or organization that **controls identity credentials and uses them**, often through a wallet or authentication mechanism.
    
- **Issuer**
    
    A trusted body (for example, a government, bank, or professional body) that **creates and signs credentials or attestations** about the holder.
    
- **Verifier**
    
    The party that **checks the credential or attestation** to make a decision – for example, allowing access, opening an account, or accepting a signature.
    
- **Relying party**
    
    The entity that **relies on the result** of an identification, authentication, or signature to enter into a legal relationship or take on risk.
    
    (Often the same organization as the verifier, but not always.)
    
- **Trust Service Provider (TSP) / Qualified Trust Service Provider (QTSP)**
    
    In Europe, this is a provider that runs **electronic trust services** (such as electronic signatures, seals, time-stamps, and certificates).
    
    Under eIDAS, **Qualified Trust Service Providers (QTSPs)** are supervised and meet stricter requirements; their services carry **stronger legal presumptions**.
    
- **Wallet provider / EUDI Wallet provider**
    
    The entity that delivers and operates the **wallet application or environment** that holds credentials, keys, and attestations for the user.
    

Around these core roles, you also find:

- **Scheme operators and regulators** (for example, national eID schemes, supervisory bodies, conformity assessment bodies).
- **Technical operators** (for example, certificate authorities, attribute providers, identity providers, and verification services).

Once you see these roles, most architectures reduce to a common story:

**an issuer** asserts something about a **holder**, who presents it to a **verifier**, which acts as a **relying party** within a **scheme and regulatory framework**, often supported by **trust service providers** and **wallets**.

If you want more detail on specific roles, search you can jump from here to Actor-focused entries in the [Glossary](/glossary/). 

---

## 3. What actually flows – credentials, evidence, and trust services

Instead of paper IDs and wet signatures, modern systems rely on **structured digital artefacts** and **electronic trust services**.

### 3.1 Identity and attribute credentials

Digital identity systems use **credentials** that bundle together:

- **Who** the subject is (identity data).
- **Which attributes** matter (for example, age over 18, role within an organization, license status).
- **Who says so** (the issuer).
- **How and when** the statement was made, and under **what rules**.

These credentials can take different technical forms (for example, certificates, verifiable credentials, tokens), but for trust purposes the questions are always:

- Who issued this?
- How did they identify the subject?
- What exactly are they asserting?
- For how long is it valid, and how can it be revoked or updated?

### 3.2 Electronic signatures, seals, and related services

To replace wet signatures and paper seals, **electronic trust services** provide structured evidence, including:

- **Electronic signatures** – linked to a signatory and used to **sign** data.
- **Electronic seals** – used by a **legal person (organization)** to seal documents.
- **Electronic time-stamps** – to prove **when** data existed or was signed.
- **Electronic registered delivery services** – to prove **sending and receiving** of data.
- **Website authentication certificates** – to bind a domain to a legal person.

Each of these can have **qualified** versions (for example, a **Qualified Electronic Signature (QES)** or **Qualified Electronic Seal (QSeal)**) that meet stricter standards and are **backed by supervised QTSPs**.

From a trust perspective, these services:

- Provide **evidence** of who did what and when.
- Attach clear **legal consequences** to their use.
- Create **presumptions of validity** and cross-border recognition inside the EU when the service is qualified.

For deeper, term-by-term coverage of these services, and “what actually flows” in these systems, you can jump from here to focused entries in the [Glossary](/glossary/). 

---

## 4. Schemes, Frameworks, and Governance - Where eIDAS 2.0 and the EUDI Wallet fit

**eIDAS 2.0** is the EU’s updated framework for **electronic identification and trust services**.

In this big-picture story, it does three main things:

1. **Extends electronic identification into a European Digital Identity framework**
    - Member States must make available at least one **European Digital Identity (EUDI) Wallet** for persons and organizations.
    - These wallets allow holders to **store and present** identity credentials, attributes, and attestations across borders.
2. **Strengthens and expands trust services**
    - It refines existing services (signatures, seals, time-stamps, registered delivery, website certificates).
    - It introduces and shapes new services (for example, **electronic attestations of attributes**, sometimes referred to as **Electronic Attestations of Attributes (EAA)** or **Qualified Electronic Attestations of Attributes (QEAA)** when qualified).
3. **Connects legal, governance, and technical layers more tightly**
    - It specifies what **Member States, QTSPs, wallet providers, and relying parties** must do.
    - It pushes for **interoperability**, **security**, and **common assurance levels** so that a credential or signature from one Member State can be trusted in another.

In practical terms:

- A **legal or policy reader** sees eIDAS 2.0 as a **regulatory framework** that assigns responsibilities, sets out definitions, and creates **presumptions of legal effect**.
- A **technical or architecture reader** sees a set of **requirements and constraints** that shape architectures, protocols, key management, and risk controls.

The **EUDI Wallet** is the **user-facing expression** of this framework – a tool that lets people **hold and present** the credentials and attestations that eIDAS 2.0 cares about.

For a more in depth examination of the applicable frameworks, you can jump from here to focused entries in the [Glossary](/glossary/). 

---

## 5. Two viewpoints, one story

The same digital identity transaction looks different depending on your role, but it needs to **hold together as one story**.

From a **legal or policy** lens, key questions include:

- Is this identity proofing or signature **covered by eIDAS 2.0**, and if so, at what **assurance level or qualification**?
- Which **roles** are involved (Issuer, QTSP, Wallet Provider, Relying Party), and what are their **obligations, liabilities, and supervision** mechanisms?
- Does the relying party get evidence that would **stand up under scrutiny** (for example, for audits, disputes, or regulatory reviews)?
- Are there **cross-border recognition** rights or duties (for example, must a relying party in another Member State accept this credential or signature)?

From a **technical or architecture** lens, the focus is on:

- Which **credentials and formats** are used (for example, certificates, verifiable credentials, attestations of attributes).
- How **keys, certificates, and wallets** are managed over their lifecycle (issuance, renewal, revocation, compromise).
- Which **protocols** are used to present and verify credentials (for example, EUDI Wallet flows, OpenID for Verifiable Credentials, SAML, OIDC, custom APIs).
- How to implement **assurance levels** and **security controls** so that the system actually meets the legal and regulatory expectations.

The core challenge – and the reason [Digital Trust. Identity. Explained.](/learn/) exists – is to keep these two viewpoints **aligned**.

---

## 6. A simple story – from wallet to relying party

To make this concrete, imagine a **citizen signing a cross-border mortgage contract** using a wallet:

1. A **government authority** issues a **high-assurance identity credential** to the citizen and delivers it to their **EUDI Wallet**.
2. A **bank in another Member State** needs to onboard the citizen and later obtain a **binding electronic signature** on a mortgage contract.
3. The bank, acting as **relying party**, requests specific **identity attributes and proofs** via the wallet (for example, legal name, date of birth, national identifier).
4. The citizen consents in the wallet and presents an **electronic attestation of attributes** and, later, signs the contract with a **Qualified Electronic Signature** backed by a **QTSP**.
5. The bank’s systems **verify the credentials and signature**, checking:
    - the **issuer and QTSP** status,
    - certificate chains and revocation status, and
    - that the signature and attributes meet the **eIDAS 2.0 requirements** and the bank’s own risk rules.
6. The bank **records the evidence** (credentials, verification logs, certificates, time-stamps) so that, if challenged later, it can show **who signed, under which framework, and with what level of assurance**.

From the citizen’s perspective, this may look simple: "I used my wallet to sign".

Behind the scenes, a **web of digital identity and trust services** is doing the heavy lifting – issuers, wallets, QTSPs, attestations, signatures, verification, and logging – all operating under **eIDAS 2.0** and national laws.

---

## 7. Where to go next

If this big-picture story is clear enough, you now have a few options:

- Go to [Start Here](/learn/start-here/) for a guided reading path through the rest of the site.
- Use the [Glossary](/glossary/) to look up specific terms such as European Digital Identity Wallet, Qualified Trust Service Provider (QTSP), Electronic Attestation of Attributes (EAA), or Qualified Electronic Signature (QES).
- Explore topic pages from the homepage of [Digital Trust. Identity. Explained.](/learn/) if you already know which concept you care about.

The rest of TrustIDguide builds on this foundation –

**actors, credentials, trust services, and the eIDAS 2.0 framework that ties them together.**

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).

[Privacy Notice](/learn/big-picture-introduction/privacy-notice/)

- Site Navigation
    
    [About Us](/about-us/)
    
    [Glossary](/glossary/)
    
    [Laws](/laws/)
    
    [Learn](/learn/)
    
    [Contact Us](/contact-us/)