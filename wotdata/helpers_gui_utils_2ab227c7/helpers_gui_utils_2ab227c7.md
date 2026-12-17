# helpers.gui_utils runtime API

- Module: helpers.gui_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:31Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### helpers.gui_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GUI", 
    "Math", 
    "absolute_import", 
    "buildTexMapping", 
    "division", 
    "hexARGBToRGBAFloatColor", 
    "pixToClipVector2", 
    "setAnchor", 
    "setPixMode"
  ]
}

### helpers.gui_utils.buildTexMapping

- Kind: function
- Signature: (texCoords, texSize, fullTexSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "texCoords", 
      "texSize", 
      "fullTexSize"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.gui_utils.hexARGBToRGBAFloatColor

- Kind: function
- Signature: (hexColor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hexColor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.gui_utils.pixToClipVector2

- Kind: function
- Signature: (pixVector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pixVector"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.gui_utils.setAnchor

- Kind: function
- Signature: (component, hor, vert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "component", 
      "hor", 
      "vert"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.gui_utils.setPixMode

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 18, 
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

- helpers.gui_utils — IMPORTS → GUI (Runtime module namespace reference)
- helpers.gui_utils — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:31Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
