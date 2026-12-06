---
title: "Strong User Authentication (SUA)"
description: "Strong User Authentication (SUA) is, in the context of eIDAS 2.0, a strong and confidential form of authentication that relies on two or more independent authentication factors."
section: "Glossary"
draft: false
---

# Strong User Authentication (SUA)

Short Definition: Strong User Authentication (SUA) is, in the context of eIDAS 2.0, a strong and confidential form of authentication that relies on two or more independent authentication factors.
Audience Level: Intermediate
Category: What Flows:  Credentials Evidence and Trust Services
Tags: Access Control, Authentication
Primary Source(s): [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/)
Status: Reviewed
Jurisdiction: EU
Last Reviewed: December 21, 2025
Next Review: June 25, 2026
Slug: glossary-strong-user-authentication
Acronym: SUA

# 📘 Quick Overview

[**Strong User Authentication (SUA)**](/glossary/terms/strong-user-authentication-sua/)  is an authentication method that relies on at least two independent authentication factors from different categories—knowledge, possession, or inherence—designed so that compromising one factor does not compromise the others and that protects the confidentiality of authentication data.

- High-trust logins for regulated services
- Legal benchmark under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) for "strong enough" authentication
- Practical design standard for wallets and other high-risk services

---

## 🔗 Closely Related Terms

- [Authentication](/glossary/terms/authentication/) — The general process of verifying identity; strong user authentication is a specific, higher-assurance form.
- **Multi-Factor Authentication (MFA)** — A broader technical concept; not all MFA qualifies as “strong” under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).
- **User Authentication** — Authentication performed by or on behalf of a natural person.
- [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) — In the context of [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), tools or data used to authenticate users for systems or services.

### 🔍 Difference in One Sentence

Strong user authentication is the subset of user authentication that meets [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) independence and confidentiality requirements - many ordinary multi-factor authentication (MFA) setups do not.

## ❌ Common Misunderstandings

### Misconception #1 - Two passwords qualify

**Misunderstanding:** [**Strong User Authentication (SUA)**](/glossary/terms/strong-user-authentication-sua/) can be satisfied by using two passwords.

**Reality:** Strong authentication requires factors from *different categories* (knowledge, possession, inherence) - not multiple instances of the same type.

### Misconception #2 - All MFA is strong authentication

**Misunderstanding:** Any multi-factor authentication implementation meets the requirements for strong user authentication.

**Reality:** Not all MFA implementations satisfy the independence and confidentiality requirements mandated by [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/).

### Misconception #3 - Guarantees identity verification

**Misunderstanding:** [**Strong User Authentication (SUA)**](/glossary/terms/strong-user-authentication-sua/) verifies a user's real-world identity.

**Reality:** Strong authentication only ensures the *strength* of the authentication process - it does not verify or guarantee the underlying identity of the person being authenticated.

## 🧩 Multiple Meanings

### 🏛 Legal Meaning

Under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/), strong user authentication is a legally defined authentication method requiring multiple independent factors from distinct categories, implemented in a way that preserves confidentiality and resilience.

### 🛠 Technical Meaning

Technically, it is an authentication flow combining independent factors such as a password plus a cryptographic device or biometric, with protections against factor compromise.

### 💬 Common / Industry Use

Often used interchangeably with “MFA” or “2FA,” even when implementations do not meet legal criteria.

## 🧭 Multi-Level Abstraction

### **Concept-level meaning**

A legal and security principle ensuring that user authentication remains reliable even if one factor is compromised.

### **Implementation-level meaning**

An authentication flow combining factors such as passwords, devices, and biometrics, enforced through secure protocols and hardware.

### **Instance-level meaning**

A real login event where a user proves access using, for example, a password and a hardware-bound device.

## 🧑‍💼 Role-Based Meaning

### **Legal actor / regulatory role**

- **Service Provider:** Must implement strong user authentication where required and be able to demonstrate that it was used.
- **User:** Person whose authentication is being assessed - strong user authentication changes their risk of account takeover, not their underlying identity proofing.

### **Technical actor / protocol role**

- **Authenticator:** Device or software generating authentication evidence in a way that keeps factors independent and authentication data confidential.
- **Verifier:** System evaluating authentication factors and recording evidence that strong user authentication occurred.

### **Ecosystem actor**

- Wallet providers
- Banks and financial institutions
- Online service platforms
- Public sector portals

## 🎨 Analogy & Contrasts

Strong user authentication is like needing **both a password and a fingerprint** to enter a secure building - losing one does not grant access. Single-factor authentication checks *one thing*; strong authentication checks *independent things*.

In an EUDI Wallet, strong user authentication is the equivalent of needing both the locked device and the user’s biometric before any high-risk action, such as triggering a qualified electronic signature.

---

# 🟦 Layer 1 - Meaning & Explanation

[**Strong User Authentication (SUA)**](/glossary/terms/strong-user-authentication-sua/)  is an authentication method that relies on at least two independent authentication factors from different categories—knowledge, possession, or inherence—designed so that compromising one factor does not compromise the others and that protects the confidentiality of authentication data.

Strong user authentication makes it harder for attackers to impersonate users by requiring more than one type of proof. It ensures that even if one authentication method is compromised, the system remains secure.

## 🧠 Memory Hook

**Strong = independent + multiple.**

## 💬 Super Simple Version

Strong user authentication means logging in with more than one kind of proof.

## ⭐ Why This Matters

- Reduces fraud and account takeover
- Required in regulated digital identity and financial systems
- Protects sensitive identity and transaction data

---

# 🟥 Layer 2 — Legal & Standards References

## 📜  eIDAS / eIDAS 2.0

### **Definition of** strong user authentication

**Article 3 (51)**

**Definition of strong user authentication**

‘strong user authentication’ means an authentication based on the use of at least two authentication factors from different categories of either knowledge, something only the user knows, possession, something only the user possesses or inherence, something the user is, that are independent, in that the breach of one does not compromise the reliability of the others, and is designed in such a way as to protect the confidentiality of the authentication data;

<aside>
💡

**Commentary**

- The Definition
    
    The concept of [**Strong User Authentication (SUA)**](/glossary/terms/strong-user-authentication-sua/) describes a **heightened form of [Authentication](/glossary/terms/authentication/)** designed to reduce the risk of identity compromise in electronic interactions.
    
    - Two Factors From Different Categories
        
        First, the definition requires the use of **at least two authentication factors from different categories**. These categories are exhaustively listed:
        
        - **knowledge** (something only the user knows, such as a password or PIN),
        - **possession** (something only the user possesses, such as a cryptographic token, smart card, or mobile device), and
        - **inherence** (something the user is, such as biometric characteristics).
            
            The legal significance of this requirement is that authentication must rely on *heterogeneous factors*, not merely multiple instances of the same type. Two passwords, for example, would not satisfy the definition.
            
    - Categories Must be Independent
        
        Second, the factors must be **independent**, meaning that the compromise of one factor must not undermine the reliability of the others. This independence requirement prevents designs in which a single breach—such as malware on a device—automatically exposes all authentication elements. Legally, this reflects a shift from counting factors to **evaluating systemic resilience**.
        
    - Designed to Protect Confidentiality
        
        Third, strong user authentication must be **designed to protect the confidentiality of the authentication data**. This moves the definition beyond a checklist of factors and into system design. Even where multiple factors are used, the authentication process fails to qualify as “strong” if the data associated with those factors (credentials, biometric templates, cryptographic secrets) can be intercepted, replayed, or reused.
        
- Risk Mitigation Standard
    
    Finally, in doctrinal terms, strong user authentication under [eiDAS 2.0](/learn/legal-sources/primary-sources/eidas-2-0/) functions as a **risk-mitigation standard**, not merely a technical option. It sets a legal benchmark for when authentication is sufficiently robust to support high-trust electronic interactions, including those involving electronic identification schemes and regulated trust services. The definition therefore embeds security principles—diversity, independence, and confidentiality—directly into the legal concept of authentication.
    
</aside>

## 🌐 Technical Standards

See [Reference Standards](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- **ISO/IEC 29115** — Entity authentication assurance levels
- **NIST SP 800-63B** — Authentication and lifecycle management
- **FIDO2 / WebAuthn** — Hardware-bound strong authentication mechanisms

---

# 🟨 Layer 3 — Technical Overview - How it Works

Strong user authentication combines independent factors in a single authentication ceremony. For relying parties, what matters is not just how many factors are used, but what evidence the system records that the factors were independent and that authentication data stayed confidential.

## 🔧 Example Architecture

### Diagram - Process flow

```
User
  ├── Knowledge (password / PIN)
  ├── Possession (secure device / token)
  └── Inherence (biometric)
        │
        ▼
Authentication System
        │
        ▼
Access Granted / Denied

```

## 📖 Example / Story

**Simple Example:**

A user logs into a government portal using a password and a one-time code generated on their phone.

**Advanced Example:**

An EUDI Wallet requires device possession (secure element) and biometric verification before the user can trigger a qualified electronic signature remotely.

---

# 🔎 Continue Learning

---

- [Authentication](/glossary/terms/authentication/) - Baseline concept that strong user authentication strengthens.
- [Electronic Identification Means (eID Means)](/glossary/terms/electronic-identification-means-eid-means/) - Tools and data that often rely on strong user authentication.
- [Reference Standards](/learn/reference-standards/) - Technical standards that define and implement strong user authentication.
- [Glossary](/glossary/) - Hub for related legal and technical terms.

---

**© 2025. All rights reserved.** 

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).