# gui.shared.gui_items.loot_box runtime API

- Module: gui.shared.gui_items.loot_box
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.loot_box

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL_LUNAR_NY_LOOT_BOX_TYPES", 
    "CONST_CONTAINER", 
    "Enum", 
    "GUIItem", 
    "ILootBoxSystemController", 
    "LUNAR_NY_LOOT_BOXES_CATEGORIES", 
    "LootBox", 
    "LunarNYLootBoxTypes", 
    "NewYearLootBoxes", 
    "R", 
    "SENIORITY_AWARDS_LOOT_BOXES_TYPE", 
    "TYPE_CHECKING", 
    "WTLootBoxes", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "getTextResource", 
    "iteritems", 
    "logging"
  ]
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER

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

### gui.shared.gui_items.loot_box.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.CONST_CONTAINER"
}

### gui.shared.gui_items.loot_box.Enum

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

### gui.shared.gui_items.loot_box.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.Enum"
}

### gui.shared.gui_items.loot_box.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.loot_box.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.GUIItem"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController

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

### gui.shared.gui_items.loot_box.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.ILootBoxSystemController"
}

### gui.shared.gui_items.loot_box.LUNAR_NY_LOOT_BOXES_CATEGORIES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.loot_box.LootBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_LootBox__bonus", 
    "_LootBox__bonuses", 
    "_LootBox__category", 
    "_LootBox__guaranteedFrequency", 
    "_LootBox__guaranteedFrequencyName", 
    "_LootBox__historyName", 
    "_LootBox__id", 
    "_LootBox__invCount", 
    "_LootBox__isEnabled", 
    "_LootBox__lootBoxSystem", 
    "_LootBox__probabilityBonusLimit", 
    "_LootBox__probabilityBonusName", 
    "_LootBox__readFrequencyLimit", 
    "_LootBox__readProbabilityBonusLimit", 
    "_LootBox__readRerolls", 
    "_LootBox__rerollCurrency", 
    "_LootBox__rerollMaxAttempts", 
    "_LootBox__rerollPrices", 
    "_LootBox__statsName", 
    "_LootBox__type", 
    "_LootBox__updateByConfig", 
    "_compare", 
    "getBonusInfo", 
    "getBonuses", 
    "getCategory", 
    "getGuaranteedFrequency", 
    "getGuaranteedFrequencyName", 
    "getHistoryName", 
    "getID", 
    "getInventoryCount", 
    "getProbabilityBonusLimit", 
    "getProbabilityBonusLimitName", 
    "getRerollCurrency", 
    "getRerollMaxAttempts", 
    "getRerollPrices", 
    "getStatsName", 
    "getType", 
    "getUseStats", 
    "getUserName", 
    "isEnabled", 
    "isFree", 
    "isRerollable", 
    "update", 
    "updateCount"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.loot_box.LootBox._LootBox__readFrequencyLimit

- Kind: method
- Signature: (limitsCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox._LootBox__readProbabilityBonusLimit

- Kind: method
- Signature: (limitsCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox._LootBox__readRerolls

- Kind: method
- Signature: (rerollCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox._LootBox__updateByConfig

- Kind: method
- Signature: (self, lootBoxConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getGuaranteedFrequency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getGuaranteedFrequencyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getHistoryName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getProbabilityBonusLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getProbabilityBonusLimitName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getRerollCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getRerollMaxAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getRerollPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getStatsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getUseStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.isFree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.isRerollable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.update

- Kind: method
- Signature: (self, lootBoxConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LootBox.updateCount

- Kind: method
- Signature: (self, invCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.loot_box.LootBox"
}

### gui.shared.gui_items.loot_box.LunarNYLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE", 
    "SIMPLE", 
    "SPECIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.gui_items.loot_box.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.loot_box.SENIORITY_AWARDS_LOOT_BOXES_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.loot_box.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.gui_items.loot_box.WTLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "WT_BOSS", 
    "WT_HUNTER", 
    "WT_SPECIAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.loot_box._logger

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

### gui.shared.gui_items.loot_box.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.loot_box.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.loot_box.iteritems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.loot_box.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.loot_box.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.loot_box.Enum — DECLARES_METHOD → gui.shared.gui_items.loot_box.Enum._convert (Runtime class dictionary)
- gui.shared.gui_items.loot_box.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_METHOD → gui.shared.gui_items.loot_box.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.loot_box.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_METHOD → gui.shared.gui_items.loot_box.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — DECLARES_PROPERTY → gui.shared.gui_items.loot_box.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.shared.gui_items.loot_box.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox._LootBox__readFrequencyLimit (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox._LootBox__readProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox._LootBox__readRerolls (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox._LootBox__updateByConfig (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox._compare (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getBonuses (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getCategory (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getGuaranteedFrequency (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getGuaranteedFrequencyName (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getHistoryName (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getID (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getProbabilityBonusLimitName (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getRerollCurrency (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getRerollMaxAttempts (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getRerollPrices (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getStatsName (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getType (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getUseStats (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.getUserName (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.isFree (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.isRerollable (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.update (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — DECLARES_METHOD → gui.shared.gui_items.loot_box.LootBox.updateCount (Runtime class dictionary)
- gui.shared.gui_items.loot_box.LootBox — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.loot_box.LunarNYLootBoxTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.loot_box.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.loot_box.WTLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.loot_box — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.loot_box — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.loot_box — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.loot_box — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 81 relationships.
