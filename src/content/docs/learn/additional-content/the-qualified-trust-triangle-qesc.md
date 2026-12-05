---
title: "The Qualified Trust Triangle (QESC)"
section: "Learn"
draft: false
---

# The Qualified Trust Triangle (QESC)

```
                         (3) Legal Reliance
                  ┌──────────────────────────┐
                  │                          │
                  │      Relying Party       │
                  │  (Court / Authority /    │
                  │   Counterparty / System) │
                  │                          │
                  └──────────▲───────────────┘
                             │
         (2) Regulated Trust  │  Validation + Legal Presumption
         Attestation          │  (Art. 25(2) eIDAS)
                             │
┌───────────────┐─────────────┘
│               │
│     QTSP      │
│ (Supervised,  │
│  Trusted List │
│  Liability)   │
│               │
└──────────▲────┘
           │
 (1) Identity Verification
     + Key Binding
     + QSCD Assurances
           │
┌──────────┴──────────┐
│                     │
│       Signer        │
│ (Natural Person)   │
│                     │
└─────────────────────┘

```

## How to Read the Triangle

Each **edge** represents a **different kind of trust**, governed by **different rules**.

---

## (1) Signer ⇄ QTSP

### *Identity, Control, and Accountability*

**What flows upward:**

- Identity evidence (who the signer is)
- Agreement to issuance
- Use of signature creation data (private key)

**What flows downward:**

- Qualified Electronic Signature Certificate
- Legal recognition of identity–key binding
- Assurance of compliance with eIDAS + Annex I

**Key legal facts:**

- The QTSP must verify the signer’s identity at a **high level of assurance**
- The QTSP must ensure that signature creation data is under the signer’s **sole control** (QSCD)
- The QTSP assumes **statutory liability** for failures in this process

**Why this edge matters:**

> This is where facts are converted into legally trusted assertions.
> 

In a standard certificate, this edge is policy-based.

In a **QESC**, this edge is **mandated, audited, and supervised**.

---

## (2) QTSP ⇄ Relying Party

### *Regulated Trust and Legal Infrastructure*

**What flows toward the relying party:**

- A cryptographically signed certificate
- A claim of *qualified* status
- A verifiable trust chain to the EU Trusted List

**What flows back (implicitly):**

- Legal reliance
- Presumption of validity
- Shifted burden of proof

**Key legal facts:**

- The relying party does **not** assess identity verification quality
- The relying party verifies:
    - QTSP status
    - Certificate qualification
    - Temporal validity
- If valid, **Article 25(2) applies automatically**

**Why this edge matters:**

> The relying party trusts the QTSP because the law tells them to.
> 

This is the edge that turns:

- “I believe this signature”
    
    into
    
- “I must legally accept this signature unless rebutted”

---

## (3) Signer ⇄ Relying Party

### *The Legal Act*

**What flows from signer to relying party:**

- An electronic signature
- Expression of intent
- Binding legal effect

**What the relying party does *not* need to prove:**

- Identity verification method
- Private key custody mechanics
- Trustworthiness of the issuer

Those questions have already been answered **upstream**.

**Key legal fact:**

> Once validated, the signature is equivalent to a handwritten signature, full stop.
> 

This is the only edge the signer usually *cares* about—but it only works because the other two edges exist.

<aside>
💡

**Commentary**

- Analysis
    
    Information Requested from Relying Parties
    
    Article 5b, 3. limits the amount of data a[Relying Party](/glossary/terms/relying-party/) under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) can request from users. The data requested must generally be the same as that notified by the [Relying Party](/glossary/terms/relying-party/) to its Member State when it registered as a [Relying Party](/glossary/terms/relying-party/). 
    
    If a [Relying Party](/glossary/terms/relying-party/) wishes to ask for more information than that described in its registration process, it must inform Member States in accordance with [Article 5b, 6](/learn/legal-sources/primary-sources/eidas-2-0/).
    
</aside>