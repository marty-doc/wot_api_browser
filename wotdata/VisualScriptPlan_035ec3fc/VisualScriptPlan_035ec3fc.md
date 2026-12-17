# VisualScriptPlan runtime API

- Module: VisualScriptPlan
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:17Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### VisualScriptPlan

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "VisualScriptPlan", 
    "absolute_import"
  ]
}

### VisualScriptPlan.VisualScriptPlan

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onDestroy"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptPlan.VisualScriptPlan.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptPlan.VisualScriptPlan", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptPlan.py", 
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

- VisualScriptPlan.VisualScriptPlan — DECLARES_METHOD → VisualScriptPlan.VisualScriptPlan.onDestroy (Runtime class dictionary)
- VisualScriptPlan.VisualScriptPlan — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptPlan — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:17Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
