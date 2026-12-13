# gui.event_boards.event_boards_timer runtime API

- Module: gui.event_boards.event_boards_timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:54Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.event_boards.event_boards_timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "FORMAT_DAY_STR", 
    "FORMAT_EMPTY_STR", 
    "FORMAT_HOUR_STR", 
    "FORMAT_MINUTE_STR", 
    "FORMAT_TODAY_STR", 
    "FORMAT_TOMORROW_STR", 
    "FORMAT_YESTERDAY_STR", 
    "_calculatePeripheryTimeHelper", 
    "_getCurrentUTCTime", 
    "_remainingTimeToEndHelper", 
    "_stringToStruct", 
    "backport", 
    "datetime", 
    "getCurrentUTCTimeTs", 
    "getDayMonthYear", 
    "getFormattedRemainingTime", 
    "getPeripheryTime", 
    "getShortTimeString", 
    "getShortTimeString_ts", 
    "getTimeStampFromDate", 
    "getTimeStatus", 
    "getUpdateStatus_ts", 
    "isCurrentTimeInPeriod", 
    "isPeriodCloseToEnd", 
    "isPeripheryActiveAtCurrentMoment", 
    "time", 
    "time_utils"
  ]
}

### gui.event_boards.event_boards_timer.FORMAT_DAY_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_EMPTY_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_HOUR_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_MINUTE_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_TODAY_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_TOMORROW_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer.FORMAT_YESTERDAY_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.event_boards.event_boards_timer._calculatePeripheryTimeHelper

- Kind: function
- Signature: (baseTimeUTC, primeTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer._getCurrentUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer._remainingTimeToEndHelper

- Kind: function
- Signature: (dtime, isRoundUp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer._stringToStruct

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getCurrentUTCTimeTs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getDayMonthYear

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getFormattedRemainingTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getPeripheryTime

- Kind: function
- Signature: (primeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getShortTimeString

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getShortTimeString_ts

- Kind: function
- Signature: (tsDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getTimeStampFromDate

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getTimeStatus

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.getUpdateStatus_ts

- Kind: function
- Signature: (tsUpdateDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.isCurrentTimeInPeriod

- Kind: function
- Signature: (strStartDate, strEndDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.isPeriodCloseToEnd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.event_boards.event_boards_timer.isPeripheryActiveAtCurrentMoment

- Kind: function
- Signature: (primeTime)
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

- gui.event_boards.event_boards_timer — IMPORTS → datetime (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:31Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 4 relationships.
