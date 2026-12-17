# gui.ranked_battles.ranked_helpers.stats_composer runtime API

- Module: gui.ranked_battles.ranked_helpers.stats_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:23Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_helpers.stats_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARCHIVE_SEASON_ID", 
    "EfficiencyStamp", 
    "IItemsCache", 
    "RankedBattlesStatsComposer", 
    "RankedDossierKeys", 
    "ZERO_DIVISION_ID", 
    "dependency", 
    "namedtuple", 
    "time", 
    "typing"
  ]
}

### gui.ranked_battles.ranked_helpers.stats_composer.ARCHIVE_SEASON_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EfficiencyStamp(efficiency, time)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "efficiency", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp", 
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

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EfficiencyStamp object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp", 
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

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EfficiencyStamp object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp", 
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

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.efficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_RankedBattlesStatsComposer__currentSeason", 
    "_RankedBattlesStatsComposer__getSeasonDossier", 
    "_RankedBattlesStatsComposer__settings", 
    "amountBattles", 
    "amountBattlesInLeagues", 
    "amountSteps", 
    "amountStepsInLeagues", 
    "bonusBattlesCount", 
    "cachedSeasonEfficiency", 
    "clear", 
    "currentSeasonEfficiency", 
    "currentSeasonEfficiencyDiff", 
    "dailyBonusBattles", 
    "dailyBonusBattlesIncome", 
    "divisionsStats", 
    "getDivisionEfficiencyPercent", 
    "hasSettings", 
    "itemsCache", 
    "persistentBonusBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattlesInLeagues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountSteps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountStepsInLeagues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.bonusBattlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.cachedSeasonEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattlesIncome

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.divisionsStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.getDivisionEfficiencyPercent

- Kind: method
- Signature: (self, divisionsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "divisionsID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.hasSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.persistentBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

### gui.ranked_battles.ranked_helpers.stats_composer.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.ranked_helpers.stats_composer.ZERO_DIVISION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.stats_composer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.efficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.time (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.items (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.getDivisionEfficiencyPercent (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattlesInLeagues (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountSteps (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountStepsInLeagues (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.bonusBattlesCount (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.cachedSeasonEfficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattlesIncome (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.divisionsStats (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.hasSettings (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.persistentBonusBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.stats_composer — IMPORTS → time (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.stats_composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:23Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 35 relationships.
