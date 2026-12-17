# gui.shared.formatters.date_time runtime API

- Module: gui.shared.formatters.date_time
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:46Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.formatters.date_time

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CURRENT_REALM", 
    "DateTimeFormatsEnum", 
    "R", 
    "SoftException", 
    "_DATE_TIME_FMT_MAP", 
    "_FORMAT_ARGS_DICT", 
    "_FORMAT_REXP", 
    "_MonthFormatKeys", 
    "_R_MONTHS", 
    "_R_REG_DATE", 
    "_R_WEEKDAYS", 
    "_TimeFormatKeys", 
    "_WeekdayFormatKeys", 
    "_expandTimeFmtArguments", 
    "_fallbackArgHandler", 
    "_getRegionalTime", 
    "absolute_import", 
    "backport", 
    "formatTimeString", 
    "getFormattedDateTime", 
    "getRegionalDateTime", 
    "re", 
    "time"
  ]
}

### gui.shared.formatters.date_time.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.formatters.date_time.DateTimeFormatsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.formatters.date_time.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.formatters.date_time._MonthFormatKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABBR", 
    "ABBR_D", 
    "ABBR_S", 
    "FULL", 
    "FULL_D", 
    "FULL_S"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.date_time._TimeFormatKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "FULL", 
    "SHORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.date_time._WeekdayFormatKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ABBR", 
    "FULL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.date_time._expandTimeFmtArguments

- Kind: function
- Signature: (rePattern, fmtStr, customArgsDict, ts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "rePattern", 
      "fmtStr", 
      "customArgsDict", 
      "ts"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.date_time._fallbackArgHandler

- Kind: function
- Signature: (specifier, ts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "specifier", 
      "ts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.date_time._getRegionalTime

- Kind: function
- Signature: (ts, isShort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ts", 
      "isShort"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.date_time.formatTimeString

- Kind: function
- Signature: (fmtStr, ts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fmtStr", 
      "ts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.date_time.getFormattedDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timestamp", 
      "formatString", 
      "isConvertedToLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.date_time.getRegionalDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timestamp", 
      "dateTimeFormat", 
      "isConvertedToLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 138, 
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

- gui.shared.formatters.date_time.DateTimeFormatsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.formatters.date_time.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.formatters.date_time._MonthFormatKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.date_time._TimeFormatKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.date_time._WeekdayFormatKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.date_time — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters.date_time — IMPORTS → re (Runtime module namespace reference)
- gui.shared.formatters.date_time — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:46Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 8 relationships.
