# cgf_events.mechanics_events runtime API

- Module: cgf_events.mechanics_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:10Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### cgf_events.mechanics_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "Vehicular", 
    "absolute_import", 
    "postSightPointerSectorEvent"
  ]
}

### cgf_events.mechanics_events.postSightPointerSectorEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, targetWidth, targetDistance, targetOpacity, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "targetWidth", 
      "targetDistance", 
      "targetOpacity", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/mechanics_events.py", 
    "first_line": 7, 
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

- cgf_events.mechanics_events — IMPORTS → CGF (Runtime module namespace reference)
- cgf_events.mechanics_events — IMPORTS → Vehicular (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:10Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
