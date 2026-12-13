# gui.doc_loaders.blur_loader runtime API

- Module: gui.doc_loaders.blur_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:18Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.doc_loaders.blur_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ResMgr", 
    "XML_PATH", 
    "_PARAMS", 
    "_readAlphaParams", 
    "_readDirection", 
    "_readHorizontalAlphas", 
    "_readHorizontalParams", 
    "_readParams", 
    "_readType", 
    "_readVerticalAlphas", 
    "_readVerticalParams", 
    "_xml", 
    "absolute_import", 
    "readBlurSettings"
  ]
}

### gui.doc_loaders.blur_loader.XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.blur_loader._readAlphaParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readDirection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readHorizontalAlphas

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readHorizontalParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readType

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readVerticalAlphas

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader._readVerticalParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.blur_loader.readBlurSettings

- Kind: function
- Signature: (xmlConfigPath=gui/blur_settings.xml)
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

- gui.doc_loaders.blur_loader — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.doc_loaders.blur_loader — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 2 relationships.
