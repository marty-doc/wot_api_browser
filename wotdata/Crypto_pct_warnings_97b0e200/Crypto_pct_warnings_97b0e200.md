# Crypto.pct_warnings runtime API

- Module: Crypto.pct_warnings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### Crypto.pct_warnings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ClockRewindWarning", 
    "CryptoDeprecationWarning", 
    "CryptoRuntimeWarning", 
    "CryptoWarning", 
    "DisableShortcut_DeprecationWarning", 
    "GetRandomNumber_DeprecationWarning", 
    "PowmInsecureWarning", 
    "RandomPool_DeprecationWarning", 
    "_warnings"
  ]
}

### Crypto.pct_warnings.ClockRewindWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoRuntimeWarning"
  ]
}

### Crypto.pct_warnings.CryptoDeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.DeprecationWarning", 
    "Crypto.pct_warnings.CryptoWarning"
  ]
}

### Crypto.pct_warnings.CryptoRuntimeWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeWarning", 
    "Crypto.pct_warnings.CryptoWarning"
  ]
}

### Crypto.pct_warnings.CryptoWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### Crypto.pct_warnings.DisableShortcut_DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

### Crypto.pct_warnings.GetRandomNumber_DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

### Crypto.pct_warnings.PowmInsecureWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoRuntimeWarning"
  ]
}

### Crypto.pct_warnings.RandomPool_DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.pct_warnings.ClockRewindWarning — INHERITS → Crypto.pct_warnings.CryptoRuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoDeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoDeprecationWarning — INHERITS → exceptions.DeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoRuntimeWarning — INHERITS → Crypto.pct_warnings.CryptoWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoRuntimeWarning — INHERITS → exceptions.RuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- Crypto.pct_warnings.DisableShortcut_DeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.GetRandomNumber_DeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.PowmInsecureWarning — INHERITS → Crypto.pct_warnings.CryptoRuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.RandomPool_DeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:02Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
