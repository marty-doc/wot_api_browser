# gui.server_events.cond_formatters.challenges.helpers runtime API

- Module: gui.server_events.cond_formatters.challenges.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:59Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.challenges.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_CONDITION_TEXT_RES", 
    "DEFAULT_CONDITION_TITLE_TEXT_RES", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "_createText", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getRelationValue", 
    "logging", 
    "packDescriptionField", 
    "packTitleField"
  ]
}

### gui.server_events.cond_formatters.challenges.helpers.FORMATTER_IDS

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

### gui.server_events.cond_formatters.challenges.helpers.FormattableField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FormattableField(formatterID, args)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FormattableField object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FormattableField object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.helpers.FormattableField.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

### gui.server_events.cond_formatters.challenges.helpers.FormattableField.formatterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

### gui.server_events.cond_formatters.challenges.helpers._createText

- Kind: function
- Signature: (textRes, defaultRes, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "textRes", 
      "defaultRes"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.server_events.cond_formatters.challenges.helpers.getRelationValue

- Kind: function
- Signature: (condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.helpers.packDescriptionField

- Kind: function
- Signature: (textRes, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textRes"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.helpers.packTitleField

- Kind: function
- Signature: (textRes, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textRes"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.cond_formatters.challenges.helpers.FORMATTER_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.helpers.FormattableField._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.helpers.FormattableField._make (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.helpers.FormattableField._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — DECLARES_PROPERTY → gui.server_events.cond_formatters.challenges.helpers.FormattableField.args (Runtime property descriptor)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — DECLARES_PROPERTY → gui.server_events.cond_formatters.challenges.helpers.FormattableField.formatterID (Runtime property descriptor)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.cond_formatters.challenges.helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:59Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.
