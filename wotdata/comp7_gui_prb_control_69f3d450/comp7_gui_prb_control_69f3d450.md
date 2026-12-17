# comp7.gui.prb_control runtime API

- Module: comp7.gui.prb_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:54Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "absolute_import", 
    "entities", 
    "registerComp7OthersPrbParams", 
    "storages"
  ]
}

### comp7.gui.prb_control.registerComp7OthersPrbParams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/__init__.py", 
    "first_line": 5, 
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

- comp7.gui.prb_control — IMPORTS → comp7.gui.prb_control.entities (Runtime module namespace reference)
- comp7.gui.prb_control — IMPORTS → comp7.gui.prb_control.storages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:54Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
