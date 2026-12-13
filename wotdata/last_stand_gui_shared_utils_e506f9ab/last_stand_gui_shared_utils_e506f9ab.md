# last_stand.gui.shared.utils runtime API

- Module: last_stand.gui.shared.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:40Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "adisp_async", 
    "checkAbilities", 
    "findMarkerEntity", 
    "future_async", 
    "getLSConsumables", 
    "performance_analyzer", 
    "showAbilitiesIncompleteConfirm", 
    "viewvalues"
  ]
}

### last_stand.gui.shared.utils.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.utils.checkAbilities

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.utils.findMarkerEntity

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.utils.getLSConsumables

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.utils.showAbilitiesIncompleteConfirm

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.shared.utils.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- last_stand.gui.shared.utils — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.shared.utils — IMPORTS → last_stand.gui.shared.utils.performance_analyzer (Runtime module namespace reference)
- last_stand.gui.shared.utils — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:40Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
