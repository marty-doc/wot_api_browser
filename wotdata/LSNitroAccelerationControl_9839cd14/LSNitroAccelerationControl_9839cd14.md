# LSNitroAccelerationControl runtime API

- Module: LSNitroAccelerationControl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:19Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### LSNitroAccelerationControl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "CommandMapping", 
    "Event", 
    "LSNitroAccelerationControl", 
    "absolute_import"
  ]
}

### LSNitroAccelerationControl.LSNitroAccelerationControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleKey", 
    "onDestroy"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSNitroAccelerationControl.LSNitroAccelerationControl.handleKey

- Kind: method
- Signature: (self, isDown, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSNitroAccelerationControl.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSNitroAccelerationControl.LSNitroAccelerationControl.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSNitroAccelerationControl.py", 
    "first_line": 16, 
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

- LSNitroAccelerationControl.LSNitroAccelerationControl — DECLARES_METHOD → LSNitroAccelerationControl.LSNitroAccelerationControl.handleKey (Runtime class dictionary)
- LSNitroAccelerationControl.LSNitroAccelerationControl — DECLARES_METHOD → LSNitroAccelerationControl.LSNitroAccelerationControl.onDestroy (Runtime class dictionary)
- LSNitroAccelerationControl.LSNitroAccelerationControl — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSNitroAccelerationControl — IMPORTS → BigWorld (Runtime module namespace reference)
- LSNitroAccelerationControl — IMPORTS → CommandMapping (Runtime module namespace reference)
- LSNitroAccelerationControl — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:19Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.
