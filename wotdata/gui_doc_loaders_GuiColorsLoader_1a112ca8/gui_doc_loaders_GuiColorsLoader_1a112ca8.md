# gui.doc_loaders.GuiColorsLoader runtime API

- Module: gui.doc_loaders.GuiColorsLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:18Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.doc_loaders.GuiColorsLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "callable": true
}

### gui.doc_loaders.GuiColorsLoader.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.GuiColorsLoader.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__overrideTags

- Kind: method
- Signature: (self, rootSection, baseHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorScheme

- Kind: method
- Signature: (self, hashh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readColorSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readFilters

- Kind: method
- Signature: (self, section, color_scheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readHash

- Kind: method
- Signature: (self, rootSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readString

- Kind: method
- Signature: (self, section, tagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readTransformSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readVector4

- Kind: method
- Signature: (self, section, tagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader._GuiColorsLoader__readXML

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubScheme

- Kind: method
- Signature: (self, schemeName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.getSubSchemeToFlash

- Kind: method
- Signature: (self, schemeName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
}

### gui.doc_loaders.GuiColorsLoader._GuiColorsLoader.schemasNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiColorsLoader._GuiColorsLoader"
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
  "callable": true
}

### gui.doc_loaders.GuiColorsLoader.load

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 22 relationships.
