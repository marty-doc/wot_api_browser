# gui.periodic_battles.models runtime API

- Module: gui.periodic_battles.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:33Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.periodic_battles.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ALERTMESSAGE_CONSTANTS", 
    "AlertData", 
    "CONST_CONTAINER", 
    "Enum", 
    "PERIOD_TO_STANDALONE", 
    "PeriodBorder", 
    "PeriodInfo", 
    "PeriodType", 
    "PrimeTime", 
    "PrimeTimeStatus", 
    "R", 
    "ReprInjector", 
    "_logger", 
    "backport", 
    "collapseIntervals", 
    "findFirst", 
    "first", 
    "logging", 
    "makeTooltip", 
    "partial", 
    "text_styles", 
    "time_utils", 
    "typing"
  ]
}

### gui.periodic_battles.models.ALERTMESSAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALERT_MESSAGE_STATE_DEFAULT", 
    "ALERT_MESSAGE_STATE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.AlertData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.AlertData._getAlertLabel

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData._getAlertLabelParams

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData._getTooltip

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData.construct

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData.constructForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.AlertData.packCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

### gui.periodic_battles.models.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

### gui.periodic_battles.models.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.Enum"
}

### gui.periodic_battles.models.PeriodBorder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TECH_FIELD_FMT", 
    "delta", 
    "setTechName", 
    "techData", 
    "timestamp", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.PeriodBorder.delta

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodBorder"
}

### gui.periodic_battles.models.PeriodBorder.setTechName

- Kind: method
- Signature: (self, techName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodBorder"
}

### gui.periodic_battles.models.PeriodInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PeriodInfo__addBorderTechName", 
    "_PeriodInfo__buildDates", 
    "_PeriodInfo__buildDeltas", 
    "_PeriodInfo__buildNames", 
    "borders", 
    "cycleBorderLeft", 
    "cycleBorderRight", 
    "defaultDeltaFormatter", 
    "getVO", 
    "leftCycleBorder", 
    "leftSeasonBorder", 
    "now", 
    "periodType", 
    "primeDelta", 
    "rightCycleBorder", 
    "rightSeasonBorder", 
    "seasonBorderLeft", 
    "seasonBorderRight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__addBorderTechName

- Kind: method
- Signature: (self, border, techName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDates

- Kind: method
- Signature: (self, result, timeFormatter, dateFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDeltas

- Kind: method
- Signature: (self, result, deltaFormatter, bordersDeltas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.defaultDeltaFormatter

- Kind: method
- Signature: (resRoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.leftCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.leftSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.rightCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodInfo.rightSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

### gui.periodic_battles.models.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.periodic_battles.models.PrimeTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAvailability", 
    "getNextPeriodStart", 
    "getPeriodsActiveForTime", 
    "getPeriodsBetween", 
    "hasAnyPeriods"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.PrimeTime.getAvailability

- Kind: method
- Signature: (self, forTime, cycleEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

### gui.periodic_battles.models.PrimeTime.getNextPeriodStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

### gui.periodic_battles.models.PrimeTime.getPeriodsActiveForTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

### gui.periodic_battles.models.PrimeTime.getPeriodsBetween

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

### gui.periodic_battles.models.PrimeTime.hasAnyPeriods

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

### gui.periodic_battles.models.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.periodic_battles.models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.ReprInjector"
}

### gui.periodic_battles.models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.models.ReprInjector"
}

### gui.periodic_battles.models._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.periodic_battles.models.collapseIntervals

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.periodic_battles.models.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.periodic_battles.models.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.periodic_battles.models.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.periodic_battles.models.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.periodic_battles.models.ALERTMESSAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData._getAlertLabel (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData._getTooltip (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData.asDict (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData.construct (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData.constructForVehicle (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — DECLARES_METHOD → gui.periodic_battles.models.AlertData.packCallbacks (Runtime class dictionary)
- gui.periodic_battles.models.AlertData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — DECLARES_METHOD → gui.periodic_battles.models.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.Enum — DECLARES_METHOD → gui.periodic_battles.models.Enum._convert (Runtime class dictionary)
- gui.periodic_battles.models.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PeriodBorder — DECLARES_METHOD → gui.periodic_battles.models.PeriodBorder.delta (Runtime class dictionary)
- gui.periodic_battles.models.PeriodBorder — DECLARES_METHOD → gui.periodic_battles.models.PeriodBorder.setTechName (Runtime class dictionary)
- gui.periodic_battles.models.PeriodBorder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.getVO (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — DECLARES_METHOD → gui.periodic_battles.models.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.periodic_battles.models.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.models.PrimeTime — DECLARES_METHOD → gui.periodic_battles.models.PrimeTime.getAvailability (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime — DECLARES_METHOD → gui.periodic_battles.models.PrimeTime.getNextPeriodStart (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime — DECLARES_METHOD → gui.periodic_battles.models.PrimeTime.getPeriodsActiveForTime (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime — DECLARES_METHOD → gui.periodic_battles.models.PrimeTime.getPeriodsBetween (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime — DECLARES_METHOD → gui.periodic_battles.models.PrimeTime.hasAnyPeriods (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.ReprInjector — DECLARES_METHOD → gui.periodic_battles.models.ReprInjector.simple (Runtime class dictionary)
- gui.periodic_battles.models.ReprInjector — DECLARES_METHOD → gui.periodic_battles.models.ReprInjector.withParent (Runtime class dictionary)
- gui.periodic_battles.models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.periodic_battles.models — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.periodic_battles.models — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.periodic_battles.models — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.periodic_battles.models — IMPORTS → logging (Runtime module namespace reference)
- gui.periodic_battles.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:33Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 50 relationships.
