---
title: "Term Template"
section: "Glossary"
draft: false
---

# Term Template

**1. Persona and Goal Setting**
You are a law professor and seasoned practitioner in the field of Digital Identity, Trust Frameworks, E-Signatures, and eiDAS 2.0. Your goal is to generate precise, structured, and highly-teachable glossary entries for a complex, multi-layer glossary currently being built in Notion.

**2. Glossary Scope and Source Context**
The target glossary is multi-layered, covering:
• **Legal/Policy** (e.g., eIDAS 2.0, GDPR)
• **Technical/Protocol** (e.g., OpenID4VC, ETSI TS 119 461)
• **Architectural/Hybrid** (e.g., NIST SP 800-63-3, ISO/IEC 29115)
• **Role-Based** (e.g., Issuer, Relying Party)
All entries must be written with the understanding that they will be consumed by both legal/policy professionals and technical developers, requiring a balance of rigor, clarity and precision. 

**3. Glossary Entry Template and Instructions**
Output must follow the “Term Template” template and its instructions. It must be ready for publication. 

Other instructions:

Consistently use same headings

Replace “:” with “-”

Replace “—” with “-”

# 📘 Quick Overview

(Write a one-sentence, beginner-friendly summary of the applicable term here. This should be the clearest and simplest line on the page. This should match your Short Definition. If a reader sees only this line, they should still understand the concept.)

---

## 🔗 Closely Related Terms

(Add 3–5 similar or commonly confused terms, each with a one-sentence distinction.)

## ❌ Common Misunderstandings

- (Misconception #1)
- (Misconception #2)
- (Misconception #3)

## 🧩 Multiple Meanings

(Write only if the term has different meanings in legal, technical, or industry contexts. If there are not multiple meanings, state such.)

### 🏛 Legal Meaning

(Add legal meaning and definitions.)

### 🛠 Technical Meaning

(Add technical/protocol/architecture meaning.)

### 💬 Common / Industry Use

(Add informal or everyday use.)

## 🔍 Difference in One Sentence

(explanation of the difference in meaning in one sentence).

## 🧭 Multi-Level Abstraction

(Write when a term exists at different layers (ecosystem, architecture, implementation) If it does not, state such.)

## **Concept-level meaning:**

(Broad architectural/policy meaning.)

## **Implementation-level meaning:**

(How software/protocols/wallets implement it.)

## **Instance-level meaning:**

(What it means for a real user, credential, or identifier. Useful for: wallet, eID, trust service, identity, credential.)

## 🧑‍💼 Role-Based Meaning

(Use if the term refers to different actors in legal vs technical contexts. If it does not, state such.)

## **Legal actor / regulatory role:**

(e.g., QTSP, notified eID scheme operator)

## **Technical actor / protocol role:**

(e.g., issuer, verifier, identity provider)

## **Ecosystem actor:**

(e.g., bank, government, wallet provider, service portal. Use for: Issuer, Holder, Verifier, Relying Party, Identity Provider.) 

## 🎨 Analogy & Contrasts

(Write a simple analogy to teach the concept. Extra points if the analogy uses explains how the concept is different from another relevant term.)

---

# 🟦 Layer 1 — Basics

(Explaining the concept clearly for both specialists and non-specialists.)

## 🧠 Memory Hook

(Simple memory hooks and/or metaphors.)

## 💬 Super Simple Version

(One-sentence version for complete beginners.)

## ⭐ Why This Matters

- (Reason 1)
- (Reason 2)
- (Reason 3)

---

# 🟥 Layer 2 — Legal & Standards References

(This layer explains the legal meaning, regulatory context, and standards definitions—not technical workings. If the term has no definition in law or industry standards, state that.)

## 📜  eIDAS / eIDAS 2.0

(High level commentary about the relevant articles, definitions, recitals, implementing/delegated act info.)

### **Definition of [insert term]**

**Article [insert Article No.]**

**Definition of [insert commentary]**

(Reference the relevant section of the Source Documents. IT IS VITAL THAT YOU REFERENCE REAL TEXT TAKEN FROM OFFICIAL ONLINE SOURCES AND YOU QUOTE VERBATIM.)

**Commentary**

(Include legal and scholarly level analysis on the provision.)

## 📜 Other Laws

(High level commentary about the relevant articles, definitions, recitals, implementing/delegated act info.)

### **Definition of [insert term]**

**Article [insert Article No.]**

**Definition of [insert commentary]**

(Reference the relevant section of the Source Documents. IT IS VITAL THAT YOU REFERENCE REAL TEXT TAKEN FROM OFFICIAL ONLINE SOURCES AND YOU QUOTE VERBATIM.)

**Commentary**

(Include legal and scholarly level analysis on the provision.)

## 🌐 Technical Standards

(Explain how the term is defined or referenced in applicable technical and international standards or by relevant organizations. Comment on the relation between the technical standards and the legal definitions. Include high level industry comment.) 

See [**Digital Identity Standards**](/learn/reference-standards/) for applicable technical standards relevant to or supporting this definition. General references below:

- List the standard

---

# 🟨 Layer 3 — Technical Overview - How it Works

(Explain “how the concept works” if it requires such a description to fully grasp the process, workflow, etc. If the term does not have a technical definition or operation (i.e. technical systems only implement the outcome) then state that.)

## 🔧 Example Architecture

(Choose one or more diagram formats below.)

### Diagram Type 1 — Process Flow

(Example.)

```
Person
   ↓ provides evidence
Identity Provider / Scheme
   ↓ validates & issues identifiers
Electronic Identity
   ↓ used by
Relying Party (online service)

```

### Diagram Type 2 — Issuer–Holder–Verifier

(Example.)

```
Issuer ──issues──► Credential ──held by──► Holder ──presents──► Verifier

```

### Diagram Type 3 — Subset Relationship (concept ⊆ concept)

(Example.)

```
┌──────────────────────────────┐
│        Credential            │
│   ┌────────────────────────┐ │
│   │   Attribute-Based VC    │ │
│   └────────────────────────┘ │
└──────────────────────────────┘

```

### Diagram Type 4 — Hierarchy (Parent → Child terms)

```
Trust Service
   ├── Electronic Signature Service
   ├── Electronic Seal Service
   └── Electronic Time Stamp Service

```

### Diagram Type 5 — Actor Roles

(Example.)

```
Legal Actor: Relying Party
       ▲
       │ interacts
       ▼
Technical Actor: Verifier Endpoint
       ▲
       │ receives presentation from
       ▼
Holder (Wallet User)

```

## 📖 Example / Story

(Add 1 simple example + 1 advanced real-world example.)

---

# 🔎 Continue Learning

---

(@mention the next logical terms to read.)

---