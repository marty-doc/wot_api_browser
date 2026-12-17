# py2to3.moves.time runtime API

- Module: py2to3.moves.time
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:33Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### py2to3.moves.time

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "accept2dyear", 
    "altzone", 
    "asctime", 
    "clock", 
    "ctime", 
    "daylight", 
    "gmtime", 
    "localtime", 
    "mktime", 
    "perf_counter", 
    "sleep", 
    "strftime", 
    "strptime", 
    "struct_time", 
    "time", 
    "timezone", 
    "tzname"
  ]
}

### py2to3.moves.time.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.time.accept2dyear

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### py2to3.moves.time.altzone

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### py2to3.moves.time.asctime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

asctime([tuple]) -> string

Convert a time tuple to a string, e.g. 'Sat Jun 06 16:26:11 1998'.
When the time tuple is not present, current time as returned by localtime()
is used.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "asctime([tuple]) -> string\n\nConvert a time tuple to a string, e.g. 'Sat Jun 06 16:26:11 1998'.\nWhen the time tuple is not present, current time as returned by localtime()\nis used.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.clock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clock() -> floating point number\n\nReturn the CPU time or real time since the start of the process or since\nthe first call to clock().  This has as much precision as the system\nrecords.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.ctime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ctime(seconds) -> string

Convert a time in seconds since the Epoch to a string in local time.
This is equivalent to asctime(localtime(seconds)). When the time tuple is
not present, current time as returned by localtime() is used.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ctime(seconds) -> string\n\nConvert a time in seconds since the Epoch to a string in local time.\nThis is equivalent to asctime(localtime(seconds)). When the time tuple is\nnot present, current time as returned by localtime() is used.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.daylight

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### py2to3.moves.time.gmtime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,
                       tm_sec, tm_wday, tm_yday, tm_isdst)

Convert seconds since the Epoch to a time tuple expressing UTC (a.k.a.
GMT).  When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,\n                       tm_sec, tm_wday, tm_yday, tm_isdst)\n\nConvert seconds since the Epoch to a time tuple expressing UTC (a.k.a.\nGMT).  When 'seconds' is not passed in, convert the current time instead.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.localtime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,
                          tm_sec,tm_wday,tm_yday,tm_isdst)

Convert seconds since the Epoch to a time tuple expressing local time.
When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,\n                          tm_sec,tm_wday,tm_yday,tm_isdst)\n\nConvert seconds since the Epoch to a time tuple expressing local time.\nWhen 'seconds' is not passed in, convert the current time instead.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.mktime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mktime(tuple) -> floating point number

Convert a time tuple in local time to seconds since the Epoch.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mktime(tuple) -> floating point number\n\nConvert a time tuple in local time to seconds since the Epoch.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.perf_counter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clock() -> floating point number\n\nReturn the CPU time or real time since the start of the process or since\nthe first call to clock().  This has as much precision as the system\nrecords.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.sleep

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sleep(seconds)\n\nDelay execution for a given number of seconds.  The argument may be\na floating point number for subsecond precision.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.strftime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strftime(format[, tuple]) -> string

Convert a time tuple to a string according to a format specification.
See the library reference manual for formatting codes. When the time tuple
is not present, current time as returned by localtime() is used.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "strftime(format[, tuple]) -> string\n\nConvert a time tuple to a string according to a format specification.\nSee the library reference manual for formatting codes. When the time tuple\nis not present, current time as returned by localtime() is used.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.strptime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strptime(string, format) -> struct_time

Parse a string to a time tuple according to a format specification.
See the library reference manual for formatting codes (same as strftime()).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "strptime(string, format) -> struct_time\n\nParse a string to a time tuple according to a format specification.\nSee the library reference manual for formatting codes (same as strftime()).", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.struct_time

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

The time value as returned by gmtime(), localtime(), and strptime(), and
 accepted by asctime(), mktime() and strftime().  May be considered as a
 sequence of 9 integers.

 Note that several fields' values are not the same as those defined by
 the C language standard for struct tm.  For example, the value of the
 field tm_year is the actual year, not year - 1900.  See individual
 fields' descriptions for details.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "n_fields", 
    "n_sequence_fields", 
    "n_unnamed_fields", 
    "tm_hour", 
    "tm_isdst", 
    "tm_mday", 
    "tm_min", 
    "tm_mon", 
    "tm_sec", 
    "tm_wday", 
    "tm_yday", 
    "tm_year"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.moves.time.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

### py2to3.moves.time.timezone

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.moves.time.struct_time — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:33Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 1 relationships.
