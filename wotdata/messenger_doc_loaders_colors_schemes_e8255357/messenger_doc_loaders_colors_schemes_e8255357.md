# messenger.doc_loaders.colors_schemes runtime API

- Module: messenger.doc_loaders.colors_schemes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:52Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.colors_schemes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readColorScheme", 
    "_readColors", 
    "_xml_helpers", 
    "absolute_import", 
    "load"
  ]
}

### messenger.doc_loaders.colors_schemes._readColorScheme

- Kind: function
- Signature: (xmlCtx, section, colorScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "colorScheme"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/colors_schemes.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.colors_schemes._readColors

- Kind: function
- Signature: (xmlCtx, section, colorsNames, defName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "colorsNames", 
      "defName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/colors_schemes.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.colors_schemes.load

- Kind: function
- Signature: (xmlCtx, section, messengerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "messengerSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/colors_schemes.py", 
    "first_line": 95, 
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

- messenger.doc_loaders.colors_schemes — IMPORTS → messenger.doc_loaders._xml_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:52Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
