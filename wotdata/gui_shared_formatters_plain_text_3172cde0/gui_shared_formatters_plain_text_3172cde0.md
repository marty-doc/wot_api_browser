# gui.shared.formatters.plain_text runtime API

- Module: gui.shared.formatters.plain_text
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:02Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.shared.formatters.plain_text

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FORMATTER_IDS", 
    "PlainTextFormatter", 
    "absolute_import", 
    "formatters", 
    "getDefaultPlainTextFormatters", 
    "text_styles"
  ]
}

### gui.shared.formatters.plain_text.FORMATTER_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.plain_text.PlainTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatters", 
    "getPlainTextFromFormattedField"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.plain_text.PlainTextFormatter.getPlainTextFromFormattedField

- Kind: method
- Signature: (cls, formattableField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.plain_text.PlainTextFormatter"
}

### gui.shared.formatters.plain_text.getDefaultPlainTextFormatters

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

- gui.shared.formatters.plain_text.FORMATTER_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text.PlainTextFormatter — DECLARES_METHOD → gui.shared.formatters.plain_text.PlainTextFormatter.getPlainTextFromFormattedField (Runtime class dictionary)
- gui.shared.formatters.plain_text.PlainTextFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.shared.formatters.plain_text — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:02Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
