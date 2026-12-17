# gui.entitlements.entitlement_common runtime API

- Module: gui.entitlements.entitlement_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:04Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.entitlements.entitlement_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTITLEMENTS", 
    "LOOT_BOX_COUNTER_ENTITLEMENT", 
    "_CONSUMERS", 
    "dependency", 
    "iterConsumers", 
    "typing"
  ]
}

### gui.entitlements.entitlement_common.LOOT_BOX_COUNTER_ENTITLEMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.entitlements.entitlement_common.iterConsumers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlement_common.py", 
    "first_line": 17, 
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

- gui.entitlements.entitlement_common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlement_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:04Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
