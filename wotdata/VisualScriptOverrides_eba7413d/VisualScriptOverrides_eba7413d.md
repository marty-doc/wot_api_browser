# VisualScriptOverrides runtime API

- Module: VisualScriptOverrides
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:17Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### VisualScriptOverrides

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 1, 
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
  "owner_class": "VisualScriptOverrides.VisualScriptOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "planDefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptOverrides.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptOverrides.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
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

- VisualScriptOverrides.VisualScriptOverrides — DECLARES_METHOD → VisualScriptOverrides.VisualScriptOverrides.updateParams (Runtime class dictionary)
- VisualScriptOverrides.VisualScriptOverrides — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptOverrides — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:17Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
