# dossiers2.ui runtime API

- Module: dossiers2.ui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:22Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### dossiers2.ui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "absolute_import", 
    "achievements", 
    "achieves_init", 
    "init", 
    "layouts", 
    "ui_layouts_init"
  ]
}

### dossiers2.ui.achieves_init

- Kind: function
- Signature: (achievesMappingXmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievesMappingXmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.init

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
    "filename": "scripts/common/dossiers2/ui/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.ui_layouts_init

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
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 211, 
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

- dossiers2.ui — IMPORTS → dossiers2.ui.achievements (Runtime module namespace reference)
- dossiers2.ui — IMPORTS → dossiers2.ui.layouts (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:22Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
