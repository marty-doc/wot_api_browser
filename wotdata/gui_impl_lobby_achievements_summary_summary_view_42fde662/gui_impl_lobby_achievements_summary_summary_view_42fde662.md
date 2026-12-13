# gui.impl.lobby.achievements.summary.summary_view runtime API

- Module: gui.impl.lobby.achievements.summary.summary_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:43Z
- Symbols: 453
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.summary.summary_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ACHIEVEMENTS_VISITED", 
    "ACHIEVEMENT_SECTION", 
    "AccountSettings", 
    "AchievementsLayoutStates", 
    "AnimatedDogTagGradeTooltip", 
    "BackgroundModel", 
    "BattlesKPITooltip", 
    "ClanInfo", 
    "ComponentViewType", 
    "Configs", 
    "DogTagComposerClient", 
    "EVENT_BUS_SCOPE", 
    "EditState", 
    "EditingTooltip", 
    "EmblemSize", 
    "IAchievements20Controller", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "KPITooltip", 
    "KPITypes", 
    "PlayerDogTag", 
    "R", 
    "RibbonModel", 
    "ServiceRecordAssetManager", 
    "StatisticItemModel", 
    "SubModelPresenter", 
    "SummaryView", 
    "SummaryViewModel", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "WOTPRMainTooltip", 
    "WTRInfoTooltip", 
    "WTRMainTooltip", 
    "WTRStageChecker", 
    "Waiting", 
    "_CDN_SYNC_TIMEOUT", 
    "_STATISTIC_LIST_ORDER", 
    "_logger", 
    "adisp_process", 
    "backport", 
    "componentConfigAdapter", 
    "convertDbIdsToAchievements", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "dumpDossier", 
    "events", 
    "fillAchievementModel", 
    "formatPercent", 
    "g_playerEvents", 
    "getClanEmblemURL", 
    "getClanRoleString", 
    "getFormattedValue", 
    "getMasteryStatistic", 
    "getNormalizedValue", 
    "getProfileCommonInfo", 
    "getRating", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isRareAchievement", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "logging", 
    "replaceNoneKwargsModel", 
    "server_settings", 
    "showAchievementCustomisationEditView", 
    "showAchievementEditView", 
    "showClanProfileWindow", 
    "typing"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ACHIEVEMENTS_VISITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.achievements.summary.summary_view.ACHIEVEMENT_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings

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

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

### gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AnimatedDogTagGradeTooltip__achievementsController", 
    "_AnimatedDogTagGradeTooltip__getRequiredAchievement", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._AnimatedDogTagGradeTooltip__getRequiredAchievement

- Kind: method
- Signature: (self, backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._onLoading

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getImage", 
    "getLabel", 
    "setId", 
    "setImage", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlesKPITooltip__itemsCache", 
    "_BattlesKPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getClanAbbrev", 
    "getClanName", 
    "getJoiningTime", 
    "getMembersFlags"
  ], 
  "bases": [
    "gui.clans.clan_cache.ClanInfo"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getJoiningTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getMembersFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

### gui.impl.lobby.achievements.summary.summary_view.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ComponentViewType"
}

### gui.impl.lobby.achievements.summary.summary_view.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_NAME_LENGTH", 
    "getAnimationSrc", 
    "getBottomPlateImage", 
    "getComponentDescription", 
    "getComponentImage", 
    "getComponentImageFullPath", 
    "getComponentTitle", 
    "getComponentTitleRes", 
    "getComponentType", 
    "getDefaultBackgroundImageFullPath", 
    "getPurposeGroupRes", 
    "getPurposeRes", 
    "getPurposeTooltipRes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getAnimationSrc

- Kind: method
- Signature: (animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getBottomPlateImage

- Kind: method
- Signature: (backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentDescription

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImageFullPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitle

- Kind: method
- Signature: (cls, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitleRes

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentType

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Kind: method
- Signature: (size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeGroupRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeRes

- Kind: method
- Signature: (purpose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeTooltipRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.achievements.summary.summary_view.EditState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_ENOUGH_ACHIEVEMENTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EditingTooltip__getTooltipType", 
    "_EditingTooltip__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._EditingTooltip__getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.EmblemSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementEditingEnabledStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementsTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getFirstEntryStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getInitialBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMaxWtrPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalAddedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalCountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getPrevAchievementsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingCalculatedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingChangedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPointsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.onSummaryPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setAchievementEditingEnabledStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setFirstEntryStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setInitialBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMaxWtrPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalAddedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalCountInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setPrevAchievementsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingCalculatedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingChangedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPointsNotification

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevSubRank

- Kind: method
- Signature: (self, subRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showEditAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showNewSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRankedComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache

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

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ILobbyContext"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_KPITooltip__getStats", 
    "_KPITooltip__getVehicleInfo", 
    "_KPITooltip__itemsCache", 
    "_KPITooltip__kpiType", 
    "_KPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getStats

- Kind: method
- Signature: (self, kpiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getVehicleInfo

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.KPITypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSISTANCE", 
    "BATTLES", 
    "BLOCKED", 
    "DAMAGE", 
    "DESTROYED", 
    "EXPERIENCE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getImage", 
    "setIcon", 
    "setId", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_onSyncFinished", 
    "clear", 
    "getBackground", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "init", 
    "isSyncing", 
    "isUsingOfflineMode", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager._onSyncFinished

- Kind: method
- Signature: (self, callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isSyncing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isUsingOfflineMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.sync

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalValue", 
    "getMainValue", 
    "getType", 
    "setAdditionalValue", 
    "setMainValue", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getAdditionalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getMainValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setAdditionalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setMainValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_SummaryView__achvmntCtrl", 
    "_SummaryView__dossier", 
    "_SummaryView__dossierResyncHandler", 
    "_SummaryView__fillDogTagModel", 
    "_SummaryView__fillStatistic", 
    "_SummaryView__getAchievementsBackportTooltipData", 
    "_SummaryView__getAchievementsStats", 
    "_SummaryView__getDogTagBackportTooltipData", 
    "_SummaryView__getEditState", 
    "_SummaryView__getPrevStates", 
    "_SummaryView__getSignificantAchievementsList", 
    "_SummaryView__getStatistic", 
    "_SummaryView__isOtherPlayer", 
    "_SummaryView__itemsCache", 
    "_SummaryView__lobbyContext", 
    "_SummaryView__onAchievementLayoutChanged", 
    "_SummaryView__onAchievementsSettings", 
    "_SummaryView__onEditViewClose", 
    "_SummaryView__onRenewableSubscriptionStatusChanged", 
    "_SummaryView__onServerSettingsChanged", 
    "_SummaryView__openClanStatistic", 
    "_SummaryView__prevRatingRank", 
    "_SummaryView__prevRatingSubRank", 
    "_SummaryView__setPrevAchievementList", 
    "_SummaryView__setPrevStates", 
    "_SummaryView__showNotification", 
    "_SummaryView__uniqueAwardsCount", 
    "_SummaryView__updateClanInfo", 
    "_SummaryView__updateCustomizationsOptions", 
    "_SummaryView__updateCustomizationsVisuals", 
    "_SummaryView__updatePage", 
    "_SummaryView__updateRating", 
    "_SummaryView__updateSettings", 
    "_SummaryView__updateSignificantAchievements", 
    "_SummaryView__updateUserInfo", 
    "_SummaryView__userId", 
    "_getCustomizationData", 
    "_getEvents", 
    "_getListeners", 
    "_onSetIsInCustomizationMode", 
    "_wotPlusCtrl", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__dossierResyncHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillDogTagModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsBackportTooltipData

- Kind: method
- Signature: (self, name, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getDogTagBackportTooltipData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getEditState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getPrevStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getSignificantAchievementsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__isOtherPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementLayoutChanged

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onEditViewClose

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onRenewableSubscriptionStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__openClanStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevAchievementList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__showNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updatePage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSettings

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSignificantAchievements

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateUserInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getCustomizationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._onSetIsInCustomizationMode

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.initialize

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "_initialize", 
    "background", 
    "backgroundDraft", 
    "getAchievementRibbonLength", 
    "getBackgroundDraftType", 
    "getBackgroundOptions", 
    "getBackgroundOptionsType", 
    "getBackgroundType", 
    "getBattlesLeftCount", 
    "getCurrentMastery", 
    "getCurrentRatingRank", 
    "getCurrentRatingSubRank", 
    "getCustomizationButtonTooltip", 
    "getEditState", 
    "getIsCustomizationButtonEnabled", 
    "getIsCustomizationButtonVisible", 
    "getIsEditOpened", 
    "getIsInCustomizationMode", 
    "getIsOtherPlayer", 
    "getIsSuccessfullyEdited", 
    "getIsSummaryEnabled", 
    "getIsWTREnabled", 
    "getLastVisitDate", 
    "getLastVisitTime", 
    "getNumberOfUniqueAwards", 
    "getOtherPlayerInfoType", 
    "getPersonalScore", 
    "getPrevCurrentRatingRank", 
    "getPrevCurrentRatingSubRank", 
    "getPrevPersonalScore", 
    "getRegistrationDate", 
    "getRequiredNumberOfBattles", 
    "getRibbonDraftType", 
    "getRibbonOptions", 
    "getRibbonOptionsType", 
    "getRibbonType", 
    "getSignificantAchievements", 
    "getSignificantAchievementsType", 
    "getStatistic", 
    "getStatisticType", 
    "getTotalAwards", 
    "getTotalMastery", 
    "onAchievementsSettings", 
    "onCustomizationConfirmed", 
    "onCustomizationDiscard", 
    "onSetBackgroundDraft", 
    "onSetIsInCustomizationMode", 
    "onSetRibbonDraft", 
    "otherPlayerInfo", 
    "ribbon", 
    "ribbonDraft", 
    "setAchievementRibbonLength", 
    "setBackgroundOptions", 
    "setBattlesLeftCount", 
    "setCurrentMastery", 
    "setCurrentRatingRank", 
    "setCurrentRatingSubRank", 
    "setCustomizationButtonTooltip", 
    "setEditState", 
    "setIsCustomizationButtonEnabled", 
    "setIsCustomizationButtonVisible", 
    "setIsEditOpened", 
    "setIsInCustomizationMode", 
    "setIsOtherPlayer", 
    "setIsSuccessfullyEdited", 
    "setIsSummaryEnabled", 
    "setIsWTREnabled", 
    "setLastVisitDate", 
    "setLastVisitTime", 
    "setNumberOfUniqueAwards", 
    "setPersonalScore", 
    "setPrevCurrentRatingRank", 
    "setPrevCurrentRatingSubRank", 
    "setPrevPersonalScore", 
    "setRegistrationDate", 
    "setRequiredNumberOfBattles", 
    "setRibbonOptions", 
    "setSignificantAchievements", 
    "setStatistic", 
    "setTotalAwards", 
    "setTotalMastery"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.background

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.backgroundDraft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getAchievementRibbonLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundDraftType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBattlesLeftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCustomizationButtonTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getEditState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsEditOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsInCustomizationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsOtherPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSuccessfullyEdited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getNumberOfUniqueAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getOtherPlayerInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRegistrationDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRequiredNumberOfBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonDraftType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatisticType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.otherPlayerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbonDraft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setAchievementRibbonLength

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBackgroundOptions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBattlesLeftCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentMastery

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingSubRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCustomizationButtonTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setEditState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsEditOpened

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsInCustomizationMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsOtherPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSuccessfullyEdited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSummaryEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsWTREnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setNumberOfUniqueAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingSubRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRegistrationDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRequiredNumberOfBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRibbonOptions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setSignificantAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setStatistic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalMastery

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

### gui.impl.lobby.achievements.summary.summary_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.achievements.summary.summary_view.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

### gui.impl.lobby.achievements.summary.summary_view.WOTPRMainTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.WTRInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_WTRMainTooltip__fillRanks", 
    "_WTRMainTooltip__itemsCache", 
    "_WTRMainTooltip__lobbyContext", 
    "_WTRMainTooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._WTRMainTooltip__fillRanks

- Kind: method
- Signature: (self, model, stages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

### gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker.getStage

- Kind: method
- Signature: (self, wtr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

### gui.impl.lobby.achievements.summary.summary_view._CDN_SYNC_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.achievements.summary.summary_view._logger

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

### gui.impl.lobby.achievements.summary.summary_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.impl.lobby.achievements.summary.summary_view.convertDbIdsToAchievements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.dumpDossier

- Kind: function
- Signature: (dossierItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.fillAchievementModel

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.formatPercent

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.achievements.summary.summary_view.getClanEmblemURL

- Kind: function
- Signature: (clanDbID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getClanRoleString

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getFormattedValue

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getMasteryStatistic

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getNormalizedValue

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getProfileCommonInfo

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.getRating

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.isEditingEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.isLayoutEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.isRareAchievement

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.isSummaryEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.isWTREnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.showAchievementCustomisationEditView

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.showAchievementEditView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.achievements.summary.summary_view.showClanProfileWindow

- Kind: function
- Signature: (clanDbID, clanAbbrev)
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

- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._AnimatedDogTagGradeTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getJoiningTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getMembersFlags (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo — INHERITS → gui.clans.clan_cache.ClanInfo (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EditState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._EditingTooltip__getTooltipType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.EditingTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EmblemSize — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getStats (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.KPITooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.KPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.KPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.KPITypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.toDict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getMainValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setMainValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getAchievementRibbonLength (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundDraftType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptionsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBattlesLeftCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsEditOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsWTREnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getOtherPlayerInfoType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRegistrationDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonDraftType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptionsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievementsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatisticType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setAchievementRibbonLength (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBackgroundOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBattlesLeftCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsEditOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsWTREnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRegistrationDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRibbonOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.background (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.backgroundDraft (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.otherPlayerInfo (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbon (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbonDraft (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__dossierResyncHandler (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillDogTagModel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsStats (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getDogTagBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getPrevStates (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getSignificantAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementLayoutChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementsSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onEditViewClose (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onRenewableSubscriptionStatusChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__openClanStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevAchievementList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevStates (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__showNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsVisuals (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updatePage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateRating (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateUserInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._getCustomizationData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._getEvents (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._getListeners (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView._onSetIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.SummaryView.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__isOtherPlayer (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.SummaryView.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WOTPRMainTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._WTRMainTooltip__fillRanks (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — DECLARES_METHOD → gui.impl.lobby.achievements.summary.summary_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:43Z | runtime_introspection | Read-only REPL inventory: 453 symbols and 433 relationships.
