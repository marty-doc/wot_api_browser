# gui.shared.utils.requesters.RankedRequester runtime API

- Module: gui.shared.utils.requesters.RankedRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:39Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.RankedRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IRankedRequester", 
    "RankedRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.dailyBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.divisionsStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.maxRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.persistentBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonEfficiencyStamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonStepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.shields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.stepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRankedRequester"
  ]
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RankedRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/RankedRequester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.dailyBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.divisionsStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.maxRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.persistentBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonEfficiencyStamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonStepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.shields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

### gui.shared.utils.requesters.RankedRequester.RankedRequester.stepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.accRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.maxRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.season (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.shields (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.IRankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.RankedRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_METHOD → gui.shared.utils.requesters.RankedRequester.RankedRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.accRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.maxRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.season (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.shields (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RankedRequester.RankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.RankedRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRankedRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:39Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
