# gui.lootbox_system.base.utils runtime API

- Module: gui.lootbox_system.base.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:26Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "AcceptLootBoxRerollProcessor", 
    "AwardsManager", 
    "BigWorld", 
    "COUNTRY_CODES_FOR_EXTERNAL_LOOT_LIST", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "LOOT_BOXES_OPEN_ANIMATION_ENABLED", 
    "LootBoxSystemOpenProcessor", 
    "NotificationPriorityLevel", 
    "REQ_CRITERIA", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "REROLL_STOP_TOKEN_PREFIX", 
    "RerollLootBoxProcessor", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "_getVehiclesForStylePreview", 
    "_logger", 
    "_openRerollableBox", 
    "_pushOpeningErrorEvent", 
    "absolute_import", 
    "acceptRerollableBoxRewards", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getInfoPageSettings", 
    "getIntroVideoUrl", 
    "getIsAnimationActive", 
    "getIsShowIntro", 
    "getIsStartFinishNotificationsVisible", 
    "getLootboxStatisticsKey", 
    "getOpeningOptions", 
    "getPreferredBox", 
    "getShopOverlayUrl", 
    "getShopURL", 
    "getSystemSettings", 
    "getTextResource", 
    "getVehicleForStyle", 
    "hasStopRerollToken", 
    "isCountryForShowingExternalLootList", 
    "isShopVisible", 
    "logging", 
    "openBoxes", 
    "openExternalLootList", 
    "random", 
    "setIsAnimationActive", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AcceptLootBoxRerollProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

### gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor"
}

### gui.lootbox_system.base.utils.AwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.utils.AwardsManager.bonusesLayoutUpdate

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.getIsVisible

- Kind: method
- Signature: (cls, eventName, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.getRarity

- Kind: method
- Signature: (cls, eventName, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.AwardsManager"
}

### gui.lootbox_system.base.utils.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.utils.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.lootbox_system.base.utils.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.lootbox_system.base.utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.IItemsCache"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController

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

### gui.lootbox_system.base.utils.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.ILootBoxSystemController"
}

### gui.lootbox_system.base.utils.LOOT_BOXES_OPEN_ANIMATION_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LootBoxSystemOpenProcessor__lootBoxes", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor"
  ]
}

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor"
}

### gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor"
}

### gui.lootbox_system.base.utils.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.utils.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.NotificationPriorityLevel"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.REQ_CRITERIA"
}

### gui.lootbox_system.base.utils.REROLLABLE_BOX_OPEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.lootbox_system.base.utils.REROLL_STOP_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.utils.RerollLootBoxProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RerollLootBoxProcessor__lootBoxes", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

### gui.lootbox_system.base.utils.RerollLootBoxProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.utils.RerollLootBoxProcessor"
}

### gui.lootbox_system.base.utils.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.lootbox_system.base.utils._getVehiclesForStylePreview

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils._logger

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

### gui.lootbox_system.base.utils._openRerollableBox

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils._pushOpeningErrorEvent

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.acceptRerollableBoxRewards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.lootbox_system.base.utils.getInfoPageSettings

- Kind: function
- Signature: (eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getIntroVideoUrl

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getIsAnimationActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getIsShowIntro

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getIsStartFinishNotificationsVisible

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getLootboxStatisticsKey

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getOpeningOptions

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getPreferredBox

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getShopOverlayUrl

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getShopURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getSystemSettings

- Kind: function
- Signature: (setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.getVehicleForStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.hasStopRerollToken

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.isCountryForShowingExternalLootList

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.isShopVisible

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.openBoxes

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.openExternalLootList

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.setIsAnimationActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.utils.viewvalues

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

- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._request (Runtime class dictionary)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.AcceptLootBoxRerollProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.finalize (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.getRarity (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.init (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.utils.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.utils.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.utils.IItemsCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.utils.IItemsCache.init (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.utils.IItemsCache.update (Runtime class dictionary)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.utils.IItemsCache.items (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lootbox_system.base.utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.utils.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.utils.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.utils.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.utils.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.lootbox_system.base.utils.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.LootBoxSystemOpenProcessor — INHERITS → gui.shared.gui_items.processors.loot_boxes.LootBoxOpenProcessor (Runtime class __bases__)
- gui.lootbox_system.base.utils.NotificationPriorityLevel — DECLARES_METHOD → gui.lootbox_system.base.utils.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.lootbox_system.base.utils.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — DECLARES_METHOD → gui.lootbox_system.base.utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.lootbox_system.base.utils.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.RerollLootBoxProcessor._errorHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.RerollLootBoxProcessor._request (Runtime class dictionary)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor — DECLARES_METHOD → gui.lootbox_system.base.utils.RerollLootBoxProcessor._successHandler (Runtime class dictionary)
- gui.lootbox_system.base.utils.RerollLootBoxProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.lootbox_system.base.utils — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.utils — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.lootbox_system.base.utils — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.lootbox_system.base.utils — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → logging (Runtime module namespace reference)
- gui.lootbox_system.base.utils — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:26Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 75 relationships.
