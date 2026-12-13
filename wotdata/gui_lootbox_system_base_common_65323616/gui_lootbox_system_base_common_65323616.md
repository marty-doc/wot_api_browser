# gui.lootbox_system.base.common runtime API

- Module: gui.lootbox_system.base.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:25Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BonusTypeForPreview", 
    "BonusesLayoutAttrs", 
    "COUNTRY_CODES_FOR_EXTERNAL_LOOT_LIST", 
    "DEFAULT_EVENT_NAME", 
    "Enum", 
    "ILootBoxSystemController", 
    "LOOTBOX_COMPENSATION_BONUS", 
    "LOOTBOX_COMPENSATION_TOKEN_PREFIX", 
    "LOOTBOX_RANDOM_NATIONAL_BLUEPRINT", 
    "LOOTBOX_RANDOM_NATIONAL_BROCHURE", 
    "LOOTBOX_RANDOM_NATIONAL_CREW_BOOK", 
    "LOOTBOX_RANDOM_NATIONAL_GUIDE", 
    "NotificationPathPart", 
    "R", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "TEXT_RESOURCE_PREFIX", 
    "TYPE_CHECKING", 
    "ViewID", 
    "Views", 
    "_ViewsResolver", 
    "_logger", 
    "dependency", 
    "getTextResource", 
    "logging"
  ]
}

### gui.lootbox_system.base.common.BonusTypeForPreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.lootbox_system.base.common.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "RARITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.common.DEFAULT_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.Enum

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

### gui.lootbox_system.base.common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.Enum"
}

### gui.lootbox_system.base.common.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.lootbox_system.base.common.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common.ILootBoxSystemController"
}

### gui.lootbox_system.base.common.LOOTBOX_COMPENSATION_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.LOOTBOX_COMPENSATION_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.LOOTBOX_RANDOM_NATIONAL_BLUEPRINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.LOOTBOX_RANDOM_NATIONAL_BROCHURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.LOOTBOX_RANDOM_NATIONAL_CREW_BOOK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.LOOTBOX_RANDOM_NATIONAL_GUIDE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.NotificationPathPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "COUNT", 
    "HEADER", 
    "MAIN", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.lootbox_system.base.common.REROLLABLE_BOX_OPEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.lootbox_system.base.common.TEXT_RESOURCE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.lootbox_system.base.common.ViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.lootbox_system.base.common.Views

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._ViewsResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getLoader", 
    "load", 
    "setLoader", 
    "setLoaders"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.common._ViewsResolver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._ViewsResolver.getLoader

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._ViewsResolver.load

- Kind: method
- Signature: (self, viewID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._ViewsResolver.setLoader

- Kind: method
- Signature: (self, viewID, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._ViewsResolver.setLoaders

- Kind: method
- Signature: (self, loaders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.lootbox_system.base.common._logger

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

### gui.lootbox_system.base.common.getTextResource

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

- gui.lootbox_system.base.common.BonusTypeForPreview — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.common.BonusTypeForPreview — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.common.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.common.Enum — DECLARES_METHOD → gui.lootbox_system.base.common.Enum._convert (Runtime class dictionary)
- gui.lootbox_system.base.common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.common.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.common.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.common.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.lootbox_system.base.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.common.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.lootbox_system.base.common.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.lootbox_system.base.common.NotificationPathPart — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.common.NotificationPathPart — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.common.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.common.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.common._ViewsResolver — DECLARES_METHOD → gui.lootbox_system.base.common._ViewsResolver.clear (Runtime class dictionary)
- gui.lootbox_system.base.common._ViewsResolver — DECLARES_METHOD → gui.lootbox_system.base.common._ViewsResolver.getLoader (Runtime class dictionary)
- gui.lootbox_system.base.common._ViewsResolver — DECLARES_METHOD → gui.lootbox_system.base.common._ViewsResolver.load (Runtime class dictionary)
- gui.lootbox_system.base.common._ViewsResolver — DECLARES_METHOD → gui.lootbox_system.base.common._ViewsResolver.setLoader (Runtime class dictionary)
- gui.lootbox_system.base.common._ViewsResolver — DECLARES_METHOD → gui.lootbox_system.base.common._ViewsResolver.setLoaders (Runtime class dictionary)
- gui.lootbox_system.base.common._ViewsResolver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.common — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.lootbox_system.base.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.common — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:25Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 45 relationships.
