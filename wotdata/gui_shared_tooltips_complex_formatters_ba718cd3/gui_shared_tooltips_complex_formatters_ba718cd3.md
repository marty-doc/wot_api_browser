# gui.shared.tooltips.complex_formatters runtime API

- Module: gui.shared.tooltips.complex_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:35Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.complex_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BLOCK_TAGS_MAP", 
    "_TEXT_FORMAT", 
    "_TOOLTIP_KIND", 
    "_doFormatToolTipFromKey", 
    "_doFormatToolTipFromText", 
    "_getFormattedText", 
    "_getTags", 
    "absolute_import", 
    "doFormatData", 
    "doFormatToolTip", 
    "i18n", 
    "makeHtmlString", 
    "stripColorTagDescrTags"
  ]
}

### gui.shared.tooltips.complex_formatters._TEXT_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.complex_formatters._doFormatToolTipFromKey

- Kind: function
- Signature: (tooltipID, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters._doFormatToolTipFromText

- Kind: function
- Signature: (tooltipID, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters._getFormattedText

- Kind: function
- Signature: (text, blockType, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters._getTags

- Kind: function
- Signature: (blockType, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters.doFormatData

- Kind: function
- Signature: (data, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters.doFormatToolTip

- Kind: function
- Signature: (tooltipID, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.complex_formatters.stripColorTagDescrTags

- Kind: function
- Signature: (descr)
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

- gui.shared.tooltips.complex_formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:35Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 1 relationships.
