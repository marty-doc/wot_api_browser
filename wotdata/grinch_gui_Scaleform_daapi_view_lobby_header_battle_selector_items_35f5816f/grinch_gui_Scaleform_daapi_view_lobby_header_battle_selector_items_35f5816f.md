# grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items runtime API

- Module: grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:12Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "GrinchItem", 
    "GrinchSquadItem", 
    "IGrinchController", 
    "ISeasonsController", 
    "ISystemMessages", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "addGrinchBattleType", 
    "addGrinchSquadType", 
    "backport", 
    "battle_selector_items", 
    "dependency"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_GrinchItem__grinchCtrl", 
    "_GrinchItem__seasonsController", 
    "_GrinchItem__systemMessages", 
    "_doSelect", 
    "_update", 
    "getLargerIcon", 
    "getSmallIcon", 
    "isIgnoreSelectorNewbieRuleInMode", 
    "isInSquad", 
    "isRandomBattle", 
    "isShowActiveModeState", 
    "squadIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._doSelect

- Kind: method
- Signature: (self, dispatcher)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getLargerIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isIgnoreSelectorNewbieRuleInMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isInSquad

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.squadIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchSquadItem__grinchCtrl", 
    "_GrinchSquadItem__seasonsController", 
    "_update", 
    "getSmallIcon", 
    "isIgnoreSelectorNewbieRuleInMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.isIgnoreSelectorNewbieRuleInMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addGrinchBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addGrinchSquadType

- Kind: function
- Signature: (items)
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

- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._doSelect (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getLargerIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getSmallIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isIgnoreSelectorNewbieRuleInMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isInSquad (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isRandomBattle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isShowActiveModeState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.squadIcon (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.getSmallIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.isIgnoreSelectorNewbieRuleInMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getSeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.hasAnySeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:12Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 51 relationships.
