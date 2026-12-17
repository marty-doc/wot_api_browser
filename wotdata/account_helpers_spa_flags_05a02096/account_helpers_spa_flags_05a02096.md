# account_helpers.spa_flags runtime API

- Module: account_helpers.spa_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:28Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### account_helpers.spa_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 0, 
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
  "attribute_count": 6, 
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
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPAFlags.getFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPAFlags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPAFlags.synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.spa_flags.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.SPA_ATTRS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "account_helpers.spa_flags.SPA_ATTRS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.strtobool

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.spa_flags.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:46:28Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
