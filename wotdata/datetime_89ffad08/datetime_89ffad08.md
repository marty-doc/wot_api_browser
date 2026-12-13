# datetime runtime API

- Module: datetime
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:50Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### datetime

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Fast implementation of the datetime type.

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MAXYEAR", 
    "MINYEAR", 
    "date", 
    "datetime", 
    "datetime_CAPI", 
    "time", 
    "timedelta", 
    "tzinfo"
  ]
}

### datetime.MAXYEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### datetime.MINYEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### datetime.date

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

### datetime.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### datetime.time

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

time([hour[, minute[, second[, microsecond[, tzinfo]]]]]) --> a time object

All arguments are optional. tzinfo may be None, or an instance of
a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "dst", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "replace", 
    "resolution", 
    "second", 
    "strftime", 
    "tzinfo", 
    "tzname", 
    "utcoffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### datetime.timedelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Difference between two datetime values.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "days", 
    "max", 
    "microseconds", 
    "min", 
    "resolution", 
    "seconds", 
    "total_seconds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### datetime.tzinfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Abstract base class for time zone info objects.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "dst", 
    "fromutc", 
    "tzname", 
    "utcoffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- datetime.datetime — INHERITS → datetime.date (Runtime class __bases__)
- datetime.date — INHERITS → __builtin__.object (Runtime class __bases__)
- datetime.timedelta — INHERITS → __builtin__.object (Runtime class __bases__)
- datetime.time — INHERITS → __builtin__.object (Runtime class __bases__)
- datetime.tzinfo — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:50Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
