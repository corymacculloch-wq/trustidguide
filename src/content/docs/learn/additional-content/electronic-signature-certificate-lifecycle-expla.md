---
title: "Electronic Signature Certificate - Lifecycle Explanation"
section: "Learn"
draft: false
---

# Electronic Signature Certificate - Lifecycle Explanation

# Non-Qualified Certificates

## 1. Issuance: Creation of the Trust Binding

The lifecycle of an electronic signature certificate begins **before any document is signed**. Its purpose is not to create a signature, but to establish a **trusted, verifiable association** between a **public key** and a **natural person**, under a defined trust framework.

### 1.1 Identity Establishment (Subject Vetting)

A Trust Service Provider (TSP) performs identity verification of a natural person (the *certificate subject*). This process may involve:

- Collection of identifying attributes (e.g., name, pseudonym)
- Verification of those attributes against authoritative sources
- Application of an internal assurance policy consistent with [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) requirements.

The depth and method of identity verification **may vary**, but the result is a documented determination that the TSP is willing to assert an identity claim.

> At this stage, no cryptographic signing occurs. This is a trust decision, not a cryptographic act.
> 

---

### 1.2 Key Association (Binding Signature Validation Data)

The certificate binds:

- **Signature Validation Data** (the public key),
    
    to
    
- **A natural person identity claim**

The private key already exists or is generated in a controlled environment under the signatory’s control. The TSP **never needs to possess or use the private key**.

This binding answers a single technical question:

> “If I later see a signature created with the matching private key, to whom did this public key belong at the time of issuance?”
> 

---

### 1.3 Certificate Construction (Structured Attestation)

The TSP creates a structured data object—the **electronic signature certificate**—containing:

- Subject identity information (name or pseudonym)
- The associated public key
- Issuer identity
- Certificate validity period
- References to revocation mechanisms (CRL / OCSP)
- Policy identifiers

This data object is then **digitally signed by the issuer** using the TSP’s own private key.

> This issuer signature is critical:
> 
> 
> it transforms the certificate into a **cryptographically verifiable attestation** made *by the TSP* to *any future relying party*.
> 

---

### 1.4 Output of Issuance Phase

The result is:

> A cryptographically signed statement asserting that this public key was associated with this identified natural person under this issuer’s trust policy at this point in time.
> 

No documents are signed.

No intent is expressed.

No legal act occurs yet.

---

## 2. Usage: Operational Dependency During Signing

An electronic signature certificate is **not active during the signing operation itself**, but it is **essential to making the signature intelligible to third parties**.

### 2.1 Signature Creation (Certificate Is Passive)

When a signatory signs a document:

- The **private key (ESCD)** produces the electronic signature
- The certificate is **not used** to generate the signature
- The certificate performs no cryptographic function at this stage

The certificate does **not**:

- Hash data
- Encrypt data
- Apply algorithms
- Express intent

> The certificate’s role is contextual, not operational.
> 

---

### 2.2 Signature Packaging (Association for Future Verification)

After signature creation, the certificate is typically:

- Embedded in the signature container (e.g., PAdES, XAdES, CAdES), or
- Cryptographically linked via a reference

This enables future relying parties to:

- Locate the public key
- Identify the signer
- Identify the issuer
- Establish a chain of trust
- Determine where revocation status can be checked

At this point, the certificate becomes **evidence attached to the signature**, but not the signature itself.

---

## 3. Validation: The Public Trust Audit

The certificate’s **true legal and technical significance** emerges during validation by a relying party.

### 3.1 Cryptographic Verification (Prerequisite)

Before the certificate can be relied upon, the relying party must:

1. Verify the issuer’s digital signature on the certificate
2. Confirm the certificate has not been altered
3. Confirm the certificate chains to a trusted issuer

This proves that the certificate is an authentic statement made by the issuer.

---

### 3.2 Identity Attribution

Using the certificate, the relying party answers:

- **Which natural person was this public key associated with?**
- **What identity attributes did the issuer attest to?**

This step converts a purely mathematical verification (“the key matches”) into an **attribution claim** (“this person used that key”).

---

### 3.3 Temporal Validity Assessment

The relying party evaluates:

- Was the certificate within its validity period at the time of signing?
- Had the certificate been revoked?
- Does the signing time fall within the trusted window?

This ensures the identity binding was **legally effective at the moment the signature was created**, not merely at the time of verification.

---

### 3.4 Trust Framework Evaluation

Finally, the relying party considers:

- Who issued the certificate?
- Under what policy?
- What level of assurance applies?
- What legal weight should be attributed to the issuer’s identity claim?

For a standard electronic signature certificate, this assessment is **contextual and evidentiary**, not automatic.

---

## 4. What an Electronic Signature Certificate Proves

When properly validated, an electronic signature certificate supports the following conclusions:

### 1. **Identity Binding**

The public key used to create the signature was associated—by the issuer—with a specific natural person at the relevant time.

### 2. **Issuer Accountability**

A Trust Service Provider is cryptographically and legally accountable for the accuracy of that identity assertion under its declared policy.

### 3. **Verification Enablement**

The certificate enables relying parties to independently verify, interpret, and assess the signature without contacting the signer.

---

## 5. What It Does *Not* Prove

An electronic signature certificate does **not**, by itself:

- Prove signer intent
- Guarantee sole control of the private key
- Create a statutory presumption of equivalence to handwritten signatures
- Eliminate the need for evidentiary assessment

Those effects arise only through **qualified certificates** and **qualified electronic signatures**, not standard certificates.

---

## 6. Conceptual Summary

> An electronic signature certificate is a cryptographically signed identity attestation that enables a relying party to move from “a key produced this signature” to “this person was asserted to be behind that key under a defined trust policy.”
> 

It is:

- Passive during signing
- Central during validation
- Cryptographic in form
- Legal in effect

# Qualified Certificates

## 1. Issuance: Creation of a Regulated Identity–Key Binding

*(Point of Maximum Legal Divergence)*

The lifecycle of a **Qualified Electronic Signature Certificate** begins, like a standard certificate, before any document is signed. However, unlike a standard certificate, its issuance occurs within a **statutorily regulated trust framework**, and the resulting certificate carries **direct legal consequences by operation of law**.

---

### 1.1 Identity Establishment (High-Assurance Subject Vetting)

A QESC may be issued **only** by a **Qualified Trust Service Provider (QTSP)** that is:

- Supervised by a national supervisory authority
- Listed on the EU Trusted List
- Subject to statutory liability and audit requirements

The QTSP must verify the identity of the natural person **at a high level of assurance**, using methods prescribed by eIDAS and its implementing acts. This typically requires:

- Physical presence, or
- Equivalent remote identification methods recognized under EU law

The QTSP is not merely *willing* to assert an identity claim—it is **legally obligated** to do so accurately.

> Divergence:
> 
> 
> For standard certificates, identity assurance is policy-driven.
> 
> For QESCs, identity assurance is **mandated and regulated by law**.
> 

---

### 1.2 Key Association (Qualified Binding of Signature Validation Data)

As with standard certificates, the QESC binds:

- **Signature validation data (public key)**
    
    to
    
- **A verified natural person**

However, for a QESC:

- The QTSP must ensure that the corresponding private key qualifies as **electronic signature creation data** suitable for a **qualified electronic signature**
- The private key must be generated and/or managed in a manner that supports **sole control** by the signatory, often involving a **Qualified Signature Creation Device (QSCD)**

> Divergence:
> 
> 
> In standard certificates, key protection is contextual.
> 
> In QESCs, **key control assumptions are legally embedded into the certificate’s effect**.
> 

---

### 1.3 Certificate Construction (Qualified Attestation)

The QTSP constructs the certificate as a structured attestation that must satisfy **Annex I of eIDAS**, including:

- Explicit indication that the certificate is *qualified*
- Identification of the QTSP
- Identification of the natural person (name or pseudonym)
- Public key
- Validity period
- Qualified status indicators

The certificate is digitally signed by the QTSP.

> This issuer signature is not merely technical—it is a regulated legal assertion backed by statutory liability.
> 

---

### 1.4 Output of Issuance Phase

The result is:

> A qualified, legally effective identity–key attestation, issued under supervision, audit, and liability, and intended to support signatures with automatic legal equivalence to handwritten signatures.
> 

At this point, no document has yet been signed—but the **legal infrastructure is already in place**.

---

## 2. Usage: Signature Creation with Embedded Legal Presumptions

As with standard certificates, the QESC remains **passive during the signing act**.

However, what changes is **what the law presumes** when the certificate is later used.

---

### 2.1 Signature Creation (Certificate Still Passive)

When the signatory signs a document:

- The **private key (ESCD)** produces the electronic signature
- The QESC does not participate cryptographically
- The signing algorithm is unchanged

> Important continuity:
> 
> 
> Cryptographically, the signing operation is indistinguishable from non-qualified signing.
> 

---

### 2.2 Signature Packaging (Qualified Context Preservation)

The QESC is embedded or referenced in the signature container. This enables future relying parties to detect that:

- The signature was created using a **qualified certificate**
- The issuing entity was a **QTSP**
- The signature is eligible to be assessed as a **Qualified Electronic Signature (QES)**

At this stage, the certificate acts as a **legal context carrier**, not merely an identity reference.

---

## 3. Validation: From Evidence Assessment to Legal Presumption

*(Second Major Point of Divergence)*

The most profound difference between standard and qualified certificates emerges during validation.

---

### 3.1 Cryptographic Verification (Same as Standard Certificates)

The relying party:

1. Verifies the issuer’s signature on the certificate
2. Confirms certificate integrity
3. Confirms trust chain via the EU Trusted List

This step is **technically identical** to standard certificate validation.

---

### 3.2 Qualified Status Confirmation

The relying party must confirm that:

- The certificate was qualified at the time of signing
- The issuer was a QTSP at that time
- The certificate had not been revoked
- The signing occurred within the certificate’s validity period

This transforms validation from a factual inquiry into a **legal qualification exercise**.

---

### 3.3 Legal Effect by Operation of Law

Once validated, a QESC enables the relying party to apply **Article 25(2) eIDAS**, which provides that:

> A qualified electronic signature has the equivalent legal effect of a handwritten signature.
> 

Crucially:

- This effect does **not** depend on contract, agreement, or evidentiary balancing
- The presumption applies **automatically**
- The burden of proof shifts to the party challenging the signature

> Divergence:
> 
> 
> Standard certificates support evidentiary assessment.
> 
> QESCs trigger **statutory legal equivalence**.
> 

---

## 4. What a Qualified Electronic Signature Certificate Proves

When properly validated, a QESC supports all conclusions of a standard certificate **plus additional legal presumptions**:

### 1. **Verified Identity Binding**

The public key was bound to a natural person whose identity was verified at a legally mandated assurance level.

### 2. **Sole Control Assumption**

The law presumes the signature was created using signature creation data under the signatory’s sole control.

### 3. **Issuer Accountability**

The QTSP bears statutory liability for failures in identity verification or certificate management.

### 4. **Legal Equivalence**

Signatures supported by a valid QESC are legally equivalent to handwritten signatures across the EU.

---

## 5. What Changes—and What Does Not

### What Does *Not* Change

- The cryptographic algorithms
- The signature verification math
- The digest comparison logic

### What *Does* Change

- The **legal consequences of validation**
- The **burden of proof**
- The **reliance obligations of courts and authorities**

---

## 6. Conceptual Summary

> A Qualified Electronic Signature Certificate is not a stronger cryptographic object—it is a stronger legal instrument.
> 

It converts:

- Cryptographic verification → legal presumption
- Identity claims → regulated attestations
- Trust policies → statutory obligations

---

# Electronic Signature Certificate vs Qualified Electronic Signature Certificate

### Lifecycle Comparison (eIDAS)

| **Lifecycle Phase** | **Electronic Signature Certificate (Standard)** | **Qualified Electronic Signature Certificate (QESC)** |
| --- | --- | --- |
| **1. Issuer** | Issued by a **Trust Service Provider (TSP)** | Issued **only** by a **Qualified Trust Service Provider (QTSP)** |
| **Issuer Status** | Not necessarily supervised or listed | Supervised by national authority and listed on the **EU Trusted List** |
| **Legal Framework** | Issuer operates under contractual and policy-based trust | Issuer operates under **statutory trust and liability regime** |
|  |  |  |
| **2. Identity Verification (Issuance)** | Identity verification required, but **methods and assurance level may vary** according to issuer policy | Identity verification at **high assurance**, using methods prescribed or recognized by EU law |
| **Identity Assurance** | Contextual, evidentiary | **Legally mandated** |
| **Issuer Liability** | Contractual and tort-based | **Statutory liability** under eIDAS |
|  |  |  |
| **3. Key Binding** | Public key bound to an asserted natural person identity | Public key bound to a **verified** natural person identity |
| **Private Key Control** | No legal presumption of sole control | Legal presumption that signature creation data was under **sole control** of the signatory |
| **QSCD Requirement** | Not required | Required or functionally equivalent |
|  |  |  |
| **4. Certificate Construction** | Must contain required certificate fields and be signed by the issuer | Must satisfy **Annex I eIDAS** requirements and explicitly indicate *qualified* status |
| **Certificate Semantics** | Cryptographically signed attestation of identity–key binding | **Qualified legal attestation** of identity–key binding |
|  |  |  |
| **5. Role During Signing** | Certificate is **passive** during signing | Certificate is **passive** during signing |
| **Cryptographic Difference** | None | None |
| **Key Insight** | Certificate enables interpretation of the signature | Certificate enables **legal qualification** of the signature |
|  |  |  |
| **6. Packaging with Signature** | Embedded or referenced to support verification | Embedded or referenced to preserve **qualified legal context** |
| **Purpose of Inclusion** | Enable identity attribution and trust evaluation | Enable detection of **QES eligibility** |
|  |  |  |
| **7. Cryptographic Verification** | Issuer signature verified; trust chain evaluated | Same cryptographic verification steps |
| **Technical Outcome** | Certificate authenticity confirmed | Certificate authenticity confirmed |
|  |  |  |
| **8. Validation (Core Divergence)** | Relying party performs **evidentiary assessment** | Relying party performs **legal qualification check** |
| **Validation Questions** | Who signed? Was the certificate valid? What weight should this carry? | Was this a qualified certificate issued by a QTSP at the time of signing? |
|  |  |  |
| **9. Legal Effect of Resulting Signature** | No automatic legal equivalence | **Automatic legal equivalence to handwritten signature** |
| **Applicable Rule** | Article 25(1): non-discrimination | **Article 25(2): statutory equivalence** |
| **Burden of Proof** | On party relying on the signature | **Shifts to party challenging the signature** |
|  |  |  |
| **10. Evidentiary Status** | Assessed case-by-case by courts or authorities | Presumed valid **by operation of law** |
| **Judicial Discretion** | High | Significantly constrained |
|  |  |  |
| **11. What the Certificate Ultimately Enables** | Attribution + contextual trust | **Attribution + statutory presumption** |
| **Nature of Instrument** | Technical trust enabler | **Legal trust instrument** |

# Certificate Lifecycle Diagrams

```
================================================================================
CERTIFICATE LIFECYCLE DIAGRAMS (eIDAS) — STANDARD ESC vs QUALIFIED QESC
================================================================================

LEGEND
------
[Actor]          = participant / role
(Artifact)       = data object produced / exchanged
{Check}          = verification / validation step
-->              = message / transfer / dependency
==>              = legal effect / presumption
---              = boundary / phase divider

Key Terms 
----------------------------------------------
ESC   = Electronic Signature Certificate (standard / non-qualified)
QESC  = Qualified Electronic Signature Certificate
TSP   = Trust Service Provider (non-qualified)
QTSP  = Qualified Trust Service Provider (supervised + Trusted List)
ESCD  = Electronic Signature Creation Data (private key, in technical form)
SVD   = Signature Validation Data (public key, used to verify)
DTBS  = Data To Be Signed (document bytes)
CRL   = Certificate Revocation List
OCSP  = Online Certificate Status Protocol
TL    = EU Trusted List
QSCD  = Qualified Signature Creation Device

================================================================================
A) STANDARD ELECTRONIC SIGNATURE CERTIFICATE (ESC) — FULL LIFECYCLE
================================================================================

PHASE 1 — ISSUANCE (Creation of the trust binding; certificate is born)
-----------------------------------------------------------------------

   [Signer / Subject]                        [TSP / CA]
   (Natural Person)                          (Issuer of ESC)
         |                                        |
         | 1. Provide identity evidence           |
         |    - name or pseudonym                |
         |    - ID docs / KYC inputs             |
         |    - internal assurance policy        |
         |-------------------------------------->|
         |                                        |
         | 2. TSP performs identity vetting       |
         |    - method varies by policy          |
         |    - records audit trail              |
         |                                        |
         | 3. Public key association              |
         |    - Signer has ESCD (private key)    |
         |    - Signer provides SVD (public key) |
         |-------------------------------------->|
         |                                        |
         | 4. TSP constructs certificate (ESC)    |
         |    (ESC contains: subject, SVD,        |
         |     validity period, issuer, policy,   |
         |     revocation pointers CRL/OCSP, etc) |
         |                                        |
         | 5. TSP signs the certificate           |
         |    - issuer private key signs ESC      |
         |                                        |
         |<--------------------------------------|
         | 6. Deliver (ESC) to signer             |
         |                                        |

   OUTPUT (Issuance):
   ------------------
   (ESC) = issuer-signed attestation binding SVD(public key) -> Subject identity
   NOTE: ESC itself does not sign documents; it enables later verification/attribution.

PHASE 2 — USAGE (Signing occurs; certificate is packaged, not “used” to sign)
----------------------------------------------------------------------------

   [Signer]                                   [Signature Container]
     |                                        (PAdES/XAdES/CAdES/etc)
     |
     | 7. Prepare DTBS (document bytes)
     |
     | 8. Hash DTBS -> digest (H(DTBS))
     |
     | 9. Sign digest with ESCD (private key)
     |    Signature = Sign(ESCD, H(DTBS))
     |
     | 10. Package artifacts:
     |     - DTBS (or reference)
     |     - Signature
     |     - (ESC) typically embedded
     |----------------------------------------> (Signed Package)

PHASE 3 — RELYING PARTY VALIDATION (Where certificate becomes decisive)
----------------------------------------------------------------------

   [Relying Party / Verifier]                       [Trust Inputs]
   (Court/authority/system/counterparty)            (CA store, policies)
           |
           | 11. Extract signature + (ESC)
           |
           | 12. Cryptographic checks:
           |     {Check A: Verify issuer signature on ESC}
           |       - ensures ESC was issued by stated TSP
           |
           |     {Check B: Build chain to trusted CA store}
           |       - local trust store / enterprise trust
           |
           |     {Check C: Revocation / status check}
           |       - CRL and/or OCSP
           |
           |     {Check D: Temporal validity}
           |       - was cert valid at signing time?
           |
           | 13. Verify signature on document:
           |     - Hash received DTBS -> H'(DTBS)
           |     - Verify(Signature, SVD from ESC, H'(DTBS))
           |
           | 14. Interpret result:
           |     - integrity confirmed if math succeeds
           |     - attribution supported by ESC identity fields
           |
           v

   LEGAL CONSEQUENCE (Standard ESC):
   --------------------------------
   ==> No automatic equivalence to handwritten signature.
   ==> Article 25(1): cannot deny legal effect solely for being electronic.
   ==> Evidentiary weight depends on context + proof + risk profile.

================================================================================
B) QUALIFIED ELECTRONIC SIGNATURE CERTIFICATE (QESC) — FULL LIFECYCLE
================================================================================

PHASE 1 — ISSUANCE (Regulated identity binding; legally “upgrades” the trust)
----------------------------------------------------------------------------

   [Signer / Subject]                         [QTSP / Qualified CA]
   (Natural Person)                           (Supervised + Trusted List)
         |                                         |
         | 1. Provide identity evidence            |
         |    - high-assurance ID process          |
         |    - in-person OR equivalent remote     |
         |---------------------------------------->|
         |                                         |
         | 2. QTSP performs mandated verification  |
         |    - meets eIDAS/implementing acts      |
         |    - documented audit + supervision     |
         |                                         |
         | 3. Key / device assurance (QSCD layer)  |
         |    - ensure ESCD is under sole control  |
         |    - QSCD or equivalent environment     |
         |---------------------------------------->|
         |                                         |
         | 4. QTSP constructs (QESC) meeting Annex I:
         |    (QESC includes: qualified indication,
         |     QTSP identity, subject identity, SVD,
         |     validity, revocation pointers, etc.)
         |                                         |
         | 5. QTSP signs the QESC                  |
         |    - QTSP issuer key signs certificate  |
         |                                         |
         |<----------------------------------------|
         | 6. Deliver (QESC) to signer             |
         |                                         |

   OUTPUT (Issuance):
   ------------------
   (QESC) = QTSP-issued, Annex I compliant certificate binding SVD -> verified person
   NOTE: This is a legal instrument as much as a technical artifact (supervision/liability).

PHASE 2 — USAGE (Signing is cryptographically similar; legal context differs)
----------------------------------------------------------------------------

   [Signer]                                   [Signature Container]
     |                                        (PAdES/XAdES/CAdES/etc)
     |
     | 7. Prepare DTBS (document bytes)
     |
     | 8. Hash DTBS -> digest (H(DTBS))
     |
     | 9. Sign digest with ESCD (private key under sole control)
     |    Signature = Sign(ESCD, H(DTBS))
     |
     | 10. Package artifacts:
     |     - DTBS (or reference)
     |     - Signature
     |     - (QESC) embedded
     |     - often timestamp + validation material (LTV)
     |----------------------------------------> (Qualified Signed Package)

PHASE 3 — RELYING PARTY VALIDATION (Same math; different legal consequences)
---------------------------------------------------------------------------

   [Relying Party / Validator]                  [EU Trust Inputs]
   (Court/authority/system/counterparty)        (EU Trusted List, QTSP status)
           |
           | 11. Extract signature + (QESC)
           |
           | 12. Qualified status checks:
           |     {Check A: Verify issuer signature on QESC}
           |
           |     {Check B: Confirm issuer is a QTSP}
           |       - verify QTSP present on EU Trusted List (TL)
           |       - confirm service type: qualified cert for ESig
           |
           |     {Check C: Revocation / status check}
           |       - CRL and/or OCSP
           |
           |     {Check D: Temporal validity}
           |       - valid at signing time (timestamp often decisive)
           |
           | 13. Verify signature on document:
           |     - Hash received DTBS -> H'(DTBS)
           |     - Verify(Signature, SVD from QESC, H'(DTBS))
           |
           | 14. Interpret result:
           |     - integrity confirmed if math succeeds
           |     - attribution supported by verified identity binding
           |
           v

   LEGAL CONSEQUENCE (Qualified QESC enabling QES):
   ----------------------------------------------
   ==> Article 25(2): when the signature qualifies as a QES,
       it has the equivalent legal effect of a handwritten signature.
   ==> Stronger legal presumption; burden shifts to challenger.
   ==> Courts/authorities must recognize effect across EU.

================================================================================
C) “WHERE THE LEGAL CONSEQUENCES DIVERGE” — QUICK MAP
================================================================================

Issuance Divergence:
-------------------
ESC:  identity vetting depends on issuer policy (variable assurance)
QESC: identity vetting is mandated + supervised (high assurance), Annex I

Validation Divergence:
---------------------
ESC:  relying party evaluates evidentiary weight case-by-case
QESC: relying party confirms QTSP + qualified status via Trusted List;
      legal effect is triggered by statute (Art. 25(2)) when QES conditions met

Crypto Similarity:
-----------------
ESC vs QESC: signature math is the same; the "upgrade" is legal + governance.

================================================================================
END
================================================================================

```