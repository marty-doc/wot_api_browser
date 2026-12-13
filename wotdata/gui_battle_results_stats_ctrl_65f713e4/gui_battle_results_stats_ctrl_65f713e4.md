# gui.battle_results.stats_ctrl runtime API

- Module: gui.battle_results.stats_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:26Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.battle_results.stats_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleResults", 
    "IBattleResultStatsCtrl", 
    "ViewModel", 
    "namedtuple", 
    "typing"
  ]
}

### gui.battle_results.stats_ctrl.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResults(results, reusable)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.stats_ctrl.BattleResults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

### gui.battle_results.stats_ctrl.BattleResults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

### gui.battle_results.stats_ctrl.BattleResults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

### gui.battle_results.stats_ctrl.BattleResults.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

### gui.battle_results.stats_ctrl.BattleResults.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

### gui.battle_results.stats_ctrl.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.stats_ctrl.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

### gui.battle_results.stats_ctrl.namedtuple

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

- gui.battle_results.stats_ctrl.BattleResults — DECLARES_METHOD → gui.battle_results.stats_ctrl.BattleResults._asdict (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults — DECLARES_METHOD → gui.battle_results.stats_ctrl.BattleResults._make (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults — DECLARES_METHOD → gui.battle_results.stats_ctrl.BattleResults._replace (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults — DECLARES_PROPERTY → gui.battle_results.stats_ctrl.BattleResults.results (Runtime property descriptor)
- gui.battle_results.stats_ctrl.BattleResults — DECLARES_PROPERTY → gui.battle_results.stats_ctrl.BattleResults.reusable (Runtime property descriptor)
- gui.battle_results.stats_ctrl.BattleResults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — DECLARES_PROPERTY → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addCommand (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addMapProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addRealProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addStringProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._addViewProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getArray (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getBool (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getMap (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getNumber (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getReal (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getResource (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getString (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getValue (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getView (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._getViewModel (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._initialize (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setArray (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setBool (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setMap (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setNumber (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setReal (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setResource (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setString (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setValue (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setView (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel._setViewModel (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel.commit (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel.hold (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel.rollback (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — DECLARES_METHOD → gui.battle_results.stats_ctrl.ViewModel.transaction (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.stats_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:26Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 54 relationships.
