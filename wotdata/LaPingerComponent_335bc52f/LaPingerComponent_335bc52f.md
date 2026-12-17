# LaPingerComponent runtime API

- Module: LaPingerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:58Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### LaPingerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "LaPingerComponent", 
    "absolute_import"
  ]
}

### LaPingerComponent.LaPingerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pingMeAndThenJustTouchMe"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### LaPingerComponent.LaPingerComponent.pingMeAndThenJustTouchMe

- Kind: method
- Signature: (self, ip, port, dbID, iterations, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LaPingerComponent.LaPingerComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "ip", 
      "port", 
      "dbID", 
      "iterations", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "la_pinger/scripts/client/LaPingerComponent.py", 
    "first_line": 11, 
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

- LaPingerComponent.LaPingerComponent — DECLARES_METHOD → LaPingerComponent.LaPingerComponent.pingMeAndThenJustTouchMe (Runtime class dictionary)
- LaPingerComponent.LaPingerComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- LaPingerComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:58Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
