# helpers.time_utils runtime API

- Module: helpers.time_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:57Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### helpers.time_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "ActivityIntervalsIterator", 
    "BigWorld", 
    "DAYS_IN_YEAR", 
    "DaysAvailabilityIterator", 
    "HALF_HOUR", 
    "HALF_YEAR", 
    "HOURS_IN_DAY", 
    "LOG_CURRENT_EXCEPTION", 
    "MINUTES_IN_HOUR", 
    "MS_IN_SECOND", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "ONE_MINUTE", 
    "ONE_SECOND", 
    "ONE_WEEK", 
    "ONE_YEAR", 
    "Optional", 
    "QUARTER", 
    "QUARTER_HOUR", 
    "SoftException", 
    "THREE_QUARTER_HOUR", 
    "Union", 
    "WEEK_END", 
    "WEEK_START", 
    "WHOLE_DAY_INTERVAL", 
    "_ISO8601_UTC_ONLY_PATTERN", 
    "_TimeCorrector", 
    "_g_instance", 
    "_getTimestampForLocal", 
    "_getTimestampForUTC", 
    "absolute_import", 
    "calendar", 
    "datetime", 
    "getCurrentLocalServerTimestamp", 
    "getCurrentTimestamp", 
    "getDateTimeInLocal", 
    "getDateTimeInUTC", 
    "getDayTimeBoundsForLocal", 
    "getDayTimeBoundsForUTC", 
    "getDayTimeLeft", 
    "getDaysLeftDueDate", 
    "getLocalDelta", 
    "getServerGameDay", 
    "getServerRegionalDaysLeftInGameWeek", 
    "getServerRegionalTime", 
    "getServerRegionalTimeCurrentDay", 
    "getServerRegionalWeekDay", 
    "getServerTimeCurrentDay", 
    "getServerTimeDiffInLocal", 
    "getServerUTCTime", 
    "getTillTimeString", 
    "getTimeDeltaFromNow", 
    "getTimeDeltaFromNowInLocal", 
    "getTimeDeltaTillNow", 
    "getTimeForLocal", 
    "getTimeForUTC", 
    "getTimeLeftFormat", 
    "getTimeStructInLocal", 
    "getTimeStructInUTC", 
    "getTimeTodayForLocal", 
    "getTimeTodayForUTC", 
    "getTimestampByStrDate", 
    "getTimestampFromISO", 
    "getTimestampFromLocal", 
    "getTimestampFromNow", 
    "getTimestampFromUTC", 
    "isFuture", 
    "isPast", 
    "isTimeNextDay", 
    "isTimeThisDay", 
    "isToday", 
    "localToUtcDateTime", 
    "makeLocalServerDatetime", 
    "makeLocalServerTime", 
    "makeServerDatetimeFromLocal", 
    "makeServerTimeFromLocal", 
    "re", 
    "secondsToDays", 
    "secondsToHours", 
    "secondsToHoursNoDays", 
    "secondsToMS", 
    "secondsToMinutes", 
    "secondsToMinutesNoHours", 
    "setTimeCorrection", 
    "time", 
    "timestampToISO", 
    "utcToLocalDatetime"
  ]
}

### helpers.time_utils.ActivityIntervalsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ActivityIntervalsIterator__trySearchValidTimeInterval", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils.ActivityIntervalsIterator._ActivityIntervalsIterator__trySearchValidTimeInterval

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils.ActivityIntervalsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.ActivityIntervalsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils.ActivityIntervalsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.DAYS_IN_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.DaysAvailabilityIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_checkIntervals", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils.DaysAvailabilityIterator._checkIntervals

- Kind: method
- Signature: (self, timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils.DaysAvailabilityIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeStamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.DaysAvailabilityIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils.DaysAvailabilityIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.HALF_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.HALF_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.HOURS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.MINUTES_IN_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.MS_IN_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_WEEK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.QUARTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.QUARTER_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.SoftException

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

### helpers.time_utils.THREE_QUARTER_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.WEEK_END

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.WEEK_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.time_utils._TimeCorrector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TimeCorrector__loginDelta", 
    "_evalTimeCorrection", 
    "serverRegionalTime", 
    "serverUTCTime", 
    "timeCorrection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils._TimeCorrector._TimeCorrector__loginDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils._TimeCorrector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils._TimeCorrector._evalTimeCorrection

- Kind: method
- Signature: (self, serverUTCTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.time_utils._TimeCorrector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverUTCTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils._TimeCorrector.serverRegionalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._TimeCorrector.serverUTCTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._TimeCorrector.timeCorrection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_TimeCorrector__serverLoginUTCTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TimeCorrector__clientLoginTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._getTimestampForLocal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "year", 
      "month", 
      "day", 
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils._getTimestampForUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "year", 
      "month", 
      "day", 
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getCurrentLocalServerTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getCurrentTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDateTimeInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDateTimeInUTC

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDayTimeBoundsForLocal

- Kind: function
- Signature: (timestamp=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDayTimeBoundsForUTC

- Kind: function
- Signature: (timestamp=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDayTimeLeft

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getDaysLeftDueDate

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getLocalDelta

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerGameDay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerRegionalDaysLeftInGameWeek

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerRegionalTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerRegionalTimeCurrentDay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerRegionalWeekDay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerTimeCurrentDay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerTimeDiffInLocal

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTillTimeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "timeValue", 
      "keyNamespace", 
      "isMinutesRoundUp", 
      "sourceStrGenerator", 
      "removeLeadingZeros", 
      "isHoursRoundUp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeDeltaFromNow

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeDeltaFromNowInLocal

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeDeltaTillNow

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeForLocal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "timestamp", 
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeForUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "timestamp", 
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeLeftFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timeLeft", 
      "useMinutes", 
      "useHours"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeStructInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeStructInUTC

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeTodayForLocal

- Kind: function
- Signature: (hour=0, minute=0, second=0, microsecond=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimeTodayForUTC

- Kind: function
- Signature: (hour=0, minute=0, second=0, microsecond=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "hour", 
      "minute", 
      "second", 
      "microsecond"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimestampByStrDate

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimestampFromISO

- Kind: function
- Signature: (timeISO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeISO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimestampFromLocal

- Kind: function
- Signature: (timeStructInLocal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeStructInLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimestampFromNow

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.getTimestampFromUTC

- Kind: function
- Signature: (timeStructInUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeStructInUTC"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.isFuture

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.isPast

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.isTimeNextDay

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.isTimeThisDay

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.isToday

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.localToUtcDateTime

- Kind: function
- Signature: (dateTimeInLocal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateTimeInLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.makeLocalServerDatetime

- Kind: function
- Signature: (serverDatetime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverDatetime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.makeServerDatetimeFromLocal

- Kind: function
- Signature: (localDatetime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "localDatetime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.makeServerTimeFromLocal

- Kind: function
- Signature: (localTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "localTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToDays

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToHours

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToHoursNoDays

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToMS

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "seconds", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1.0"
    ], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToMinutes

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.secondsToMinutesNoHours

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.setTimeCorrection

- Kind: function
- Signature: (serverUTCTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverUTCTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.timestampToISO

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.time_utils.utcToLocalDatetime

- Kind: function
- Signature: (dateTimeInUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateTimeInUTC"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 316, 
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

- helpers.time_utils.ActivityIntervalsIterator — DECLARES_METHOD → helpers.time_utils.ActivityIntervalsIterator._ActivityIntervalsIterator__trySearchValidTimeInterval (Runtime class dictionary)
- helpers.time_utils.ActivityIntervalsIterator — DECLARES_METHOD → helpers.time_utils.ActivityIntervalsIterator.next (Runtime class dictionary)
- helpers.time_utils.ActivityIntervalsIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.time_utils.DaysAvailabilityIterator — DECLARES_METHOD → helpers.time_utils.DaysAvailabilityIterator._checkIntervals (Runtime class dictionary)
- helpers.time_utils.DaysAvailabilityIterator — DECLARES_METHOD → helpers.time_utils.DaysAvailabilityIterator.next (Runtime class dictionary)
- helpers.time_utils.DaysAvailabilityIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.time_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.time_utils._TimeCorrector — DECLARES_METHOD → helpers.time_utils._TimeCorrector._TimeCorrector__loginDelta (Runtime class dictionary)
- helpers.time_utils._TimeCorrector — DECLARES_METHOD → helpers.time_utils._TimeCorrector._evalTimeCorrection (Runtime class dictionary)
- helpers.time_utils._TimeCorrector — DECLARES_PROPERTY → helpers.time_utils._TimeCorrector.serverRegionalTime (Runtime property descriptor)
- helpers.time_utils._TimeCorrector — DECLARES_PROPERTY → helpers.time_utils._TimeCorrector.serverUTCTime (Runtime property descriptor)
- helpers.time_utils._TimeCorrector — DECLARES_PROPERTY → helpers.time_utils._TimeCorrector.timeCorrection (Runtime property descriptor)
- helpers.time_utils._TimeCorrector — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.time_utils — EXPOSES_RUNTIME_INSTANCE → helpers.time_utils._TimeCorrector (Instance found in module global namespace)
- helpers.time_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.time_utils — IMPORTS → calendar (Runtime module namespace reference)
- helpers.time_utils — IMPORTS → datetime (Runtime module namespace reference)
- helpers.time_utils — IMPORTS → re (Runtime module namespace reference)
- helpers.time_utils — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:57Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 19 relationships.
