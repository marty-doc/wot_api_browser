# gameplay runtime API

- Module: gameplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:42Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gameplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "absolute_import", 
    "blockers", 
    "delegator", 
    "getGameplayConfig", 
    "listeners", 
    "machine", 
    "observers", 
    "states"
  ]
}

### gameplay.getGameplayConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/__init__.py", 
    "first_line": 9, 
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

- gameplay — IMPORTS → gameplay.blockers (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.delegator (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.listeners (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.machine (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.observers (Runtime module namespace reference)
- gameplay — IMPORTS → gameplay.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:42Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 6 relationships.
