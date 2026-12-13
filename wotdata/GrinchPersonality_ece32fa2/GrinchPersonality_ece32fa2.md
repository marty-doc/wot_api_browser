# GrinchPersonality runtime API

- Module: GrinchPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:01Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### GrinchPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AIH_COMMANDS_DESC_MAP", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_CAP_COMPONENTS", 
    "ARENA_GUI_TYPE", 
    "AbilityBinderCommand", 
    "AccountSettings", 
    "AchievementFormatter", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientGrinchBattleMode", 
    "FUNCTIONAL_FLAG", 
    "GRINCH_HANGAR_ALIASES", 
    "GameSeasonType", 
    "GrinchBattleMode", 
    "GrinchClientArenaComponents", 
    "GrinchCongratulationsMessageFormatter", 
    "GrinchHitDirectionController", 
    "GrinchHitDirectionControllerPlayer", 
    "GrinchProgressionRewardsSyncFormatter", 
    "GrinchPunishWindowHandler", 
    "GrinchRewardsHandler", 
    "GrinchVisualStateGOStorage", 
    "IPerformanceAnalyzer", 
    "KEY_SETTINGS", 
    "PREBATTLE_ACTION_NAME", 
    "PerformanceAnalyzer", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "addAttackReasonTypesFromExtension", 
    "addDamageInfoCodes", 
    "extendAccountSettings", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "grinch_constants", 
    "grinch_gui_constants", 
    "init", 
    "initCommonTypes", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "initSquadCommonTypes", 
    "preInit", 
    "registerAwardControllerHandler", 
    "registerGrinchHangarPresets", 
    "registerGrinchQuestsSorting", 
    "registerGrinchUnitRestrictionMessages", 
    "registerHitDirectionController", 
    "registerIgnoredModeForAutoSelectVehicle", 
    "start"
  ]
}

### GrinchPersonality.ARENA_BONUS_TYPE_CAPS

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
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.ARENA_GUI_TYPE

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
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.AbilityBinderCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### GrinchPersonality.AbilityBinderCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AbilityBinderCommand"
}

### GrinchPersonality.AccountSettings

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

### GrinchPersonality.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AccountSettings"
}

### GrinchPersonality.AchievementFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HIDDEN_ACHIEVES", 
    "_HIDDEN_BADGE_IDS", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### GrinchPersonality.AchievementFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

### GrinchPersonality.AchievementFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

### GrinchPersonality.AchievementFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

### GrinchPersonality.AchievementFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

### GrinchPersonality.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchPersonality.CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchPersonality.ClientGrinchBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_GAME_SEASON_TYPE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_client_LobbyContextMenuOptions", 
    "_client_arenaDescrClass", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleResultStatsCtrlClass", 
    "_client_controlModes", 
    "_client_gameControllers", 
    "_client_hangarEventBannerType", 
    "_client_lobbyRequiredLibraries", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerClientFormatters", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_notificationActionHandlers", 
    "_client_platoonLayouts", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_providerBattleQueue", 
    "_client_seasonControllerHandler", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass"
  ], 
  "bases": [
    "grinch_common.grinch_battle_mode.GrinchBattleMode"
  ]
}

### GrinchPersonality.ClientGrinchBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_messengerClientFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_notificationActionHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_seasonControllerHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.ClientGrinchBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

### GrinchPersonality.FUNCTIONAL_FLAG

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
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.GRINCH_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchPersonality.GameSeasonType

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
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.GrinchBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_RESULTS_CONFIG", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SEASON_MANAGER_TYPE", 
    "_SEASON_TYPE", 
    "_SEASON_TYPE_BY_NAME", 
    "_SM_TYPES", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

### GrinchPersonality.GrinchBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.GrinchBattleMode"
}

### GrinchPersonality.GrinchClientArenaComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchPersonality.GrinchCongratulationsMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchCongratulationsMessageFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### GrinchPersonality.GrinchCongratulationsMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchCongratulationsMessageFormatter"
}

### GrinchPersonality.GrinchHitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DAMAGE_PULL_CLASS"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### GrinchPersonality.GrinchHitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer"
  ]
}

### GrinchPersonality.GrinchProgressionRewardsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
  ]
}

### GrinchPersonality.GrinchProgressionRewardsSyncFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchProgressionRewardsSyncFormatter"
}

### GrinchPersonality.GrinchPunishWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

### GrinchPersonality.GrinchPunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.GrinchPunishWindowHandler"
}

### GrinchPersonality.GrinchRewardsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_GrinchRewardsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

### GrinchPersonality.GrinchRewardsHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchRewardsHandler"
}

### GrinchPersonality.GrinchRewardsHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchRewardsHandler"
}

### GrinchPersonality.GrinchVisualStateGOStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "retrieveGO", 
    "storeGO"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### GrinchPersonality.GrinchVisualStateGOStorage.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

### GrinchPersonality.GrinchVisualStateGOStorage.retrieveGO

- Kind: method
- Signature: (self, vehicleGameObjectId, componentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

### GrinchPersonality.GrinchVisualStateGOStorage.storeGO

- Kind: method
- Signature: (self, vehicleGameObjectId, componentName, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

### GrinchPersonality.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### GrinchPersonality.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.IPerformanceAnalyzer"
}

### GrinchPersonality.KEY_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchPersonality.PREBATTLE_ACTION_NAME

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

### GrinchPersonality.PerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PerformanceAnalyzer__analyzeClientSystem", 
    "_PerformanceAnalyzer__settingsCore", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer"
  ]
}

### GrinchPersonality.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem

- Kind: method
- Signature: (self, groupLimitMap, defaultGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.PerformanceAnalyzer"
}

### GrinchPersonality.PerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchPersonality.PerformanceAnalyzer"
}

### GrinchPersonality.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.addAttackReasonTypesFromExtension

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.addDamageInfoCodes

- Kind: function
- Signature: (infoCodesPerAttackReason, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.extendAccountSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.initCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.initGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.initSquadCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerAwardControllerHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerGrinchHangarPresets

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerGrinchQuestsSorting

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerGrinchUnitRestrictionMessages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerHitDirectionController

- Kind: function
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.registerIgnoredModeForAutoSelectVehicle

- Kind: function
- Signature: (modeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchPersonality.start

- Kind: function
- Signature: ()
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

- GrinchPersonality.ARENA_BONUS_TYPE_CAPS — INHERITS → arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- GrinchPersonality.ARENA_BONUS_TYPE_CAPS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- GrinchPersonality.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.AbilityBinderCommand — DECLARES_METHOD → GrinchPersonality.AbilityBinderCommand.handleKeyEvent (Runtime class dictionary)
- GrinchPersonality.AbilityBinderCommand — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._getValue (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._readSection (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings._setValue (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.clearCache (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.convert (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getCounters (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getFilter (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getManualData (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setCounters (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setFilter (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setManualData (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings — DECLARES_METHOD → GrinchPersonality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchPersonality.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchPersonality.AchievementFormatter — DECLARES_METHOD → GrinchPersonality.AchievementFormatter.canBeEmpty (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter — DECLARES_METHOD → GrinchPersonality.AchievementFormatter.format (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter — DECLARES_METHOD → GrinchPersonality.AchievementFormatter.isAsync (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter — DECLARES_METHOD → GrinchPersonality.AchievementFormatter.isNotify (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- GrinchPersonality.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchPersonality.CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_arenaDescrClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_battleControllersRepository (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_battleEntry (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_controlModes (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_gameControllers (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_platoonLayouts (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_platoonViewClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_prbEntityClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_providerBattleQueue (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_selectorColumn (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.ClientGrinchBattleMode._client_squadFinderClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode — INHERITS → grinch_common.grinch_battle_mode.GrinchBattleMode (Runtime class __bases__)
- GrinchPersonality.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- GrinchPersonality.GRINCH_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchPersonality.GameSeasonType — INHERITS → constants.GameSeasonType (Runtime class __bases__)
- GrinchPersonality.GameSeasonType — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.GrinchBattleMode — DECLARES_PROPERTY → GrinchPersonality.GrinchBattleMode._rosterClass (Runtime property descriptor)
- GrinchPersonality.GrinchBattleMode — INHERITS → constants_utils.AbstractBattleMode (Runtime class __bases__)
- GrinchPersonality.GrinchClientArenaComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchPersonality.GrinchCongratulationsMessageFormatter — DECLARES_METHOD → GrinchPersonality.GrinchCongratulationsMessageFormatter.format (Runtime class dictionary)
- GrinchPersonality.GrinchCongratulationsMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchHitDirectionControllerPlayer — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer (Runtime class __bases__)
- GrinchPersonality.GrinchHitDirectionController — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter — DECLARES_METHOD → GrinchPersonality.GrinchProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter — INHERITS → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchPunishWindowHandler — DECLARES_PROPERTY → GrinchPersonality.GrinchPunishWindowHandler.channelType (Runtime property descriptor)
- GrinchPersonality.GrinchPunishWindowHandler — INHERITS → gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- GrinchPersonality.GrinchRewardsHandler — DECLARES_METHOD → GrinchPersonality.GrinchRewardsHandler._needToShowAward (Runtime class dictionary)
- GrinchPersonality.GrinchRewardsHandler — DECLARES_METHOD → GrinchPersonality.GrinchRewardsHandler._showAward (Runtime class dictionary)
- GrinchPersonality.GrinchRewardsHandler — INHERITS → gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- GrinchPersonality.GrinchVisualStateGOStorage — DECLARES_METHOD → GrinchPersonality.GrinchVisualStateGOStorage.destroy (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage — DECLARES_METHOD → GrinchPersonality.GrinchVisualStateGOStorage.retrieveGO (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage — DECLARES_METHOD → GrinchPersonality.GrinchVisualStateGOStorage.storeGO (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- GrinchPersonality.IPerformanceAnalyzer — DECLARES_METHOD → GrinchPersonality.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- GrinchPersonality.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- GrinchPersonality.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- GrinchPersonality.PerformanceAnalyzer — DECLARES_METHOD → GrinchPersonality.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem (Runtime class dictionary)
- GrinchPersonality.PerformanceAnalyzer — DECLARES_METHOD → GrinchPersonality.PerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- GrinchPersonality.PerformanceAnalyzer — INHERITS → grinch.skeletons.performance_analyzer.IPerformanceAnalyzer (Runtime class __bases__)
- GrinchPersonality.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- GrinchPersonality — IMPORTS → grinch.gui.grinch_gui_constants (Runtime module namespace reference)
- GrinchPersonality — IMPORTS → grinch_common.grinch_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 134 relationships.
