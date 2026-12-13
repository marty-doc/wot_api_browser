# LSNitroAccelerationControl runtime API

- Module: LSNitroAccelerationControl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:57Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### LSNitroAccelerationControl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 7, 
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
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl"
}

### LSNitroAccelerationControl.LSNitroAccelerationControl.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl"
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

- 2026-12-13T12:33:57Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.
