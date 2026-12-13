# season_common runtime API

- Module: season_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:48Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### season_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Any", 
    "CycleStatus", 
    "Dict", 
    "GameSeason", 
    "GameSeasonCycle", 
    "List", 
    "Optional", 
    "absolute_import", 
    "cmp", 
    "getActiveCycleConfig", 
    "getActiveSeasonCycleID", 
    "getAllSeasonCycleInfos", 
    "getCurrentSeasonNumber", 
    "getDateFromCycleID", 
    "getDateFromSeasonID", 
    "getLastActiveSeasonID", 
    "getSeason", 
    "getSeasonCycleInfo", 
    "getSeasonData", 
    "getSeasonNumber", 
    "isWithinSeasonTime", 
    "namedtuple", 
    "time"
  ]
}

### season_common.CycleStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CURRENT", 
    "FUTURE", 
    "PAST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### season_common.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### season_common.GameSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_buildCycle", 
    "_buildCycles", 
    "getAllCycles", 
    "getCycleEndDate", 
    "getCycleID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getCycleStartDate", 
    "getEndDate", 
    "getFirstCycleInfo", 
    "getLastActiveCycleID", 
    "getLastActiveCycleInfo", 
    "getLastCycleInfo", 
    "getNextByTimeCycle", 
    "getNextCycleInfo", 
    "getNumber", 
    "getPassedCyclesNumber", 
    "getPreannounceStartDate", 
    "getSeasonID", 
    "getStartDate", 
    "getUserName", 
    "hasActiveCycle", 
    "hasTentativeDates", 
    "isLastCycle", 
    "isSingleCycleSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### season_common.GameSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason._buildCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getAllCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleOrdinalNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getFirstCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastActiveCycleID

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastActiveCycleInfo

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNextByTimeCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNextCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getPassedCyclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getPreannounceStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.hasActiveCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.hasTentativeDates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.isLastCycle

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.isSingleCycleSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeasonCycle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GameSeasonCycle__compare", 
    "getEpicCycleNumber", 
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeasonCycle"
  ]
}

### season_common.GameSeasonCycle._GameSeasonCycle__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.GameSeasonCycle.getEpicCycleNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.GameSeasonCycle.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### season_common.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### season_common.getActiveCycleConfig

- Kind: function
- Signature: (config, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getActiveSeasonCycleID

- Kind: function
- Signature: (config, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getAllSeasonCycleInfos

- Kind: function
- Signature: (config, inSeasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getCurrentSeasonNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getDateFromCycleID

- Kind: function
- Signature: (cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getDateFromSeasonID

- Kind: function
- Signature: (seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getLastActiveSeasonID

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getSeason

- Kind: function
- Signature: (config, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getSeasonCycleInfo

- Kind: function
- Signature: (config, inCycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getSeasonData

- Kind: function
- Signature: (config, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.getSeasonNumber

- Kind: function
- Signature: (config, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.isWithinSeasonTime

- Kind: function
- Signature: (config, seasonID, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### season_common.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- season_common.CycleStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- season_common.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- season_common.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- season_common.GameSeasonCycle — DECLARES_METHOD → season_common.GameSeasonCycle._GameSeasonCycle__compare (Runtime class dictionary)
- season_common.GameSeasonCycle — DECLARES_METHOD → season_common.GameSeasonCycle.getEpicCycleNumber (Runtime class dictionary)
- season_common.GameSeasonCycle — DECLARES_METHOD → season_common.GameSeasonCycle.getUserName (Runtime class dictionary)
- season_common.GameSeasonCycle — INHERITS → season_common.GameSeasonCycle (Runtime class __bases__)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason._buildCycle (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason._buildCycles (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getAllCycles (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getCycleEndDate (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getCycleID (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getCycleInfo (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getCycleStartDate (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getEndDate (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getLastCycleInfo (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getNextCycleInfo (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getNumber (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getSeasonID (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getStartDate (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.getUserName (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.hasActiveCycle (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.hasTentativeDates (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.isLastCycle (Runtime class dictionary)
- season_common.GameSeason — DECLARES_METHOD → season_common.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- season_common.GameSeason — INHERITS → __builtin__.object (Runtime class __bases__)
- season_common.List — INHERITS → __builtin__.list (Runtime class __bases__)
- season_common.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- season_common — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:48Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 36 relationships.
