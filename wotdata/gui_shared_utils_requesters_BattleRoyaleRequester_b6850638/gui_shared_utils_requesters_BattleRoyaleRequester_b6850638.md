# gui.shared.utils.requesters.BattleRoyaleRequester runtime API

- Module: gui.shared.utils.requesters.BattleRoyaleRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:44Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.BattleRoyaleRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BattleRoyaleRequester", 
    "BigWorld", 
    "IBattleRoyaleRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accTitle", 
    "battleCount", 
    "dailyBonusUsedVehicles", 
    "getStats", 
    "killCount", 
    "topCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester"
  ]
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.accTitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.dailyBonusUsedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.killCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.topCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "accTitle", 
    "battleCount", 
    "dailyBonusUsedVehicles", 
    "getStats", 
    "killCount", 
    "topCount"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.accTitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.dailyBonusUsedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.killCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

### gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.topCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.getStats (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.accTitle (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.dailyBonusUsedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.killCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester.topCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.BattleRoyaleRequester.BattleRoyaleRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester (Runtime class __bases__)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_METHOD → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.getStats (Runtime class dictionary)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.accTitle (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.dailyBonusUsedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.killCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester.topCount (Runtime property descriptor)
- gui.shared.utils.requesters.BattleRoyaleRequester.IBattleRoyaleRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.BattleRoyaleRequester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:44Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
