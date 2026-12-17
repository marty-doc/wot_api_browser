# gui.doc_loaders.hints_layout runtime API

- Module: gui.doc_loaders.hints_layout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:00Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.doc_loaders.hints_layout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HINTS_LAYOUT_FILE_PATH", 
    "_convertHints", 
    "_hintsLayout", 
    "_readHintsLayouts", 
    "absolute_import", 
    "getLayout", 
    "resource_helper", 
    "text_styles"
  ]
}

### gui.doc_loaders.hints_layout._HINTS_LAYOUT_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.hints_layout._convertHints

- Kind: function
- Signature: (hintsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hintsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/hints_layout.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.hints_layout._hintsLayout

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.doc_loaders.hints_layout._readHintsLayouts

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
    "filename": "scripts/client/gui/doc_loaders/hints_layout.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.hints_layout.getLayout

- Kind: function
- Signature: (layoutName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/hints_layout.py", 
    "first_line": 7, 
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

- gui.doc_loaders.hints_layout — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.doc_loaders.hints_layout — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:00Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
