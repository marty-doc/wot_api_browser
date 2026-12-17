# gui.event_boards.event_boards_timer runtime API

- Module: gui.event_boards.event_boards_timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:08Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.event_boards.event_boards_timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseTimeUTC", 
      "primeTimes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer._getCurrentUTCTime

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
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer._remainingTimeToEndHelper

- Kind: function
- Signature: (dtime, isRoundUp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dtime", 
      "isRoundUp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer._stringToStruct

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getCurrentUTCTimeTs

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
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getDayMonthYear

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getFormattedRemainingTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strEndDate", 
      "isRoundUp"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getPeripheryTime

- Kind: function
- Signature: (primeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "primeTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getShortTimeString

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getShortTimeString_ts

- Kind: function
- Signature: (tsDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tsDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getTimeStampFromDate

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getTimeStatus

- Kind: function
- Signature: (strDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.getUpdateStatus_ts

- Kind: function
- Signature: (tsUpdateDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tsUpdateDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.isCurrentTimeInPeriod

- Kind: function
- Signature: (strStartDate, strEndDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strStartDate", 
      "strEndDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.isPeriodCloseToEnd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "strStartDate", 
      "strEndDate", 
      "percents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.1"
    ], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_timer.isPeripheryActiveAtCurrentMoment

- Kind: function
- Signature: (primeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "primeTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_timer.py", 
    "first_line": 21, 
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

- gui.event_boards.event_boards_timer — IMPORTS → datetime (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.event_boards.event_boards_timer — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:08Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 4 relationships.
