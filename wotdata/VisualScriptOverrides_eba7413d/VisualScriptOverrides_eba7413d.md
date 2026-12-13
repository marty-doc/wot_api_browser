# VisualScriptOverrides runtime API

- Module: VisualScriptOverrides
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:04Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### VisualScriptOverrides

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "VisualScriptOverrides", 
    "absolute_import", 
    "copy"
  ]
}

### VisualScriptOverrides.VisualScriptOverrides

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptOverrides.VisualScriptOverrides.updateParams

- Kind: method
- Signature: (self, planDefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptOverrides.VisualScriptOverrides"
}

### VisualScriptOverrides.copy

- Kind: function
- Signature: (x)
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

- VisualScriptOverrides.VisualScriptOverrides — DECLARES_METHOD → VisualScriptOverrides.VisualScriptOverrides.updateParams (Runtime class dictionary)
- VisualScriptOverrides.VisualScriptOverrides — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptOverrides — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:04Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
