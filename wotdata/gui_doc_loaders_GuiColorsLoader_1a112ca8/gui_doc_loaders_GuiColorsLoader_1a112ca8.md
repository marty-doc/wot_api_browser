# gui.doc_loaders.GuiColorsLoader runtime API

- Module: gui.doc_loaders.GuiColorsLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:59Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.doc_loaders.GuiColorsLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COLOR_BLIND_SUB_SCHEME", 
    "DEFAULT_SUB_SCHEME", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "_GuiColorsLoader", 
    "_g_instance", 
    "_xml", 
    "absolute_import", 
    "listitems", 
    "load"
  ]
}

### gui.doc_loaders.GuiColorsLoader.COLOR_BLIND_SUB_SCHEME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.GuiColorsLoader.DEFAULT_SUB_SCHEME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.GuiColorsLoader.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.doc_loaders.GuiColorsLoader.LOG_WARNING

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

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ADJUST", 
    "ALIAS", 
    "COLOR_BLIND_TAG", 
    "DEFAULTS", 
    "DEFAULT_ADJUST_OFFSET", 
    "DEFAULT_ALIAS_COLOR", 
    "DEFAULT_COLOR_OFFSET", 
    "DEFAULT_RGBA_COLOR", 
    "DEFAULT_SCHEME", 
    "DEFAULT_TAG", 
    "DEFAULT_TRANSFORM_COLOR_MULT", 
    "DEFAULT_TRANSFORM_COLOR_OFFSET", 
    "GROUP", 
    "MULT", 
    "OFFSET", 
    "RGBA", 
    "STRING_NAMES", 
    "TRANSFORM", 
    "VECTOR4_NAMES", 
    "XML_PATH", 
    "_GuiColorsLoader__initColorScheme", 
    "_GuiColorsLoader__overrideTags", 
    "_GuiColorsLoader__readColorScheme", 
    "_GuiColorsLoader__readColorSection", 
    "_GuiColorsLoader__readFilters", 
    "_GuiColorsLoader__readHash", 
    "_GuiColorsLoader__readString", 
    "_GuiColorsLoader__readTransformSection", 
    "_GuiColorsLoader__readVector4", 
    "_GuiColorsLoader__readXML", 
    "clear", 
    "getColorScheme", 
    "getSubScheme", 
    "getSubSchemeToFlash", 
    "items", 
    "load", 
    "schemasNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__initColorScheme

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__overrideTags

- Kind: method
- Signature: (self, rootSection, baseHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootSection", 
      "baseHash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorScheme

- Kind: method
- Signature: (self, hashh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hashh"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readFilters

- Kind: method
- Signature: (self, section, color_scheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "color_scheme"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readHash

- Kind: method
- Signature: (self, rootSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readString

- Kind: method
- Signature: (self, section, tagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "tagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readTransformSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readVector4

- Kind: method
- Signature: (self, section, tagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "tagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readXML

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubScheme

- Kind: method
- Signature: (self, schemeName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schemeName", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubSchemeToFlash

- Kind: method
- Signature: (self, schemeName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schemeName", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.schemasNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader._g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiColorsLoader__colors", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiColorsLoader.load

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
    "filename": "scripts/client/gui/doc_loaders/GuiColorsLoader.py", 
    "first_line": 283, 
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

- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__initColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__overrideTags (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorSection (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readFilters (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readHash (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readString (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readTransformSection (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readVector4 (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readXML (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.clear (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getColorScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubScheme (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubSchemeToFlash (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.items (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.load (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — DECLARES_METHOD → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.schemasNames (Runtime class dictionary)
- gui.doc_loaders.GuiColorsLoader._GuiColorsLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiColorsLoader — EXPOSES_RUNTIME_INSTANCE → gui.doc_loaders.GuiColorsLoader._GuiColorsLoader (Instance found in module global namespace)
- gui.doc_loaders.GuiColorsLoader — IMPORTS → Math (Runtime module namespace reference)
- gui.doc_loaders.GuiColorsLoader — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.doc_loaders.GuiColorsLoader — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:59Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 22 relationships.
