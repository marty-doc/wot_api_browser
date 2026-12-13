# comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:48Z
- Symbols: 166
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_LAST_SEASON", 
    "COMP7_LAST_SEASON_WHERE_STATISTICS_SHOWN", 
    "COMP7_UI_SECTION", 
    "GUI_START_BEHAVIOR", 
    "IComp7Controller", 
    "IItemsCache", 
    "ISettingsCore", 
    "ProgressCacherUI", 
    "_hasParticipantToken", 
    "_needToShowComp7Intro", 
    "absolute_import", 
    "dependency", 
    "isComp7OnboardingShouldBeShown", 
    "isComp7WhatsNewShouldBeShown", 
    "isSeasonStatisticsShouldBeShown", 
    "isViewShown", 
    "seasonNameBySeasonNumber", 
    "seasonPointsCodeBySeasonNumber", 
    "updateComp7LastSeason"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.COMP7_LAST_SEASON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.COMP7_LAST_SEASON_WHERE_STATISTICS_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.COMP7_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getDelta", 
    "reset", 
    "setProgress", 
    "setUiFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.getDelta

- Kind: method
- Signature: (self, key, newProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.reset

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.setProgress

- Kind: method
- Signature: (self, key, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.setUiFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers._hasParticipantToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers._needToShowComp7Intro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.isComp7OnboardingShouldBeShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.isComp7WhatsNewShouldBeShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.isSeasonStatisticsShouldBeShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.isViewShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.seasonNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.seasonPointsCodeBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.updateComp7LastSeason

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

- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.isReady (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.options (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore.storages (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.getDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.reset (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.setProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI.setUiFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers.ProgressCacherUI — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:00Z | runtime_introspection | Read-only REPL inventory: 166 symbols and 154 relationships.
