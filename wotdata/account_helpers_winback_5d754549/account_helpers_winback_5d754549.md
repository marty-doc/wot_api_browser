# account_helpers.winback runtime API

- Module: account_helpers.winback
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:30Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### account_helpers.winback

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AccountCommands", 
    "Winback", 
    "absolute_import", 
    "typing"
  ]
}

### account_helpers.winback.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "turnOffBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.winback.Winback.turnOffBattles

- Kind: method
- Signature: (self, reason, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.winback.Winback", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/winback.py", 
    "first_line": 19, 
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

- account_helpers.winback.Winback — DECLARES_METHOD → account_helpers.winback.Winback.turnOffBattles (Runtime class dictionary)
- account_helpers.winback.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.winback — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.winback — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:30Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
