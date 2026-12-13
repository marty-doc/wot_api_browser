# helpers.tips runtime API

- Module: helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:23Z
- Symbols: 288
- Resources: 0

## Runtime symbols

### helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AccountSettings", 
    "BattleRoyaleTipsCriteria", 
    "CURRENT_REALM", 
    "ExactTipsCriteria", 
    "IBattleRoyaleController", 
    "IRankedBattlesController", 
    "IS_DEVELOPMENT", 
    "IVehiclePostProgressionController", 
    "R", 
    "ROYALE_SQUAD_TIP_SHOWN_FOR_SEASON", 
    "TipData", 
    "TipsCriteria", 
    "WATCHED_PRE_BATTLE_TIPS_SECTION", 
    "_ArenaGuiTypeValidator", 
    "_BATTLE_ROYALE_TIPS_PATTERN", 
    "_BattleLoadingTip", 
    "_BattleLoadingTipPriority", 
    "_BattlePassValidator", 
    "_BattlesValidator", 
    "_ChassisTypeValidator", 
    "_DEV_MAPS_PATTERN", 
    "_DevMapsTipsCriteria", 
    "_EPIC_BATTLE_TIPS_PATTERN", 
    "_EPIC_RANDOM_TIPS_PATTERN", 
    "_EpicBattleTipsCriteria", 
    "_EpicRandomTipsCriteria", 
    "_EventTipsCriteria", 
    "_LevelValidator", 
    "_MAPBOX_TIPS_PATTERN", 
    "_MapboxTipsCriteria", 
    "_MechanicsValidator", 
    "_NationValidator", 
    "_PostProgressionValidator", 
    "_PrecedingBattleLoadingTip", 
    "_RANDOM_TIPS_PATTERN", 
    "_RANKED_BATTLES_TIPS_PATTERN", 
    "_RandomTipsCriteria", 
    "_RankedBattlesValidator", 
    "_RankedTipsCriteria", 
    "_RealmsValidator", 
    "_ST_PATRICK_PATTERN", 
    "_TagsValidator", 
    "_TipsValidator", 
    "_VehPropertyValidator", 
    "_VehicleClassValidator", 
    "_WINBACK_TIPS_PATTERN", 
    "_WinbackTipsCriteria", 
    "_battleRoyaleTips", 
    "_buildBattleLoadingTip", 
    "_devMapsTips", 
    "_epicBattleTips", 
    "_epicRandomTips", 
    "_getRandomTipsCriteria", 
    "_getTipIconRes", 
    "_getTipWatchedCounter", 
    "_getWatchedCache", 
    "_increaseTipWatchedCounter", 
    "_logger", 
    "_mapboxTips", 
    "_randomTips", 
    "_rankedTips", 
    "_stPatrickTips", 
    "_tipsConfig", 
    "_watchedTipsCache", 
    "_winbackTips", 
    "absolute_import", 
    "collectBattleTipsCriteria", 
    "dependency", 
    "getPreBattleTipsConfig", 
    "getTipsCriteria", 
    "isBattlePassActiveSeason", 
    "lfilter", 
    "logging", 
    "namedtuple", 
    "nations", 
    "random", 
    "re", 
    "readTips", 
    "registerBattleTipCriteria", 
    "registerBattleTipsCriteria", 
    "replaceHyphenToUnderscore", 
    "showExactTip", 
    "typing"
  ]
}

### helpers.tips.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### helpers.tips.AccountSettings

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

### helpers.tips.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.AccountSettings"
}

### helpers.tips.BattleRoyaleTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleTipsCriteria__battleRoyaleController", 
    "_BattleRoyaleTipsCriteria__getSquadTip", 
    "_BattleRoyaleTipsCriteria__getTipIcon", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getSquadTip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

### helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getTipIcon

- Kind: method
- Signature: (self, tipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

### helpers.tips.BattleRoyaleTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

### helpers.tips.BattleRoyaleTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

### helpers.tips.BattleRoyaleTipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.BattleRoyaleTipsCriteria"
}

### helpers.tips.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips.ExactTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_exactTip", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips.ExactTipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.ExactTipsCriteria"
}

### helpers.tips.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### helpers.tips.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IBattleRoyaleController"
}

### helpers.tips.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### helpers.tips.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IRankedBattlesController"
}

### helpers.tips.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.tips.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### helpers.tips.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.IVehiclePostProgressionController"
}

### helpers.tips.ROYALE_SQUAD_TIP_SHOWN_FOR_SEASON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips.TipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isValid"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTipData"
  ]
}

### helpers.tips.TipData.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipData"
}

### helpers.tips.TipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ctx", 
    "_findRandomTip", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "_getTipsValidator", 
    "_suitableTipPredicate", 
    "_tipsValidator", 
    "find", 
    "setContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips.TipsCriteria._findRandomTip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria._suitableTipPredicate

- Kind: method
- Signature: (self, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.TipsCriteria.setContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips.TipsCriteria"
}

### helpers.tips.WATCHED_PRE_BATTLE_TIPS_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._ArenaGuiTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._ArenaGuiTypeValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._ArenaGuiTypeValidator"
}

### helpers.tips._BATTLE_ROYALE_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._BattleLoadingTip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_descriptionResId", 
    "_iconResId", 
    "_statusResId", 
    "_tipFilter", 
    "_tipId", 
    "build", 
    "getData", 
    "getPriority", 
    "getTipId", 
    "markWatched", 
    "tipFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._BattleLoadingTip.build

- Kind: method
- Signature: (self, tipID, descriptionResID, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTip.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTip.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTip.getTipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTip.markWatched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTip.tipFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.tips._BattleLoadingTip"
}

### helpers.tips._BattleLoadingTipPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GENERIC", 
    "PRECEDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._BattlePassValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isActiveSeason", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._BattlePassValidator.validate

- Kind: method
- Signature: (self, tipFilter, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattlePassValidator"
}

### helpers.tips._BattlesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._BattlesValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._BattlesValidator"
}

### helpers.tips._ChassisTypeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._ChassisTypeValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._ChassisTypeValidator"
}

### helpers.tips._DEV_MAPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._DevMapsTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._DevMapsTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._DevMapsTipsCriteria"
}

### helpers.tips._EPIC_BATTLE_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._EPIC_RANDOM_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._EpicBattleTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._EpicBattleTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

### helpers.tips._EpicBattleTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

### helpers.tips._EpicBattleTipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._EpicBattleTipsCriteria"
}

### helpers.tips._EpicRandomTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._EpicRandomTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._EpicRandomTipsCriteria"
}

### helpers.tips._EventTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._EventTipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._EventTipsCriteria"
}

### helpers.tips._LevelValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._LevelValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._LevelValidator"
}

### helpers.tips._MAPBOX_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._MapboxTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._MapboxTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._MapboxTipsCriteria"
}

### helpers.tips._MapboxTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._MapboxTipsCriteria"
}

### helpers.tips._MechanicsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._MechanicsValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._MechanicsValidator"
}

### helpers.tips._NationValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._NationValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._NationValidator"
}

### helpers.tips._PostProgressionValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_isPostProgressionEnabled", 
    "_postProgressionCtrl", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._PostProgressionValidator.validate

- Kind: method
- Signature: (self, tipFilter, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._PostProgressionValidator"
}

### helpers.tips._PrecedingBattleLoadingTip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_showLimit", 
    "_watchedTimes", 
    "getPriority", 
    "markWatched", 
    "setShowLimit"
  ], 
  "bases": [
    "helpers.tips._BattleLoadingTip"
  ]
}

### helpers.tips._PrecedingBattleLoadingTip.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

### helpers.tips._PrecedingBattleLoadingTip.markWatched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

### helpers.tips._PrecedingBattleLoadingTip.setShowLimit

- Kind: method
- Signature: (self, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._PrecedingBattleLoadingTip"
}

### helpers.tips._RANDOM_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._RANKED_BATTLES_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._RandomTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._RandomTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._RandomTipsCriteria"
}

### helpers.tips._RandomTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._RandomTipsCriteria"
}

### helpers.tips._RankedBattlesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_isLeaderboardEnabled", 
    "_isShopEnabled", 
    "_isYearRewardEnabled", 
    "_rankedController", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._RankedBattlesValidator.validate

- Kind: method
- Signature: (self, tipFilter, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._RankedBattlesValidator"
}

### helpers.tips._RankedTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._RankedTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._RankedTipsCriteria"
}

### helpers.tips._RealmsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._RealmsValidator.validate

- Kind: method
- Signature: (tipFilter, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._RealmsValidator"
}

### helpers.tips._ST_PATRICK_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._TagsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._TagsValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._TagsValidator"
}

### helpers.tips._TipsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "validateRegularTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._TipsValidator.validateRegularTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._TipsValidator"
}

### helpers.tips._VehPropertyValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._VehPropertyValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._VehPropertyValidator"
}

### helpers.tips._VehicleClassValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.tips._VehicleClassValidator.validate

- Kind: method
- Signature: (tipFilter, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._VehicleClassValidator"
}

### helpers.tips._WINBACK_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.tips._WinbackTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getTargetList"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### helpers.tips._WinbackTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._WinbackTipsCriteria"
}

### helpers.tips._WinbackTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.tips._WinbackTipsCriteria"
}

### helpers.tips._buildBattleLoadingTip

- Kind: function
- Signature: (tipID, descriptionResID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._getRandomTipsCriteria

- Kind: function
- Signature: (arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._getTipIconRes

- Kind: function
- Signature: (tipID, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._getTipWatchedCounter

- Kind: function
- Signature: (tipID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._getWatchedCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._increaseTipWatchedCounter

- Kind: function
- Signature: (tipID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips._logger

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

### helpers.tips._watchedTipsCache

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### helpers.tips.collectBattleTipsCriteria

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.getPreBattleTipsConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.getTipsCriteria

- Kind: function
- Signature: (arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.isBattlePassActiveSeason

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### helpers.tips.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.readTips

- Kind: function
- Signature: (pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.registerBattleTipCriteria

- Kind: function
- Signature: (guiType, criteriaCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.registerBattleTipsCriteria

- Kind: function
- Signature: (guiTypes, criteriaCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.tips.showExactTip

- Kind: function
- Signature: (exactTipID)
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

- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._getValue (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._readSection (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._readUserSection (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings._setValue (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.clearCache (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.clearVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.completeVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.convert (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getBattleHints (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getCounters (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getFavorites (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getFilter (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getFilterDefault (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getFilterDefaults (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getManualData (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getNewbieHints (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getNotificationDefault (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getNotifications (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getSettingsDefault (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getUIFlag (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.isCleanPC (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.rebindKey (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setBattleHints (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setCounters (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setFavorites (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setFilter (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setManualData (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setNewbieHints (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setNotifications (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setSessionSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setSettings (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setUIFlag (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- helpers.tips.AccountSettings — DECLARES_METHOD → helpers.tips.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- helpers.tips.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips.BattleRoyaleTipsCriteria — DECLARES_METHOD → helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getSquadTip (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria — DECLARES_METHOD → helpers.tips.BattleRoyaleTipsCriteria._BattleRoyaleTipsCriteria__getTipIcon (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria — DECLARES_METHOD → helpers.tips.BattleRoyaleTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria — DECLARES_METHOD → helpers.tips.BattleRoyaleTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria — DECLARES_METHOD → helpers.tips.BattleRoyaleTipsCriteria.find (Runtime class dictionary)
- helpers.tips.BattleRoyaleTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips.ExactTipsCriteria — DECLARES_METHOD → helpers.tips.ExactTipsCriteria.find (Runtime class dictionary)
- helpers.tips.ExactTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.fightClick (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getModeState (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getQuests (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getStats (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isActive (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_METHOD → helpers.tips.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- helpers.tips.IBattleRoyaleController — DECLARES_PROPERTY → helpers.tips.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- helpers.tips.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getClientShields (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getCompensation (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getDivision (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getDivisions (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRank (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isUnset (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isYearGap (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.runQuests (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — DECLARES_METHOD → helpers.tips.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- helpers.tips.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — DECLARES_METHOD → helpers.tips.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- helpers.tips.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.tips.TipData — DECLARES_METHOD → helpers.tips.TipData.isValid (Runtime class dictionary)
- helpers.tips.TipData — INHERITS → helpers.tips._BattleLoadingTipData (Runtime class __bases__)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria.find (Runtime class dictionary)
- helpers.tips.TipsCriteria — DECLARES_METHOD → helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- helpers.tips.TipsCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._ArenaGuiTypeValidator — DECLARES_METHOD → helpers.tips._ArenaGuiTypeValidator.validate (Runtime class dictionary)
- helpers.tips._ArenaGuiTypeValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._BattleLoadingTipPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._BattleLoadingTip — DECLARES_METHOD → helpers.tips._BattleLoadingTip.build (Runtime class dictionary)
- helpers.tips._BattleLoadingTip — DECLARES_METHOD → helpers.tips._BattleLoadingTip.getData (Runtime class dictionary)
- helpers.tips._BattleLoadingTip — DECLARES_METHOD → helpers.tips._BattleLoadingTip.getPriority (Runtime class dictionary)
- helpers.tips._BattleLoadingTip — DECLARES_METHOD → helpers.tips._BattleLoadingTip.getTipId (Runtime class dictionary)
- helpers.tips._BattleLoadingTip — DECLARES_METHOD → helpers.tips._BattleLoadingTip.markWatched (Runtime class dictionary)
- helpers.tips._BattleLoadingTip — DECLARES_PROPERTY → helpers.tips._BattleLoadingTip.tipFilter (Runtime property descriptor)
- helpers.tips._BattleLoadingTip — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._BattlePassValidator — DECLARES_METHOD → helpers.tips._BattlePassValidator.validate (Runtime class dictionary)
- helpers.tips._BattlePassValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._BattlesValidator — DECLARES_METHOD → helpers.tips._BattlesValidator.validate (Runtime class dictionary)
- helpers.tips._BattlesValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._ChassisTypeValidator — DECLARES_METHOD → helpers.tips._ChassisTypeValidator.validate (Runtime class dictionary)
- helpers.tips._ChassisTypeValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._DevMapsTipsCriteria — DECLARES_METHOD → helpers.tips._DevMapsTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._DevMapsTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EpicBattleTipsCriteria — DECLARES_METHOD → helpers.tips._EpicBattleTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria — DECLARES_METHOD → helpers.tips._EpicBattleTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria — DECLARES_METHOD → helpers.tips._EpicBattleTipsCriteria.find (Runtime class dictionary)
- helpers.tips._EpicBattleTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EpicRandomTipsCriteria — DECLARES_METHOD → helpers.tips._EpicRandomTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._EpicRandomTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._EventTipsCriteria — DECLARES_METHOD → helpers.tips._EventTipsCriteria.find (Runtime class dictionary)
- helpers.tips._EventTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._LevelValidator — DECLARES_METHOD → helpers.tips._LevelValidator.validate (Runtime class dictionary)
- helpers.tips._LevelValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._MapboxTipsCriteria — DECLARES_METHOD → helpers.tips._MapboxTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._MapboxTipsCriteria — DECLARES_METHOD → helpers.tips._MapboxTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._MapboxTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._MechanicsValidator — DECLARES_METHOD → helpers.tips._MechanicsValidator.validate (Runtime class dictionary)
- helpers.tips._MechanicsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._NationValidator — DECLARES_METHOD → helpers.tips._NationValidator.validate (Runtime class dictionary)
- helpers.tips._NationValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._PostProgressionValidator — DECLARES_METHOD → helpers.tips._PostProgressionValidator.validate (Runtime class dictionary)
- helpers.tips._PostProgressionValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._PrecedingBattleLoadingTip — DECLARES_METHOD → helpers.tips._PrecedingBattleLoadingTip.getPriority (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip — DECLARES_METHOD → helpers.tips._PrecedingBattleLoadingTip.markWatched (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip — DECLARES_METHOD → helpers.tips._PrecedingBattleLoadingTip.setShowLimit (Runtime class dictionary)
- helpers.tips._PrecedingBattleLoadingTip — INHERITS → helpers.tips._BattleLoadingTip (Runtime class __bases__)
- helpers.tips._RandomTipsCriteria — DECLARES_METHOD → helpers.tips._RandomTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._RandomTipsCriteria — DECLARES_METHOD → helpers.tips._RandomTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._RandomTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._RankedBattlesValidator — DECLARES_METHOD → helpers.tips._RankedBattlesValidator.validate (Runtime class dictionary)
- helpers.tips._RankedBattlesValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._RankedTipsCriteria — DECLARES_METHOD → helpers.tips._RankedTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._RankedTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips._RealmsValidator — DECLARES_METHOD → helpers.tips._RealmsValidator.validate (Runtime class dictionary)
- helpers.tips._RealmsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._TagsValidator — DECLARES_METHOD → helpers.tips._TagsValidator.validate (Runtime class dictionary)
- helpers.tips._TagsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._TipsValidator — DECLARES_METHOD → helpers.tips._TipsValidator.validateRegularTip (Runtime class dictionary)
- helpers.tips._TipsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._VehPropertyValidator — DECLARES_METHOD → helpers.tips._VehPropertyValidator.validate (Runtime class dictionary)
- helpers.tips._VehPropertyValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._VehicleClassValidator — DECLARES_METHOD → helpers.tips._VehicleClassValidator.validate (Runtime class dictionary)
- helpers.tips._VehicleClassValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.tips._WinbackTipsCriteria — DECLARES_METHOD → helpers.tips._WinbackTipsCriteria._getArenaGuiType (Runtime class dictionary)
- helpers.tips._WinbackTipsCriteria — DECLARES_METHOD → helpers.tips._WinbackTipsCriteria._getTargetList (Runtime class dictionary)
- helpers.tips._WinbackTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- helpers.tips — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.tips — IMPORTS → helpers.dependency (Runtime module namespace reference)
- helpers.tips — IMPORTS → logging (Runtime module namespace reference)
- helpers.tips — IMPORTS → nations (Runtime module namespace reference)
- helpers.tips — IMPORTS → random (Runtime module namespace reference)
- helpers.tips — IMPORTS → re (Runtime module namespace reference)
- helpers.tips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:23Z | runtime_introspection | Read-only REPL inventory: 288 symbols and 263 relationships.
