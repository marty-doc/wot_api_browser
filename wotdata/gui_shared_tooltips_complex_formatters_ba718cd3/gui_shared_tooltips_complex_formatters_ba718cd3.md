# gui.shared.tooltips.complex_formatters runtime API

- Module: gui.shared.tooltips.complex_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:49Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.complex_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tooltipID", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters._doFormatToolTipFromText

- Kind: function
- Signature: (tooltipID, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tooltipID", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters._getFormattedText

- Kind: function
- Signature: (text, blockType, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "text", 
      "blockType", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters._getTags

- Kind: function
- Signature: (blockType, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "blockType", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters.doFormatData

- Kind: function
- Signature: (data, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters.doFormatToolTip

- Kind: function
- Signature: (tooltipID, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tooltipID", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/complex_formatters.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.complex_formatters.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.complex_formatters.stripColorTagDescrTags

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 100, 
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

- gui.shared.tooltips.complex_formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:49Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 1 relationships.
