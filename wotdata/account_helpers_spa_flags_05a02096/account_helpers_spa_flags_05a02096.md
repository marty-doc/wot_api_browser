# account_helpers.spa_flags runtime API

- Module: account_helpers.spa_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:46Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### account_helpers.spa_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "InvalidStringValueException", 
    "SPAFlags", 
    "SPA_ATTRS", 
    "absolute_import", 
    "strtobool", 
    "synchronizeDicts"
  ]
}

### account_helpers.spa_flags.InvalidStringValueException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### account_helpers.spa_flags.SPAFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCountry", 
    "getFlag", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.spa_flags.SPAFlags.getCountry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.getFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPA_ATTRS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ANONYM_RESTRICTED", 
    "GOLFISH_BONUS_APPLIED", 
    "LOGGING_ENABLED", 
    "RSS", 
    "STEAM_ALLOW", 
    "USER_COUNTRY", 
    "toClientAttrs"
  ], 
  "bases": []
}

### account_helpers.spa_flags.SPA_ATTRS.toClientAttrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPA_ATTRS"
}

### account_helpers.spa_flags.strtobool

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.spa_flags.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.spa_flags.InvalidStringValueException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.getCountry (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.getFlag (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.setAccount (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — DECLARES_METHOD → account_helpers.spa_flags.SPAFlags.synchronize (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.spa_flags.SPA_ATTRS — DECLARES_METHOD → account_helpers.spa_flags.SPA_ATTRS.toClientAttrs (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:09Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
