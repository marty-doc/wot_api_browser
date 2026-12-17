# fun_random_common.fun_battle_mode runtime API

- Module: fun_random_common.fun_battle_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:26Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### fun_random_common.fun_battle_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AbstractBattleMode", 
    "FunRandomBattleMode", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "absolute_import", 
    "fun_random"
  ]
}

### fun_random_common.fun_battle_mode.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_battle_mode.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_battle_mode.AbstractBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 180, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BASE_CHAT_LOG_FLAGS", 
    "_BASE_QUEUE_CONTROLLER_CLASS", 
    "_BASE_WINNER_PROCESSOR_CLASS", 
    "_BATTLE_MGR_NAME", 
    "_BATTLE_RESULTS_CONFIG", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_GAME_SEASON_TYPE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_CLIENT_REPLAY_MODE_TAG", 
    "_CLIENT_SETTINGS_VIEW_ALIAS", 
    "_CLIENT_SM_TYPES", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_GAME_PARAMS_KEY", 
    "_INVITATION_TYPE", 
    "_NEW_VEHICLES_TAGS", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SEASON_MANAGER_TYPE", 
    "_SEASON_TYPE", 
    "_SEASON_TYPE_BY_NAME", 
    "_SM_TYPES", 
    "_SM_TYPE_AUTO_MAINTENANCE", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_UNIT_MGR_NAME", 
    "_VSE_BATTLE_RESULTS_PARSER", 
    "_battleMgrConfig", 
    "_client_DynamicObjectCacheClass", 
    "_client_LobbyContextMenuOptions", 
    "_client_advancedChatComponent", 
    "_client_ammunitionPanelViews", 
    "_client_ammunitionSetupViews", 
    "_client_arenaDescrClass", 
    "_client_arenaInfoKeys", 
    "_client_attackReasonToCode", 
    "_client_awardControllerHandlers", 
    "_client_bannerEntryPointLUIRule", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleChannelController", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleRequiredLibraries", 
    "_client_battleResultStatsCtrlClass", 
    "_client_battleResultsEntryState", 
    "_client_battleResultsReusables", 
    "_client_bonusTokens", 
    "_client_canSelectPrbEntity", 
    "_client_controlModes", 
    "_client_customizationHangarDisabled", 
    "_client_displayedClassTagGetter", 
    "_client_dynamicViewsForMonitoring", 
    "_client_equipmentItems", 
    "_client_equipmentItemsTooltipMovies", 
    "_client_equipmentTriggers", 
    "_client_gameControllers", 
    "_client_gfNotifications", 
    "_client_guiItemsCacheInvalidators", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_limitedUITokensInfos", 
    "_client_lobbyRequiredLibraries", 
    "_client_lootBoxAutoOpenSubFormatters", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerClientFormatters", 
    "_client_messengerServerFormatters", 
    "_client_modeHiddenVehiclesCriteria", 
    "_client_modeSelectorItemsClass", 
    "_client_notificationActionHandlers", 
    "_client_platoonLayouts", 
    "_client_platoonSearchViewClass", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_prebattleCtrlMode", 
    "_client_providerBattleQueue", 
    "_client_readyVehicleCheckers", 
    "_client_seasonControllerHandler", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass", 
    "_client_tokenQuestsSubFormatters", 
    "_client_unitMembersOrderKey", 
    "_client_userMissionPlugins", 
    "_client_vehicleViewStates", 
    "_client_viewsForMonitoring", 
    "_rosterClass", 
    "_server_canCreateUnitMgr", 
    "_server_invitationSquadExtraHandler", 
    "_server_unitAssemblerImpl", 
    "_server_unitAssemblerImplToChecker", 
    "_server_unitAssemblerImplToQueue", 
    "_server_unitChecker", 
    "_server_unitCmdHandlers", 
    "_server_unitConnector", 
    "_server_unitMethodRoles", 
    "registerAmmunitionPanelViews", 
    "registerAmmunitionSetupViews", 
    "registerAttackReasonToCode", 
    "registerAutoMaintenanceSysMsgType", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidatorMethod", 
    "registerBase", 
    "registerBaseSeasonManager", 
    "registerBaseSeasonType", 
    "registerBaseUnit", 
    "registerBattleChannelController", 
    "registerBattleControllersRepository", 
    "registerBattleEntry", 
    "registerBattleResultSysMsgType", 
    "registerBattleResultsConfig", 
    "registerBattleResultsEntryState", 
    "registerCell", 
    "registerClient", 
    "registerClientAdvancedChatComponent", 
    "registerClientArenaInfoKeys", 
    "registerClientAwardControllerHandlers", 
    "registerClientBattleResultReusabled", 
    "registerClientBattleResultsCtrl", 
    "registerClientBonusTokens", 
    "registerClientDynamicViewsForMonitoring", 
    "registerClientEquipmentItems", 
    "registerClientEquipmentTriggers", 
    "registerClientGamefaceNotifications", 
    "registerClientHangarPresets", 
    "registerClientLootBoxAutoOpenSubFormatters", 
    "registerClientNotificationHandlers", 
    "registerClientPlatoon", 
    "registerClientReplay", 
    "registerClientSeasonType", 
    "registerClientSelector", 
    "registerClientSquadFinder", 
    "registerClientSquadSelector", 
    "registerClientSystemMessagesTypes", 
    "registerClientTokenQuestsSubFormatters", 
    "registerClientUserMissionPlugins", 
    "registerClientVehicleTags", 
    "registerClientViewsForMonitoring", 
    "registerCommon", 
    "registerControlModes", 
    "registerCustomizationHangarDecorator", 
    "registerDevReplayMode", 
    "registerDisplayedClassTagGetter", 
    "registerDynamicObjectCache", 
    "registerFairplayVehicleBattleStats", 
    "registerGameControllers", 
    "registerGuiItemsCacheInvalidators", 
    "registerGuiType", 
    "registerHangarEventBanner", 
    "registerLimitedUITokens", 
    "registerLobbyContextMenuOptions", 
    "registerLowPriorityWulfWindows", 
    "registerMessengerClientFormatters", 
    "registerMessengerServerFormatters", 
    "registerNonReplayMode", 
    "registerPrbTypeForWotPlusAssistant", 
    "registerPrebattleCtrlMode", 
    "registerProviderBattleQueue", 
    "registerQueueCtrlMatchmakerStatsName", 
    "registerScaleformRequiredLibraries", 
    "registerSettingsWindow", 
    "registerSharedControllersRepository", 
    "registerSquadTypes", 
    "registerSystemMessagesTypes", 
    "registerVehicleTags", 
    "registerVehicleViewStates", 
    "registerVseBattleResultsParser", 
    "registerWinnerProcessor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._battleMgrConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_advancedChatComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_ammunitionPanelViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_ammunitionSetupViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_arenaInfoKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_attackReasonToCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_awardControllerHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_bannerEntryPointLUIRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleChannelController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultsEntryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultsReusables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_bonusTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_canSelectPrbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_customizationHangarDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_displayedClassTagGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_dynamicViewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentTriggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_gfNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_guiItemsCacheInvalidators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_limitedUITokensInfos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_messengerClientFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_notificationActionHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonSearchViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_prebattleCtrlMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_readyVehicleCheckers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_seasonControllerHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_tokenQuestsSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_unitMembersOrderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_userMissionPlugins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_vehicleViewStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._client_viewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_canCreateUnitMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_invitationSquadExtraHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImplToChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImplToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitCmdHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitConnector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitMethodRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode"
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerAmmunitionPanelViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerAmmunitionSetupViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerAttackReasonToCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBannerEntryPointLUIRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseSeasonManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extConstants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultsEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerCell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientAdvancedChatComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientArenaInfoKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientAwardControllerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBattleResultReusabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBattleResultsCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBonusTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientEquipmentItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientEquipmentTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientGamefaceNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientHangarPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientNotificationHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extConstants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSquadFinder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSquadSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientUserMissionPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientVehicleTags

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extConstants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerControlModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerCustomizationHangarDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerDevReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerDisplayedClassTagGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerDynamicObjectCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerFairplayVehicleBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerGameControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerHangarEventBanner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerLimitedUITokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerLobbyContextMenuOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerLowPriorityWulfWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerMessengerClientFormatters

- Kind: method
- Signature: (self, extGuiConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extGuiConstants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerMessengerServerFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerNonReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadoutType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerPrebattleCtrlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerProviderBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Kind: method
- Signature: (self, matchmakerStatsSectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matchmakerStatsSectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerScaleformRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerSharedControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerSquadTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerVehicleViewStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerVseBattleResultsParser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.AbstractBattleMode.registerWinnerProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_battle_mode.AbstractBattleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random_common.fun_battle_mode.FunRandomBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_RESULTS_CONFIG", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_ROSTER_TYPE", 
    "_SM_TYPES", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_UNIT_MGR_NAME", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

### fun_random_common.fun_battle_mode.FunRandomBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random_common.fun_battle_mode.FunRandomBattleMode"
}

### fun_random_common.fun_battle_mode.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_battle_mode.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### fun_random_common.fun_battle_mode.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### fun_random_common.fun_battle_mode.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_battle_mode.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random_common.fun_battle_mode.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random_common.fun_battle_mode.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_battle_mode.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random_common.fun_battle_mode.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBase (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerCell (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClient (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerCommon (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_METHOD → fun_random_common.fun_battle_mode.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._rosterClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- fun_random_common.fun_battle_mode.AbstractBattleMode — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_battle_mode.FunRandomBattleMode — DECLARES_PROPERTY → fun_random_common.fun_battle_mode.FunRandomBattleMode._rosterClass (Runtime property descriptor)
- fun_random_common.fun_battle_mode.FunRandomBattleMode — INHERITS → constants_utils.AbstractBattleMode (Runtime class __bases__)
- fun_random_common.fun_battle_mode.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- fun_random_common.fun_battle_mode.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_battle_mode.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- fun_random_common.fun_battle_mode.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_battle_mode.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- fun_random_common.fun_battle_mode.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_battle_mode — IMPORTS → fun_random_common.battle_results.fun_random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:26Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 161 relationships.
