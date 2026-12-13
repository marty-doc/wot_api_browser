# messenger.doc_loaders._xml_helpers runtime API

- Module: messenger.doc_loaders._xml_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:02Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### messenger.doc_loaders._xml_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "SoftException", 
    "XMLCtx", 
    "XMLError", 
    "_convertVector3ToRGB", 
    "absolute_import", 
    "html_translation", 
    "readFloatItem", 
    "readI18nStringItem", 
    "readIntItem", 
    "readItem", 
    "readNoEmptyI18nStr", 
    "readNoEmptyStr", 
    "readRGB", 
    "readRGBItem", 
    "readStringItem", 
    "readUnicodeItem"
  ]
}

### messenger.doc_loaders._xml_helpers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.doc_loaders._xml_helpers.XMLCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders._xml_helpers.XMLCtx.next

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders._xml_helpers.XMLCtx"
}

### messenger.doc_loaders._xml_helpers.XMLCtx.prev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders._xml_helpers.XMLCtx"
}

### messenger.doc_loaders._xml_helpers.XMLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.doc_loaders._xml_helpers._convertVector3ToRGB

- Kind: function
- Signature: (xmlCtx, rgb, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.html_translation

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readFloatItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readI18nStringItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readIntItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readNoEmptyI18nStr

- Kind: function
- Signature: (xmlCtx, section, name, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readNoEmptyStr

- Kind: function
- Signature: (xmlCtx, section, name, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readRGB

- Kind: function
- Signature: (xmlCtx, section, name, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readRGBItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readStringItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders._xml_helpers.readUnicodeItem

- Kind: function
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

- messenger.doc_loaders._xml_helpers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.doc_loaders._xml_helpers.XMLCtx — DECLARES_METHOD → messenger.doc_loaders._xml_helpers.XMLCtx.next (Runtime class dictionary)
- messenger.doc_loaders._xml_helpers.XMLCtx — DECLARES_METHOD → messenger.doc_loaders._xml_helpers.XMLCtx.prev (Runtime class dictionary)
- messenger.doc_loaders._xml_helpers.XMLCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders._xml_helpers.XMLError — INHERITS → soft_exception.SoftException (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:02Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 5 relationships.
