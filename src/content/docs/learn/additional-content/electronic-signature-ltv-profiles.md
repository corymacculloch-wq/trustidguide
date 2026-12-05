---
title: "Electronic Signature LTV Profiles"
section: "Learn"
draft: false
---

# Electronic Signature LTV Profiles

## **📈 Long-Term Validation (LTV) Profiles: The Key to Trust**

Both PAdES and XAdES define a hierarchy of signature profiles, which determines the level of validation data embedded in the signature. The most important levels for long-term legal trust are:

| **Profile Level** | **Required Content** | **Purpose** |
| --- | --- | --- |
| **B-B (Basic)** | Signature value, signer's certificate reference. | Meets basic AdES requirements. Short-term validity only. |
| **B-T (Time)** | B-B + a **Trusted Time Stamp (TSA)**. | Proves the signature existed at a specific, trustworthy time, preventing repudiation after a certificate expires. |
| **B-LT (Long-Term)** | B-T + all **Verification Data** (certificate chain, revocation lists/OCSP responses). | Allows validation without accessing external, live resources. This is the **minimum recommended standard for archiving**. |
| **B-LTA (Long-Term Archival)** | B-LT + **Archival Time Stamps** applied periodically to the entire package. | Guards against the risk of cryptographic algorithms being broken in the future. The highest level of long-term security, often recommended for QES. |