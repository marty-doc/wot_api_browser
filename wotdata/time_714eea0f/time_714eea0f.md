# time runtime API

- Module: time
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:22Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### time

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides various functions to manipulate time values.

There are two standard representations of time.  One is the number
of seconds since the Epoch, in UTC (a.k.a. GMT).  It may be an integer
or a floating point number (to represent fractions of seconds).
The Epoch is system-defined; on Unix, it is generally January 1st, 1970.
The actual value can be retrieved by calling gmtime(0).

The other representation is a tuple of 9 integers giving local time.
The tuple items are:
  year (four digits, e.g. 1998)
  month (1-12)
  day (1-31)
  hours (0-23)
  minutes (0-59)
  seconds (0-59)
  weekday (0-6, Monday is 0)
  Julian day (day in the year, 1-366)
  DST (Daylight Savings Time) flag (-1, 0 or 1)
If the DST flag is 0, the time is given in the regular time zone;
if it is 1, the time is given in the DST time zone;
if it is -1, mktime() should guess based on the date and time.

Variables:

timezone -- difference in seconds between UTC and local standard time
altzone -- difference in  seconds between UTC and local DST time
daylight -- whether local time should reflect DST
tzname -- tuple of (standard time zone name, DST time zone name)

Functions:

time() -- return current time in seconds since the Epoch as a float
clock() -- return CPU time since process start as a float
sleep() -- delay for a number of seconds given as a float
gmtime() -- convert seconds since Epoch to UTC tuple
localtime() -- convert seconds since Epoch to local time tuple
asctime() -- convert time tuple to string
ctime() -- convert time in seconds to string
mktime() -- convert local time tuple to seconds since Epoch
strftime() -- convert time tuple to string according to format specification
strptime() -- parse string to time tuple according to format specification
tzset() -- change the local timezone

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "accept2dyear", 
    "altzone", 
    "asctime", 
    "clock", 
    "ctime", 
    "daylight", 
    "gmtime", 
    "localtime", 
    "mktime", 
    "sleep", 
    "strftime", 
    "strptime", 
    "struct_time", 
    "time", 
    "timezone", 
    "tzname"
  ]
}

### time.accept2dyear

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### time.altzone

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### time.asctime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

asctime([tuple]) -> string

Convert a time tuple to a string, e.g. 'Sat Jun 06 16:26:11 1998'.
When the time tuple is not present, current time as returned by localtime()
is used.

Attributes JSON:
{
  "callable": true
}

### time.clock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

Attributes JSON:
{
  "callable": true
}

### time.ctime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ctime(seconds) -> string

Convert a time in seconds since the Epoch to a string in local time.
This is equivalent to asctime(localtime(seconds)). When the time tuple is
not present, current time as returned by localtime() is used.

Attributes JSON:
{
  "callable": true
}

### time.daylight

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### time.gmtime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,
                       tm_sec, tm_wday, tm_yday, tm_isdst)

Convert seconds since the Epoch to a time tuple expressing UTC (a.k.a.
GMT).  When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "callable": true
}

### time.localtime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,
                          tm_sec,tm_wday,tm_yday,tm_isdst)

Convert seconds since the Epoch to a time tuple expressing local time.
When 'seconds' is not passed in, convert the current time instead.

Attributes JSON:
{
  "callable": true
}

### time.mktime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mktime(tuple) -> floating point number

Convert a time tuple in local time to seconds since the Epoch.

Attributes JSON:
{
  "callable": true
}

### time.sleep

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

Attributes JSON:
{
  "callable": true
}

### time.strftime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strftime(format[, tuple]) -> string

Convert a time tuple to a string according to a format specification.
See the library reference manual for formatting codes. When the time tuple
is not present, current time as returned by localtime() is used.

Attributes JSON:
{
  "callable": true
}

### time.strptime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strptime(string, format) -> struct_time

Parse a string to a time tuple according to a format specification.
See the library reference manual for formatting codes (same as strftime()).

Attributes JSON:
{
  "callable": true
}

### time.struct_time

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
  "attribute_count": 30, 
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

### time.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### time.timezone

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

- time.struct_time — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:50Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 1 relationships.
