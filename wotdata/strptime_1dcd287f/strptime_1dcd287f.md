# _strptime runtime API

- Module: _strptime
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:33Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### _strptime

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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
  "attribute_count": 11, 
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
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.LocaleTime._LocaleTime__calc_date_time

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.LocaleTime._LocaleTime__calc_month

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.LocaleTime._LocaleTime__calc_timezone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.LocaleTime._LocaleTime__calc_weekday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.LocaleTime._LocaleTime__pad

- Kind: method
- Signature: (self, seq, front)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.LocaleTime"
}

### _strptime.TimeRE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "_strptime.TimeRE"
}

### _strptime.TimeRE.compile

- Kind: method
- Signature: (self, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.TimeRE"
}

### _strptime.TimeRE.pattern

- Kind: method
- Signature: (self, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_strptime.TimeRE"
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
  "callable": true
}

### _strptime._getlang

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _strptime._strptime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _strptime._strptime_time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _strptime._thread_allocate_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### _strptime.datetime_date

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

date(year, month, day) --> date object

Attributes JSON:
{
  "attribute_count": 36, 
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
  "callable": true
}

### _strptime.re_escape

- Kind: function
- Signature: (pattern)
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

- 2026-12-12T22:36:59Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 16 relationships.
