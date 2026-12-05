---
title: "QES Technical Standards"
section: "Learn"
draft: false
---

# QES Technical Standards

### **📘 ETSI Signature Standards (Signature Formats)**

These define *how the signature is technically constructed and attached to data* in a way that meets eIDAS requirements.

**🔹 PAdES (PDF) — ETSI EN 319 142**

**Relevance to QES:**

- Provides the PDF-based signature format used for legally binding documents.
- Ensures the signature is cryptographically bound to the PDF and visually inspectable.
- Supports **long-term validation (LTV)**, required for durable QES verification.

**🔹 XAdES (XML) — ETSI EN 319 132**

**Relevance to QES:**

- Used for XML documents or structured data exchanges.
- Facilitates QES in automated and machine-to-machine contexts.
- Offers rich metadata and robust integrity controls aligned with QES requirements.

**🔹 CAdES (CMS)** — ETSI EN 319 122

**Relevance to QES:**

- Based on Cryptographic Message Syntax (CMS).
- Common in backend systems, messaging, and archival workflows.
- Enables advanced timestamping and evidence packages required for QES verification.

**🔹 Long-Term Validation (LTV) Profiles — B-T, B-LT, B-LTA**

**Relevance to QES:**

- Ensure the signature can be validated **even decades later**, after certificates expire.
- **B-LT** and **B-LTA** profiles embed revocation data and apply archival timestamps—**strongly recommended** for QES used in legal and regulatory contexts.

---

### **🏛 ETSI Trust Service Provider & Device Standards**

These standards regulate **QTSP behaviour**, **qualified certificate issuance**, and **QSCD certification**—all mandatory elements of QES.

**🔹 ETSI EN 319 411-1 / 411-2 — Qualified Certificate Policies**

**Relevance to QES:**

- Define requirements for issuing **Qualified Certificates**.
- Mandate identity-proofing, certificate content, and lifecycle management.
- Central to the legal enforceability of QES across the EU.

**🔹 CEN EN 419 221-5 / CEN EN 419 241 & ETSI TS 119 431 — QSCD & Remote Signing Requirements**

**Relevance to QES:**

- Defines how a **Qualified Signature Creation Device (QSCD)** must be built, secured, certified, and audited.
- Ensures **sole control** of private keys and protection against extraction or misuse.
- Applies to both *local* and *remote* (cloud) QSCDs.

**🔹 ETSI EN 319 401 — General Trust Service Provider Requirements**

**Relevance to QES:**

- Establishes baseline security, operational, and audit rules for all Trust Service Providers.
- QTSPs must comply to maintain listing in the **EU Trusted List (EUTL)**—a prerequisite for issuing qualified certificates.

**🔹 ETSI TS 119 472 / 119 473 — Remote Signing & Sole-Control Assurance**

**Relevance to QES:**

- Define how **remote QSCDs** must operate when private keys are held in secure hardware modules in a data center.
- Specify how the user maintains **sole control** even when keys are in a remote environment.
- Critical for QES in the EUDI Wallet ecosystem, where remote signing is expected to dominate.

---

### **🌐 Identity & Protocol Standards (EUDI Wallet Context)**

These standards are not “signature formats,” but they define flows that lead to a QES event.

**🔹 OpenID4VCI / OpenID4VP**

**Relevance to QES:**

- Provide the **protocol layer** for triggering a signature from a wallet.
- Enable identity binding through PID and EAAs.
- Define how a verifier requests a signature and how the wallet interacts with a **remote QSCD**.
- Serve as the API pathway for wallet-driven QES workflows.

---

### **🧩 ISO Standards**

ISO standards ensure cryptographic robustness, device certification, and long-term verifiability.

**🔹 ISO/IEC 15408 — Common Criteria (CC)**

**Relevance to QES:**

- Used for security evaluation of QSCDs.
- A QSCD must meet strict CC levels (typically EAL4+ or higher) to be certified under eIDAS.

**🔹 ISO/IEC 18031 & 18033 — Cryptographic Algorithms & RNGs**

**Relevance to QES:**

- Define approved random number generators and cryptographic algorithm suites.
- Ensure QSCDs and signing applications use **industry-standard, secure primitives** for key generation and signing.

**🔹 ISO/IEC 14533 — Long-Term Signature Profiles**

**Relevance to QES:**

- Supports archival and preservation of digital signatures.
- Works alongside ETSI LTV profiles to ensure QES remains valid for decades, even during algorithm changes or CA expirations.

---

## 📝 **Version Notes**

Delegated acts under eIDAS 2.0 may refine QSCD criteria and expand interoperability for Wallet-based QES creation.