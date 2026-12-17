# gui.shared.formatters.plain_text runtime API

- Module: gui.shared.formatters.plain_text
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:48Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.shared.formatters.plain_text

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 6, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.shared.formatters.plain_text.PlainTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "formattableField"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/plain_text.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.plain_text.getDefaultPlainTextFormatters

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
    "filename": "scripts/client/gui/shared/formatters/plain_text.py", 
    "first_line": 8, 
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

- gui.shared.formatters.plain_text.FORMATTER_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text.PlainTextFormatter — DECLARES_METHOD → gui.shared.formatters.plain_text.PlainTextFormatter.getPlainTextFromFormattedField (Runtime class dictionary)
- gui.shared.formatters.plain_text.PlainTextFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.shared.formatters.plain_text — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:48Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
