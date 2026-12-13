# messenger.doc_loaders.colors_schemes runtime API

- Module: messenger.doc_loaders.colors_schemes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:03Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.colors_schemes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true
}

### messenger.doc_loaders.colors_schemes._readColors

- Kind: function
- Signature: (xmlCtx, section, colorsNames, defName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.colors_schemes.load

- Kind: function
- Signature: (xmlCtx, section, messengerSettings)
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

- messenger.doc_loaders.colors_schemes — IMPORTS → messenger.doc_loaders._xml_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:03Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
