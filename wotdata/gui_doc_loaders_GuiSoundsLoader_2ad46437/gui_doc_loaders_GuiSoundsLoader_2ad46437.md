# gui.doc_loaders.GuiSoundsLoader runtime API

- Module: gui.doc_loaders.GuiSoundsLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:00Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.doc_loaders.GuiSoundsLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_GUI_SOUND_BANK", 
    "GuiSoundsLoader", 
    "LOG_WARNING", 
    "ResMgr", 
    "UNKNOWN_SOUND_BANK", 
    "WWISE", 
    "_xml", 
    "absolute_import", 
    "doc_loaders", 
    "typing"
  ]
}

### gui.doc_loaders.GuiSoundsLoader.DEFAULT_GUI_SOUND_BANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTROLS", 
    "CONTROLS_DEFAULT", 
    "CONTROLS_OVERRIDES", 
    "CONTROLS_SCHEMAS", 
    "EFFECTS", 
    "SCHEMA_GROUPS", 
    "SCHEMA_SOUNDS", 
    "XML_PATH", 
    "_GuiSoundsLoader__readControlsSounds", 
    "_GuiSoundsLoader__readEffectsSounds", 
    "getControlSound", 
    "getEffectSound", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getControlSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "controlType", 
      "state", 
      "controlID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiSoundsLoader.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.doc_loaders.GuiSoundsLoader.UNKNOWN_SOUND_BANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — DECLARES_METHOD → gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — DECLARES_METHOD → gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — DECLARES_METHOD → gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getControlSound (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — DECLARES_METHOD → gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.getEffectSound (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — DECLARES_METHOD → gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader.load (Runtime class dictionary)
- gui.doc_loaders.GuiSoundsLoader.GuiSoundsLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiSoundsLoader — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader — IMPORTS → WWISE (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader — IMPORTS → gui.doc_loaders (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader — IMPORTS → items._xml (Runtime module namespace reference)
- gui.doc_loaders.GuiSoundsLoader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:00Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
