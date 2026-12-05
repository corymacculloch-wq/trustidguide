---
title: "AES Technical Standards"
section: "Learn"
draft: false
---

# AES Technical Standards

The legal definition of an [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/)  is given its practical, technical life by corresponding technical signature standards, primarily **PAdES** and **XAdES**.

These standards, developed by the **European Telecommunications Standards Institute (ETSI)**, ensure that an electronic signature meets the legal requirements of eIDAS (unique link, identification, sole control, integrity check) across different document types. eIDAS 2.0 does not change these standards but confirms their role in the harmonized EU digital landscape.

The [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) is technically implemented via standards like **XAdES, PAdES, CAdES, or ASiC Baseline Profile**, which rely on Public Key Infrastructure (PKI). While these technical standards are not explicitly changed by[eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), the Regulation places a greater emphasis on the **Architecture and Reference Framework (ARF)**, which will guide the technical specifications for all trust services, ensuring that the necessary cryptographic and integrity controls for [Advanced Electronic Signature (AES or AdES)](/glossary/terms/advanced-electronic-signature-aes-or-ades/) are applied uniformly.

### **📄 1. PAdES: PDF Advanced Electronic Signatures**

**PAdES** is the standard designed specifically for **PDF documents** (ISO 32000-1). It is the most common format for human-readable contracts, invoices, and legal documents.

| **Feature** | **Description** | **Legal Significance (AdES)** |
| --- | --- | --- |
| **Document Type** | PDF only. The signature is *embedded* directly within the PDF file structure. | Ensures the signature is visually presented and logically integrated with the human-readable document. |
| **Verification** | Can be viewed and verified using widely available, standard PDF reader software (like Adobe Acrobat Reader). | High accessibility, which is crucial for broad business-to-consumer (B2C) and legal applications. |
| **Long-Term Validation (LTV)** | PAdES is designed for longevity, using profiles like **PAdES-B-LTA** (Long-Term Archive). | Meets the "detectable change" requirement by embedding **all necessary validation data** (certificate chains, revocation status—OCSP/CRL) directly into the PDF. This ensures the signature can be verified decades later, even if the Certificate Authority (CA) or underlying algorithms become obsolete. |
| **Simplicity** | Focuses on simplicity and clarity, ensuring the signed document is self-contained. | Ideal for use cases where the document is the final, visual artifact (e.g., contracts, certificates). |

### **💻 2. XAdES: XML Advanced Electronic Signatures**

**XAdES** is the standard designed for signatures on **XML documents or structured data**. It is primarily used in automated systems and B2B communication where machine-readability and data integration are key.

| **Feature** | **Description** | **Legal Significance (AdES)** |
| --- | --- | --- |
| **Document Type** | Any data object, but the signature itself is wrapped in an XML structure (extends XML-DSig). | Ideal for signing machine-readable data, transactional reports, or complex datasets (e.g., in a SEPA payment). |
| **Flexibility** | Supports **detached signatures**, where the signature data is separate from the signed document, allowing for complex batch signing or signing multiple objects. | Facilitates the "sole control" and "integrity" checks within high-volume, automated processes, making auditing scalable. |
| **Metadata Support** | Excellent support for rich metadata through "Signed Properties" (e.g., signing time, policy identifier, signer's role). | Provides a stronger evidence chain than PAdES for highly technical or regulated transactions where the *context* of the signing is as important as the signature itself. |
| **Long-Term Validation (LTV)** | Also supports LTV via profiles like **XAdES-B-LTA** for archival purposes. | Ensures data integrity over time, crucial for audit trails and regulatory reporting (MiFID II, Basel, etc.). |