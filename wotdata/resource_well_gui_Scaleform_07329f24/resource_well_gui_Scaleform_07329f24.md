# resource_well.gui.Scaleform runtime API

- Module: resource_well.gui.Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:58Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### resource_well.gui.Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "absolute_import", 
    "daapi", 
    "registerResourceWellScaleform", 
    "registerScaleformLobbyPackages"
  ]
}

### resource_well.gui.Scaleform.registerResourceWellScaleform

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
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packages"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 164, 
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

- resource_well.gui.Scaleform — IMPORTS → resource_well.gui.Scaleform.daapi (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:58Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
