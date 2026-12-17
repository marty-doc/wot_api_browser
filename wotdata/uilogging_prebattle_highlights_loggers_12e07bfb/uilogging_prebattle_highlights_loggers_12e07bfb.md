# uilogging.prebattle_highlights.loggers runtime API

- Module: uilogging.prebattle_highlights.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:03Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### uilogging.prebattle_highlights.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FEATURE", 
    "MetricsLogger", 
    "NamedTuple", 
    "PBHViewingLogInfo", 
    "PrebattleHighlightsEventLogger", 
    "PrebattleHighlightsLogAction", 
    "PrebattleHighlightsLogKeys", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_logger", 
    "absolute_import", 
    "json", 
    "logging"
  ]
}

### uilogging.prebattle_highlights.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.prebattle_highlights.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.prebattle_highlights.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PBHViewingLogInfo(sequence_layer, historical_level, was_historical_compliance)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "historical_level", 
    "sequence_layer", 
    "was_historical_compliance"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PBHViewingLogInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PBHViewingLogInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.historical_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.sequence_layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.was_historical_compliance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logSkipViewingEvent", 
    "logStartViewingAction", 
    "logStopViewingAction", 
    "logUnfocusClientEvent", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logSkipViewingEvent

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStartViewingAction

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStopViewingAction

- Kind: method
- Signature: (self, viewStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logUnfocusClientEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COLLAPSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ESC", 
    "FULLY_VIEWED", 
    "NOT_ENOUGH_TIME", 
    "PBH", 
    "PBH_OUT_OF_FOCUS", 
    "SETTINGS_HISTORICAL", 
    "SETTINGS_PBH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.prebattle_highlights.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.prebattle_highlights.loggers.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### uilogging.prebattle_highlights.loggers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.prebattle_highlights.loggers.MetricsLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._asdict (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._make (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._replace (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_PROPERTY → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.historical_level (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_PROPERTY → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.sequence_layer (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — DECLARES_PROPERTY → uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.was_historical_compliance (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logSkipViewingEvent (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStartViewingAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStopViewingAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logUnfocusClientEvent (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — DECLARES_METHOD → uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.reset (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.prebattle_highlights.loggers — IMPORTS → json (Runtime module namespace reference)
- uilogging.prebattle_highlights.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:03Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 23 relationships.
