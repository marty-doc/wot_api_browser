# gui.doc_loaders.messages_panel_reader runtime API

- Module: gui.doc_loaders.messages_panel_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:01Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.doc_loaders.messages_panel_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EXPECTED_STYLES", 
    "_cache", 
    "_getDefaultSettings", 
    "_readMessages", 
    "_readSettings", 
    "_readStyles", 
    "absolute_import", 
    "html", 
    "readXML", 
    "resource_helper"
  ]
}

### gui.doc_loaders.messages_panel_reader._getDefaultSettings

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
    "filename": "scripts/client/gui/doc_loaders/messages_panel_reader.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.messages_panel_reader._readMessages

- Kind: function
- Signature: (ctx, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/messages_panel_reader.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.messages_panel_reader._readSettings

- Kind: function
- Signature: (ctx, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/messages_panel_reader.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.messages_panel_reader._readStyles

- Kind: function
- Signature: (ctx, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/messages_panel_reader.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.messages_panel_reader.readXML

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/messages_panel_reader.py", 
    "first_line": 79, 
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

- gui.doc_loaders.messages_panel_reader — IMPORTS → helpers.html (Runtime module namespace reference)
- gui.doc_loaders.messages_panel_reader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:01Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
