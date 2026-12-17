# gui.wgnc.xml.format_by_tags runtime API

- Module: gui.wgnc.xml.format_by_tags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:51Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.format_by_tags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "_DateTimeFormatter", 
    "_FloatFormatter", 
    "_GoldFormatter", 
    "_IntegerFormatter", 
    "_LINK_HTML", 
    "_LinkFormatter", 
    "_LocalizationFormatter", 
    "_LongDateFormatter", 
    "_LongTimeFormatter", 
    "_NiceNumberFormatter", 
    "_RE_FLAGS", 
    "_ShortDateFormatter", 
    "_ShortTimeFormatter", 
    "_TagFormatter", 
    "_TimeFormatter", 
    "_ValueFormatter", 
    "_formatters", 
    "backport", 
    "formatText", 
    "i18n", 
    "re"
  ]
}

### gui.wgnc.xml.format_by_tags.LOG_CURRENT_EXCEPTION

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

### gui.wgnc.xml.format_by_tags.LOG_WARNING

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

### gui.wgnc.xml.format_by_tags._DateTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._DateTimeFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._DateTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._FloatFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._FloatFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._FloatFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._GoldFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._GoldFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._GoldFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._IntegerFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._IntegerFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._IntegerFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LINK_HTML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.wgnc.xml.format_by_tags._LinkFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._LinkFormatter._makePattern

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LinkFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LinkFormatter._prepare

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LinkFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LocalizationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._LocalizationFormatter._makePattern

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LocalizationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LocalizationFormatter._prepare

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LocalizationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LongDateFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._LongDateFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LongDateFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._LongTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._LongTimeFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._LongTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._NiceNumberFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._NiceNumberFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._NiceNumberFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._RE_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgnc.xml.format_by_tags._ShortDateFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._ShortDateFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._ShortDateFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._ShortTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._ShortTimeFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._ShortTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._TagFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_compiled", 
    "_makePattern", 
    "_prepare", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.xml.format_by_tags._TagFormatter._makePattern

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._TagFormatter._prepare

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._TagFormatter.format

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLocalTime"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._TimeFormatter._getLocalTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._ValueFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getValue", 
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

### gui.wgnc.xml.format_by_tags._ValueFormatter._getValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._ValueFormatter._makePattern

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags._ValueFormatter._prepare

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.format_by_tags.formatText

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 276, 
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

- gui.wgnc.xml.format_by_tags._DateTimeFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._DateTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._DateTimeFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._FloatFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._FloatFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._FloatFormatter — INHERITS → gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._GoldFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._GoldFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._GoldFormatter — INHERITS → gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._IntegerFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._IntegerFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._IntegerFormatter — INHERITS → gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LinkFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LinkFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LinkFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LinkFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LinkFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LocalizationFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LocalizationFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LongDateFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LongDateFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LongDateFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LongTimeFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._LongTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LongTimeFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._NiceNumberFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._NiceNumberFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._NiceNumberFormatter — INHERITS → gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ShortDateFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._ShortDateFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ShortDateFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ShortTimeFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._ShortTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ShortTimeFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._TagFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._TagFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._TagFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._TagFormatter.format (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._TimeFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._TimeFormatter._getLocalTime (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TimeFormatter — INHERITS → gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ValueFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._ValueFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ValueFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._ValueFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ValueFormatter — DECLARES_METHOD → gui.wgnc.xml.format_by_tags._ValueFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ValueFormatter — INHERITS → gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.wgnc.xml.format_by_tags — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.wgnc.xml.format_by_tags — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:51Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 37 relationships.
