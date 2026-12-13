# skeletons.helpers.statistics runtime API

- Module: skeletons.helpers.statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:06Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### skeletons.helpers.statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IStatisticsCollector"
  ]
}

### skeletons.helpers.statistics.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.helpers.statistics.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

### skeletons.helpers.statistics.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.helpers.statistics.IStatisticsCollector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.fini (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.getSessionData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.getStatistics (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.init (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.reset (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.start (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_METHOD → skeletons.helpers.statistics.IStatisticsCollector.stop (Runtime class dictionary)
- skeletons.helpers.statistics.IStatisticsCollector — DECLARES_PROPERTY → skeletons.helpers.statistics.IStatisticsCollector.update (Runtime property descriptor)
- skeletons.helpers.statistics.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:06Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
