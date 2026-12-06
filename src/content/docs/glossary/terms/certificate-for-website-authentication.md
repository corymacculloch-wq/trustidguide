---
title: "Certificate for Website Authentication"
description: "Certificate for Website Authentication is, in the context of eIDAS 2.0, an electronic attestation that makes it possible to authenticate a website and links the website to the natural or legal person to whom the certificate is issued."
section: "Glossary"
draft: false
---

# Certificate for Website Authentication

Short Definition: Certificate for Website Authentication is, in the context of eIDAS 2.0, an electronic attestation that makes it possible to authenticate a website and links the website to the natural or legal person to whom the certificate is issued.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Credential, Trust Services, eIDAS 2.0
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Reviewed
Jurisdiction: EU
Last Reviewed: December 28, 2025
Slug: glossary-certificate-for-website-authentication

# 📘 Quick Overview

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) is an electronic attestation that makes it possible to authenticate a website and link the website to the natural or legal person to whom the certificate is issued.

---

## 🔗 Closely Related Terms

- **TLS / SSL Certificate** — The technical implementation commonly used to authenticate websites using certificates.
- [Trust Services](/glossary/terms/trust-services/) — Website authentication certificates are one of the [Trust Services](/glossary/terms/trust-services/) defined under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- **Qualified Certificate for Website Authentication** — A website authentication certificate issued by a Qualified Trust Service Provider under enhanced requirements.
- **Certificate Authority (CA)** — The entity that technically issues website authentication certificates.
- [Relying Party](/glossary/terms/relying-party/) — The browser or user relying on the [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) to authenticate the website.

## ❌ Common Misunderstandings

### Misconception #1 - Certificate Validates Website Activities

**Misunderstanding:** The certificate confirms that a website's activities are legitimate or that it is being used properly.

**Reality:** The certificate only confirms who operates the website - not how that website is used or whether its activities are legitimate.

### Misconception #2 - Certificate Confirms Website Ownership

**Misunderstanding:** The certificate proves who owns the website in a proprietary sense.

**Reality:** The certificate confirms who operates the website - not necessarily the "owner" of the website in a proprietary sense.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), a [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) is a [Trust Services](/glossary/terms/trust-services/) **output** that links a website to a natural or legal person, enabling users to verify the identity behind a website.

### 🛠 Technical Meaning

Technically, it is a **public-key certificate** used in TLS that binds a domain name to a cryptographic key and is validated during HTTPS connections.

### 💬 Common / Industry Use

Often referred to simply as an **“SSL certificate”** or **“HTTPS certificate,”** regardless of legal qualification status.

## 🧭 Multi-Level Abstraction

### **Concept-level meaning**

A legal and technical mechanism to establish **trust in online services** by authenticating websites.

### **Implementation-level meaning**

An X.509 certificate presented during a TLS handshake to authenticate the server to the client.

### **Instance-level meaning**

A specific certificate installed on a website (e.g., an HTTPS certificate) identifying the site owner.

## 🧑‍💼 Role-Based Meaning

### **Legal actor / regulatory role**

- **Trust Service Provider** (or QTSP, if qualified)
- **Certificate Holder:** Natural or legal person operating the website

### **Technical actor / protocol role**

- **Certificate Authority (CA)** — Issues and signs the certificate
- **Web Server** — Presents the certificate during TLS negotiation

### **Ecosystem actor**

- Website operators
- Browsers and user agents
- Online service providers and platforms

## 🎨 Analogy & Contrasts

A [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) is like a **verified business sign on a storefront**—it tells you who is behind the door before you walk in.

---

# 🟦 Layer 1 - Meaning & Explanation

In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) is an electronic attestation that makes it possible to authenticate a website and link the website to the natural or legal person to whom the certificate is issued.

Rather than authenticating a specific transaction or signature (like [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/) or other certificate), a [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/) authenticates the identity behind the website itself by linking a technical identifier (such as a domain name and cryptographic keys) to an identifiable and legally accountable entity. In doing so, it provides a foundation of trust for online interactions, allowing users to rely on the authenticity of the website before engaging in communication, data exchange, or transactions, and extending the [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) trust framework from individual electronic acts to the broader online environment.

## 🧠 Memory Hook

**Website certificate = “Who runs this site?”**

## 💬 Super Simple Version

It’s a digital proof that shows who owns or operates a website.

## ⭐ Why This Matters

- Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), website authentication certificates are converted from a purely technical artifact to a legally recognized trust service.
- Prevents impersonation and phishing.
- Enables secure HTTPS connections.
- Builds baseline trust in online services.

---

# 🟥 Layer 2 — Legal & Standards References

## 📜 eIDAS / eIDAS 2.0

### **Definition of certificate for website authentication**

[Article 3 (38)](/learn/legal-sources/primary-sources/eidas-2-0/)

**Definition of certificate for website authentication**

‘certificate for website authentication’ means an electronic attestation that makes it possible to authenticate a website and links the website to the natural or legal person to whom the certificate is issued;

<aside>
💡

**Commentary** 

- Significance of Definition
    
    A [Certificate for Website Authentication ](/glossary/terms/certificate-for-website-authentication/)  is an electronic attestation that enables users to verify that a website is genuinely operated by the natural or legal person it claims to represent. Rather than authenticating a specific transaction or signature, the certificate authenticates the identity behind the website itself by linking a technical identifier (such as a domain name and cryptographic keys) to an identifiable and legally accountable entity. In doing so, it provides a foundation of trust for online interactions, allowing users to rely on the authenticity of the website before engaging in communication, data exchange, or transactions, and extending the eIDAS trust framework from individual electronic acts to the broader online environment.
    
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- **X.509 (ITU-T)** — Certificate format
- **ETSI EN 319 411-1 / 411-2** — Policy requirements for website authentication certificates
- **TLS (IETF RFCs)** — Protocol for certificate presentation and validation

---

# 🟨 Layer 3 — Technical Overview - How it Works

Website authentication certificates are used during TLS handshakes to authenticate the server.

## 🔧 Example Architecture

### Process Flow

```
User Browser
    │ initiates HTTPS
    ▼
Website Server
    │ presents certificate
    ▼
Certificate Authority
    │ signature validated
    ▼
Secure Authenticated Connection
```

## 📖 Example / Story

### Simple Example

When you visit your bank's website, your browser checks the website's certificate. The certificate confirms that the website is actually operated by "MyBank Ltd" and not an imposter. This happens automatically - you see a padlock icon in your browser's address bar showing the connection is secure and authenticated.

### Advanced Real-World Example

A qualified trust service provider issues a qualified certificate for website authentication to a government portal providing citizen services. The certificate binds the domain "[services.gov.eu](http://services.gov.eu)" to the legal entity "Ministry of Digital Affairs." When citizens access the portal, their EUDI Wallet can verify not just that the connection is encrypted, but that they are interacting with a legally qualified and supervised government entity. This creates a higher level of assurance than standard commercial certificates, supporting cross-border recognition of the portal's authenticity under the eIDAS 2.0 framework.

---

# 🔎 Continue Learning

---

- [Trust Services](/glossary/terms/trust-services/) - Website authentication certificates are one type of trust service defined under eIDAS 2.0.
- [Electronic Signature Certificate](/glossary/terms/electronic-signature-certificate/) - Another type of certificate that authenticates individual signatures rather than websites.
- [Relying Party](/glossary/terms/relying-party/) - The entity (often a browser or user) that relies on website authentication certificates to verify site identity.
- [Glossary](/glossary/) - Hub for all related terms.
- [Terms](/glossary/) - Structured view of all glossary entries.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).