# messenger.doc_loaders runtime API

- Module: messenger.doc_loaders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:50Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.doc_loaders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MESSENGER_XML_FILE_PATH", 
    "ResMgr", 
    "XMLCtx", 
    "XMLError", 
    "_LOADERS", 
    "_xml_helpers", 
    "absolute_import", 
    "colors_schemes", 
    "html_templates", 
    "load", 
    "settings_set", 
    "user_prefs"
  ]
}

### messenger.doc_loaders.MESSENGER_XML_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.doc_loaders.XMLCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.XMLCtx.next

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.XMLCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/_xml_helpers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.XMLCtx.prev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.XMLCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/_xml_helpers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.XMLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.doc_loaders.load

- Kind: function
- Signature: (messengerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messengerSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/__init__.py", 
    "first_line": 27, 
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

- messenger.doc_loaders.XMLCtx — DECLARES_METHOD → messenger.doc_loaders.XMLCtx.next (Runtime class dictionary)
- messenger.doc_loaders.XMLCtx — DECLARES_METHOD → messenger.doc_loaders.XMLCtx.prev (Runtime class dictionary)
- messenger.doc_loaders.XMLCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.XMLError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- messenger.doc_loaders — IMPORTS → ResMgr (Runtime module namespace reference)
- messenger.doc_loaders — IMPORTS → messenger.doc_loaders._xml_helpers (Runtime module namespace reference)
- messenger.doc_loaders — IMPORTS → messenger.doc_loaders.colors_schemes (Runtime module namespace reference)
- messenger.doc_loaders — IMPORTS → messenger.doc_loaders.html_templates (Runtime module namespace reference)
- messenger.doc_loaders — IMPORTS → messenger.doc_loaders.settings_set (Runtime module namespace reference)
- messenger.doc_loaders — IMPORTS → messenger.doc_loaders.user_prefs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:50Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 10 relationships.
