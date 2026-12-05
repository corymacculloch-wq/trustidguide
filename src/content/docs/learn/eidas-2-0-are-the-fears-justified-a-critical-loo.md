---
title: "eIDAS 2.0 – Are the Fears Justified? A Critical Look at Public Concerns"
section: "Learn"
draft: false
---

# eIDAS 2.0 – Are the Fears Justified? A Critical Look at Public Concerns

# eIDAS 2.0 – Are the Fears Justified? A Critical Look at Public Concerns

The revision of the EU’s framework for digital identity and trust services, often shortened to **eIDAS 2.0**, has triggered a wave of concern. Commentators worry about “digital ID for everything,” surveillance, mandatory wallets, and the security of highly sensitive personal data.

Some of those concerns are grounded in real risks and trade‑offs. Others are based on misunderstandings of what eIDAS 2.0 actually does, or on conflating different initiatives under one label.

This article unpacks the most common perceived issues with eIDAS 2.0, explains where there is a kernel of truth, and separates real design and governance questions from myths.

---

## 1. What eIDAS 2.0 Is – Very Briefly

The original **Electronic Identification, Authentication and Trust Services Regulation (eIDAS)** created an EU‑wide legal framework for:

- Recognizing national electronic identification schemes across borders.
- Trust services such as electronic signatures, electronic seals, timestamps, and website authentication.

**eIDAS 2.0** expands this framework by introducing, among other things:

- The concept of a **European Digital Identity Wallet (EUDI Wallet)** that citizens can use to store and present electronic credentials.
- New types of **electronic attestations of attributes** (for example, professional qualifications, age, or organizational roles).
- Updated rules for trust service providers and supervision.

In simple terms, eIDAS 2.0 creates the legal scaffolding for **cross‑border, high‑assurance digital identity and credentials** in the EU.

---

## 2. The Main Public Perceived Issues

Public commentary usually clusters around a handful of themes:

- **“A unified EU digital ID will enable mass surveillance.”**
- **“Everyone will be forced to use one state digital identity for everything.”**
- **“The wallet will be insecure and easy to hack.”**
- **“Private sector and Big Tech will gain too much access to identity data.”**
- **“The QR codes / credentials will be traceable and link all my activities.”**
- **“This will centralize power in a few providers or a single EU system.”**

Below, each concern is unpacked and then critically assessed.

---

## 3. Concern 1 – “eIDAS 2.0 Enables Mass Surveillance”

### The perception

A common narrative is that:

- A single EU‑level digital identity plus a wallet means that every login, transaction, and credential presentation will be visible to governments.
- This supposedly creates a “central switchboard” where authorities can see a complete, real‑time map of a person’s life.

### What eIDAS 2.0 actually does

From a legal and architectural standpoint, eIDAS 2.0:

- **Defines roles and trust services**, but does not prescribe a single centralized database of identities for the EU.
- Requires **member states to make at least one European Digital Identity Wallet available**, but allows different implementation models.
- Must be implemented in line with **EU data protection law (GDPR)**, which constrains the collection and use of personal data.

In technical and architectural discussions, the EUDI Wallet ecosystem is usually designed on **decentralized or federated principles**:

- Credentials are issued by multiple issuers (states, universities, banks).
- Wallets sit with the holder (for example, on a device or managed service), not inside a single EU‑level silo.
- Verification typically uses **cryptographic proofs**, not constant back‑channel queries to the original issuer.

### Elements of truth

There are real surveillance‑related concerns, but they are **implementation‑ and governance‑dependent**:

- **Metadata** (who presented what, to whom, and when) can be extremely sensitive.
- Even if cryptographic designs avoid revealing more data than necessary, logs at verifiers, wallet providers, and issuers can be used to reconstruct behaviour patterns.
- If a **single state‑controlled wallet provider** or identity broker is used for most critical services, that entity becomes a **powerful observation point**, even without a central data lake.
- Design choices around **identifiers** (for example, persistent identifiers reused across contexts versus pairwise or pseudonymous identifiers) can either **limit or amplify linkability** across sectors.

### Where the perception overreaches

The idea that eIDAS 2.0 **mandates** or **requires** centralised mass surveillance is inaccurate:

- The Regulation itself does not create a single EU identity database.
- Many technical profiles and standards around wallets explicitly aim to **reduce correlatability** (for example, by using selective disclosure or unlinkable identifiers).
- Surveillance risk is more about **how member states and providers implement** wallet infrastructure, log retention, and data sharing, than about the mere existence of an EU‑wide trust framework.

### Critical takeaway

The surveillance risk is real but **not automatic**. It depends on architectural patterns (centralised versus distributed), identifier strategy, logging practices, and legal safeguards. eIDAS 2.0 can be implemented in a way that **minimizes observability**, but it can also be implemented poorly. Public scrutiny should focus on these specifics.

---

## 4. Concern 2 – “One Mandatory Digital Identity for Everything”

### The perception

Another frequent claim is that:

- Every EU resident will be legally forced to obtain and use a digital wallet.
- All interactions with both public and private services will be funneled through a single state‑issued digital identity, replacing all other options.

### What eIDAS 2.0 actually does

At a high level, eIDAS 2.0:

- Requires **member states to offer at least one European Digital Identity Wallet** to natural and legal persons who want one.
- Requires **certain relying parties** (especially those providing important online services) to accept the wallet as a means of identification or attribute proof.
- Sets rules to enable **cross‑border acceptance** of electronic identification and attributes.
- It does **not**, on its own, abolish all other identification methods or mandate that every single transaction uses the wallet.

People can still use other forms of identification where permitted (for example, passports, national eIDs, or other login systems).

### Elements of truth

There are policy choices that can make the wallet **de facto mandatory** in practice:

- If public services, banks, and essential private services **gradually make the wallet the only “high assurance” option**, people may have no realistic alternative.
- Even with formal voluntariness, **social and economic pressure** can make opting out impractical.
- In some countries, **underlying national identity systems** are already quasi‑mandatory; the wallet layers on top of those systems and inherits their practical compulsion.

### Where the perception overreaches

- The Regulation does not literally say, “Every EU citizen must use the wallet for everything.”
- The actual **scope of “important” services** that must accept the wallet is defined through secondary legislation and national transposition, not a blanket rule for “everything everywhere.”

### Critical takeaway

The fear of explicit legal compulsion is overstated, but the risk of **soft compulsion** is very real: if wallets become the only realistic path to essential services, “voluntary” becomes a legal fiction. The meaningful debate is about **choice, alternatives, and non‑discrimination** in access to services.

---

## 5. Concern 3 – “The Wallet Will Be Easy to Hack”

### The perception

People imagine:

- A single app that holds their identity, credentials, and perhaps signing keys.
- If an attacker compromises the wallet, everything is lost: identity theft, fraudulent signing, and far‑reaching consequences.

### What eIDAS 2.0 actually does

On the security side, eIDAS 2.0:

- Requires **high assurance** for wallets, including secure handling of credentials and keys.
- Connects the wallet ecosystem to **trust service providers** and existing standards (for example, those for qualified electronic signatures and seals).
- Will be backed by **detailed technical standards** (for example, ETSI profiles, security certification schemes, and possibly schemes under the EU Cybersecurity Act).

From a technical perspective, many wallet designs:

- Store cryptographic material within **secure hardware or trusted execution environments** where possible.
- Support **backup and recovery** models that separate control and custody, to reduce the impact of device loss.
- Can use **multi‑factor authentication** and risk‑based checks.

### Elements of truth

The concern taps into real risk:

- Any system that **concentrates high‑value credentials** becomes an attractive target.
- Implementation bugs, weak secure‑element usage, or flawed backup flows can lead to **scalable attacks**.
- If wallets are used to create **legally binding electronic signatures**, compromise of signing credentials can have **serious liability and evidential consequences**.

### Where the perception overreaches

Not all identity‑related functions are necessarily anchored in a single set of keys that, if compromised once, doom the holder indefinitely:

- Properly designed wallets can use **per‑issuer or per‑credential keys**, sometimes even **ephemeral keys** for specific presentations.
- Revocation mechanisms, fraud monitoring, and **re‑issuance processes** can limit damage after compromise.
- High‑risk operations can be bound to **strong, user‑present multi‑factor authentication** and policy checks.

### Critical takeaway

Security risk is inherent and significant, but not unique to eIDAS 2.0. The realistic question is whether wallets and associated trust services are held to **strict, enforceable security and certification standards**, and whether their **recovery and incident response** models are robust enough for the legal consequences attached to them.

---

## 6. Concern 4 – “Big Tech and Private Companies Will Gain Too Much Access”

### The perception

Many people worry that eIDAS 2.0 will:

- Hand over state‑verified identities and attributes to large platforms.
- Turn every login or age check into a rich data feed for private companies.

### What eIDAS 2.0 actually does

In the legal framing, eIDAS 2.0:

- Allows **private relying parties** to accept the European Digital Identity Wallet for identification or attribute verification.
- Requires them to use the wallet **only for specific, agreed purposes** and in compliance with data protection law.
- Can, in principle, support **selective disclosure**, where only the necessary attributes (for example, “over 18”) are revealed.

### Elements of truth

The risk is real at the level of **practices and incentives**:

- Many relying parties may prefer to request **more attributes than are strictly necessary**, either for compliance comfort or for business reasons.
- Even when disclosed attributes are minimal, the **fact** that a user interacted with a service via the wallet is itself a data point.
- If wallet flows are embedded into large platforms’ ecosystems, the line between **state identity infrastructure** and **commercial data ecosystems** can blur.

### Where the perception overreaches

- The Regulation does not grant private parties unlimited access to arbitrary identity data.
- There are legal constraints on **purpose limitation, data minimisation, and user consent**.
- Technical profiles can enforce **attribute minimisation** at the protocol level (for example, presentation of a “yes/no” proof rather than a full data set).

### Critical takeaway

The concern is not that eIDAS 2.0 gives private actors free rein, but that **governance, enforcement, and UX design** may fall short of the promise of minimal, privacy‑preserving data sharing. The focus should be on **how easy it is for users to understand and control what they share** and on **how aggressively regulators enforce minimisation rules**.

---

## 7. Concern 5 – “The System Will Let Everyone Link All My Actions”

### The perception

People fear a world in which:

- Every credential presentation (for example, proving age to a website, logging into a bank, or showing a professional ID) uses the same underlying identifier.
- This allows issuers, wallet providers, verifiers, or third parties to **reconstruct a unified behavioural profile**.

### What eIDAS 2.0 and its ecosystem can support

From a technical and standards perspective, the EUDI Wallet ecosystem can support:

- **Pairwise identifiers** – different identifiers per relying party, so that two services cannot easily collude using a single global identifier.
- **Selective disclosure and zero‑knowledge techniques**, where only predicates (for example, “over 18”) are revealed, not the underlying attribute.
- **Credential‑level unlinkability**, depending on the specific credential format and cryptographic scheme chosen.

Some profiles and pilots actively promote these privacy‑preserving patterns.

### Elements of truth

The concern is accurate when:

- Implementations shortcut to **simpler, more correlatable designs**, such as reusing a national ID number across contexts.
- Wallet providers or brokers have visibility into all presentations and use that to **create behavioural profiles**.
- Legal or policy frameworks allow **broad law‑enforcement or intelligence access to logs** without strong safeguards.

### Where the perception overreaches

Technically, linkability is **not inevitable**:

- The ecosystem **can** be built to minimize linkability and enforce pairwise identifiers.
- Properly designed wallet architectures can ensure that **neither the issuer nor a central broker** sees all usage events.
- Linkability is not a property of “having a digital wallet.” It is a property of **identifier design, logging, and data sharing practices**. Public oversight should concentrate on these design decisions and on whether privacy‑preserving options are mandated, not just permitted.

### Critical takeaway

Linkability risk is real, but it is fundamentally a question of **design choices and oversight**. The right standards and supervision can make systematic profiling much harder, while poor choices can make it trivial.

---

## 8. Concern 6 – “This Will Centralize Power in a Few Providers”

### The perception

Critics argue that:

- Only a handful of big vendors or national champions will be able to build compliant wallets and trust services.
- This will concentrate technical knowledge, infrastructure control, and bargaining power in a very small set of actors.

### What eIDAS 2.0 actually does

The Regulation:

- Sets **conformance requirements** for wallets and trust services.
- Envisions **supervision and certification** schemes.
- Leaves room for **multiple wallet providers and trust service providers**, including both public and private actors, as long as they meet requirements.

### Elements of truth

Barriers to entry can be high:

- Achieving the necessary **assurance levels, certifications, and audits** is expensive.
- Integrating with many issuers and verifiers can produce **network‑effects**, favouring early or large providers.
- If a member state chooses a **single national wallet provider**, that provider becomes structurally central.

### Where the perception overreaches

- eIDAS 2.0 does not guarantee or require **monopoly**.
- Member states can allow **multiple certified wallets** and multiple QTSPs to compete.
- EU‑level market and competition law can, in principle, react to **abusive concentration**.

### Critical takeaway

The structural risk is that **security and compliance requirements**, while justified, effectively **favour large incumbents**. The regulatory conversation should include **diversity of providers, interoperability, and portability** of credentials and wallets.

---

## 9. Putting It Together – Where the Real Concerns Lie

When you aggregate these perceived issues and strip away exaggeration, three clusters of **genuine, structural concerns** remain:

- **Privacy and linkability by design**
- **Soft compulsion and inclusion**
- **Governance and accountability**

### Privacy and linkability by design

Key questions include:

- Whether privacy‑preserving architectures and cryptographic techniques are made **mandatory** or just “nice to have.”
- How identifiers are designed and how long logs are retained.
- How easily users can understand and limit what they share.

### Soft compulsion and inclusion

Key questions include:

- Whether people retain **realistic alternatives** for accessing essential services.
- How the system treats those who cannot or will not use wallets.
- Whether economic and social pressure, rather than formal law, makes the wallet functionally unavoidable.

### Governance and accountability

Key questions include:

- Who controls the wallet infrastructure in each member state.
- How independent supervision is in practice.
- How transparent logging, incident response, and auditing are.

---

## 10. How to Read Public Commentary on eIDAS 2.0

When you encounter commentary or criticism, it is useful to ask:

1. **Which threat model is assumed?**
    - Is the concern about:
        - state surveillance,
        - commercial profiling,
        - or loss of autonomy?
    - Many arguments mix all three.
2. **Is this describing the Regulation, an implementation choice, or a political proposal?**
3. **Does the critique acknowledge technical and legal safeguards that exist or could exist?**

A realistic critique should distinguish between:

- **Misunderstandings and worst‑case assumptions** about what the Regulation mandates.
- **Legitimate anxieties** about surveillance, centralization, and security, with adjustable design parameters (for example, identifier type, selective disclosure).
- **Hard constraints** (for example, mandatory logging to a central authority).

---

## 11. Conclusion – A Framework, Not a Fate

Comparing eIDAS 2.0 against an idealized “no digital identity” world can be misleading if, in reality, people are already logged into multiple private identity systems with much weaker safeguards.

The **Regulation enables both better and worse futures**. It can:

- Support **user‑centric, privacy‑preserving digital identity** that simplifies cross‑border life and raises security.
- Or, if implemented and governed poorly, it can create new **dependency and surveillance vectors**.

The text of eIDAS 2.0 does not decide this alone. The decisive factors are:

- National implementation choices.
- Technical standards and reference architectures.
- Supervision, audits, and enforcement.
- How actively civil society, experts, and industry scrutinize real deployments.

For the public, skepticism should not be dismissed. It should be **channeled into precise questions** about design, oversight, and rights – the levers that will determine whether eIDAS 2.0 earns, or undermines, digital trust.

For policymakers, architects, and lawyers, the task is to ask:

> Under eIDAS 2.0, **what specific technical, legal, and governance choices are being made in each country and by each provider, and how do those choices shape trust, risk, and individual autonomy?**
> 

Preserve **meaningful choice and inclusion** for people who cannot or do not want to rely on a single digital identity channel.

Ensure **diverse, accountable providers** and strong supervision.

Make **privacy‑preserving and user‑centric patterns the default**.

---

**© 2025. All rights reserved.**

This work represents the collaborative effort of multiple contributors and authors. For attribution details, please see [About Us](/about-us/).

[Privacy Notice](/learn/eidas-2-0-are-the-fears-justified-a-critical-loo/privacy-notice/)

- Site Navigation
    
    [About Us](/about-us/)
    
    [Glossary](/glossary/)
    
    [Laws](/laws/)
    
    [Learn](/learn/)
    
    [Contact Us](/contact-us/)