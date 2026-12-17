# _strptime runtime API

- Module: _strptime
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:54Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### _strptime

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "IGNORECASE", 
    "LocaleTime", 
    "TimeRE", 
    "_CACHE_MAX_SIZE", 
    "_TimeRE_cache", 
    "_cache_lock", 
    "_calc_julian_from_U_or_W", 
    "_getlang", 
    "_regex_cache", 
    "_strptime", 
    "_strptime_time", 
    "_thread_allocate_lock", 
    "calendar", 
    "datetime_date", 
    "locale", 
    "re_compile", 
    "re_escape", 
    "time"
  ]
}

### _strptime.IGNORECASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _strptime.LocaleTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LocaleTime__calc_am_pm", 
    "_LocaleTime__calc_date_time", 
    "_LocaleTime__calc_month", 
    "_LocaleTime__calc_timezone", 
    "_LocaleTime__calc_weekday", 
    "_LocaleTime__pad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _strptime.LocaleTime._LocaleTime__calc_am_pm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.LocaleTime._LocaleTime__calc_date_time

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.LocaleTime._LocaleTime__calc_month

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.LocaleTime._LocaleTime__calc_timezone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.LocaleTime._LocaleTime__calc_weekday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.LocaleTime._LocaleTime__pad

- Kind: method
- Signature: (self, seq, front)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seq", 
      "front"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.TimeRE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TimeRE__seqToRE", 
    "compile", 
    "pattern"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### _strptime.TimeRE._TimeRE__seqToRE

- Kind: method
- Signature: (self, to_convert, directive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.TimeRE", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "to_convert", 
      "directive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.TimeRE.compile

- Kind: method
- Signature: (self, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.TimeRE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "format"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.TimeRE.pattern

- Kind: method
- Signature: (self, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.TimeRE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "format"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime._CACHE_MAX_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _strptime._TimeRE_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "locale_time", 
      "type": "_strptime.LocaleTime"
    }
  ], 
  "class": "_strptime.TimeRE"
}

### _strptime._calc_julian_from_U_or_W

- Kind: function
- Signature: (year, week_of_year, day_of_week, week_starts_Mon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "year", 
      "week_of_year", 
      "day_of_week", 
      "week_starts_Mon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime._getlang

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime._strptime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data_string", 
      "format"
    ], 
    "code_flags": 67, 
    "defaults": [
      "%a %b %d %H:%M:%S %Y"
    ], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime._strptime_time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data_string", 
      "format"
    ], 
    "code_flags": 67, 
    "defaults": [
      "%a %b %d %H:%M:%S %Y"
    ], 
    "filename": "scripts/common/Lib/_strptime.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime._thread_allocate_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "allocate_lock() -> lock object\n(allocate() is an obsolete synonym)\n\nCreate a new lock object.  See help(LockType) for information about locks.", 
    "kind": "native_callable"
  }
}

### _strptime.datetime_date

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

date(year, month, day) --> date object

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ctime", 
    "day", 
    "fromordinal", 
    "fromtimestamp", 
    "isocalendar", 
    "isoformat", 
    "isoweekday", 
    "max", 
    "min", 
    "month", 
    "replace", 
    "resolution", 
    "strftime", 
    "timetuple", 
    "today", 
    "toordinal", 
    "weekday", 
    "year"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _strptime.re_compile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pattern", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/re.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _strptime.re_escape

- Kind: function
- Signature: (pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pattern"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/re.py", 
    "first_line": 208, 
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

- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__calc_am_pm (Runtime class dictionary)
- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__calc_date_time (Runtime class dictionary)
- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__calc_month (Runtime class dictionary)
- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__calc_timezone (Runtime class dictionary)
- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__calc_weekday (Runtime class dictionary)
- _strptime.LocaleTime — DECLARES_METHOD → _strptime.LocaleTime._LocaleTime__pad (Runtime class dictionary)
- _strptime.LocaleTime — INHERITS → __builtin__.object (Runtime class __bases__)
- _strptime.TimeRE — DECLARES_METHOD → _strptime.TimeRE._TimeRE__seqToRE (Runtime class dictionary)
- _strptime.TimeRE — DECLARES_METHOD → _strptime.TimeRE.compile (Runtime class dictionary)
- _strptime.TimeRE — DECLARES_METHOD → _strptime.TimeRE.pattern (Runtime class dictionary)
- _strptime.TimeRE — INHERITS → __builtin__.dict (Runtime class __bases__)
- _strptime.datetime_date — INHERITS → __builtin__.object (Runtime class __bases__)
- _strptime — EXPOSES_RUNTIME_INSTANCE → _strptime.TimeRE (Instance found in module global namespace)
- _strptime — IMPORTS → calendar (Runtime module namespace reference)
- _strptime — IMPORTS → locale (Runtime module namespace reference)
- _strptime — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:54Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 16 relationships.
