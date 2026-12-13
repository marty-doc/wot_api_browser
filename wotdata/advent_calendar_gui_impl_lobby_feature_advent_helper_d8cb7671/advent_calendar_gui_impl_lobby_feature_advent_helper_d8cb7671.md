# advent_calendar.gui.impl.lobby.feature.advent_helper runtime API

- Module: advent_calendar.gui.impl.lobby.feature.advent_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:57Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.advent_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_PRESETS_WITH_DISABLED_ANIMATION", 
    "AccountSettings", 
    "AdventCalendar", 
    "BigWorld", 
    "CustomizationsBonus", 
    "DoorMarkType", 
    "DoorState", 
    "IAdventCalendarController", 
    "IItemsCache", 
    "LootBoxTokensBonus", 
    "NotificationPriorityLevel", 
    "Optional", 
    "R", 
    "RewardType", 
    "SECONDS_IN_DAY", 
    "SystemMessages", 
    "TmanTemplateTokensBonus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chain", 
    "dependency", 
    "findFirst", 
    "getAccountTokensAmount", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "getFirstClosedDayID", 
    "getFlattenedBonuses", 
    "getHolidayOpsStartTime", 
    "getProgressionRewardType", 
    "getQuestNeededTokensCount", 
    "isAdventAnimationEnabled", 
    "logging", 
    "openAndWaitDoor", 
    "pushOpenDoorFailedError", 
    "range", 
    "setAdventCalendarSetting", 
    "wg_async", 
    "wg_await"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.AdventCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.DoorMarkType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache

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

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel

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

### advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG_LOOTBOX", 
    "CREW_MEMBER", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getWrappedBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getAccountTokensAmount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getAdventCalendarSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getDoorState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getFirstClosedDayID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getFlattenedBonuses

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getHolidayOpsStartTime

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getProgressionRewardType

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.getQuestNeededTokensCount

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.isAdventAnimationEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.openAndWaitDoor

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.pushOpenDoorFailedError

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.advent_helper.range"
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.setAdventCalendarSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.advent_helper.wg_await

- Kind: function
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

- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._getValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readSection (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._readUserSection (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings._setValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearCache (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.convert (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getCounters (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFavorites (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getNotifications (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.rebindKey (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setCounters (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFavorites (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setFilter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setNotifications (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setSettings (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.AdventCalendar — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.compensation (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.DoorMarkType — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.DoorState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.format (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.RewardType — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.TmanTemplateTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.range._newrange__getitem_slice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.range.count (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.advent_helper.range.index (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.range.start (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.range.step (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.advent_helper.range.stop (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.advent_helper.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.advent_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.advent_helper — IMPORTS → BigWorld (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.advent_helper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:19Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 135 relationships.
- 2026-12-13T12:13:57Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 135 relationships.
