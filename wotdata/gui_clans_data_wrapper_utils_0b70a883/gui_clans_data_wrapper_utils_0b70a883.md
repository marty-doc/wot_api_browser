# gui.clans.data_wrapper.utils runtime API

- Module: gui.clans.data_wrapper.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:46Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.clans.data_wrapper.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "FieldsCheckerMixin", 
    "LOG_ERROR", 
    "clans_fmts", 
    "conditionFormatter", 
    "fmtDelegat", 
    "fmtNullValue", 
    "fmtUnavailableValue", 
    "fmtZeroDivisionValue", 
    "formatField", 
    "formatString", 
    "getEfficiency", 
    "getTimestamp", 
    "isValueAvailable", 
    "passCensor", 
    "simpleFormatter", 
    "time_utils", 
    "toPercents"
  ]
}

### gui.clans.data_wrapper.utils.FieldsCheckerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.data_wrapper.utils.FieldsCheckerMixin._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.isFieldValid

- Kind: method
- Signature: (self, fieldName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

### gui.clans.data_wrapper.utils.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.conditionFormatter

- Kind: function
- Signature: (formatter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.fmtDelegat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.fmtNullValue

- Kind: function
- Signature: (nullValue=0, dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.fmtUnavailableValue

- Kind: function
- Signature: (fields=(), dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.fmtZeroDivisionValue

- Kind: function
- Signature: (defValue=0, dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.formatField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.formatString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.getEfficiency

- Kind: function
- Signature: (dividend, delimiter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.getTimestamp

- Kind: function
- Signature: (datetimeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.simpleFormatter

- Kind: function
- Signature: (formatter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.data_wrapper.utils.toPercents

- Kind: function
- Signature: (value)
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

- gui.clans.data_wrapper.utils.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.utils.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.utils.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.utils.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.data_wrapper.utils.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.utils — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.clans.data_wrapper.utils — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:46Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 7 relationships.
