---
title: "PID Alias Technical Standards"
section: "Learn"
draft: false
---

# PID Alias Technical Standards

### W3C / VC Data Model

- PID Alias can be represented as the credential subject identifier or a derived identifier.
- Works with selective disclosure and ZKP mechanisms.

### 🏛 ETSI Standards

- EN 319 412-x describes identity and attribute profiles relevant to aliasing.
- Wallet implementers must follow ETSI rules for pseudonymization and privacy protection.

### 🔑 OpenID4VC / OpenID4VP

- PID Aliases flow inside VP (presentation) protocol messages.
- Relying parties use alias as subject identifier.
- Never reveal underlying PID.

### 🧩 ISO Standards

- ISO/IEC 24760 framework supports pseudonymous identifiers as part of identity management.

### 📝 Version Notes

- Delegated Acts (upcoming) will further standardize PID Alias generation methods.
- Alias anti-correlation requirements may strengthen over time.