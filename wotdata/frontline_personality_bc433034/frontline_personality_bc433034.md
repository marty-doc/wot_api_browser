# frontline_personality runtime API

- Module: frontline_personality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:06Z
- Symbols: 260
- Resources: 0

## Runtime symbols

### frontline_personality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AbstractBattleMode", 
    "AccountSettings", 
    "BATTLE_EXT_PACKAGES", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientFrontlineBattleMode", 
    "ClientFrontlineTrainingBattleMode", 
    "EPICBATTLES_ALIASES", 
    "FLLookAtKillerMode", 
    "FrontlineEventBanner", 
    "HAS_DEV_RESOURCES", 
    "KEY_SETTINGS", 
    "LOBBY_EXT_PACKAGES", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ViewAlias", 
    "absolute_import", 
    "extendIntroByType", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "gui_constants", 
    "init", 
    "initFLLimitedUIIDs", 
    "initHangarGuiConsts", 
    "isEpicBattlesEntryPointAvailable", 
    "preInit", 
    "registerFLBattleRepositories", 
    "registerFLEquipmentController", 
    "registerFLEquipmentsItems", 
    "registerFLPrebattles", 
    "registerFLScaleform", 
    "registerQuestFlags", 
    "start"
  ]
}

### frontline_personality.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### frontline_personality.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### frontline_personality.AbstractBattleMode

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

### frontline_personality.AbstractBattleMode._battleMgrConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_advancedChatComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_ammunitionPanelViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_ammunitionSetupViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_arenaInfoKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_attackReasonToCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_awardControllerHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_bannerEntryPointLUIRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleChannelController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleResultsEntryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_battleResultsReusables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_bonusTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_canSelectPrbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_customizationHangarDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_displayedClassTagGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_dynamicViewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_equipmentItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_equipmentTriggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_gfNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_guiItemsCacheInvalidators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_limitedUITokensInfos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_messengerClientFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_notificationActionHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_platoonSearchViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_prebattleCtrlMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_readyVehicleCheckers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_seasonControllerHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_tokenQuestsSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_unitMembersOrderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_userMissionPlugins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_vehicleViewStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._client_viewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_canCreateUnitMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_invitationSquadExtraHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitAssemblerImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitAssemblerImplToChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitAssemblerImplToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitCmdHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitConnector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode._server_unitMethodRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

### frontline_personality.AbstractBattleMode.registerAmmunitionPanelViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerAmmunitionSetupViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerAttackReasonToCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBannerEntryPointLUIRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBaseSeasonManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBaseSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBaseUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleResultSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleResultsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerBattleResultsEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerCell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientAdvancedChatComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientArenaInfoKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientAwardControllerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientBattleResultReusabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientBattleResultsCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientBonusTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientEquipmentItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientEquipmentTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientGamefaceNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientHangarPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientNotificationHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientSquadFinder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientSquadSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientUserMissionPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientVehicleTags

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerClientViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerControlModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerCustomizationHangarDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerDevReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerDisplayedClassTagGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerDynamicObjectCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerFairplayVehicleBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerGameControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerHangarEventBanner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerLimitedUITokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerLobbyContextMenuOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerLowPriorityWulfWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerMessengerClientFormatters

- Kind: method
- Signature: (self, extGuiConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerMessengerServerFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerNonReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerPrebattleCtrlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerProviderBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Kind: method
- Signature: (self, matchmakerStatsSectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerScaleformRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerSharedControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerSquadTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerVehicleViewStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerVseBattleResultsParser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AbstractBattleMode.registerWinnerProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AbstractBattleMode", 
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

### frontline_personality.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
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

### frontline_personality.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### frontline_personality.CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_personality.ClientFrontlineBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_client_ammunitionPanelViews", 
    "_client_ammunitionSetupViews", 
    "_client_bannerEntryPointLUIRule", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleRequiredLibraries", 
    "_client_controlModes", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_providerBattleQueue"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

### frontline_personality.ClientFrontlineBattleMode._client_ammunitionPanelViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_ammunitionSetupViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointLUIRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

### frontline_personality.ClientFrontlineTrainingBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_PREBATTLE_TYPE"
  ], 
  "bases": [
    "frontline_personality.ClientFrontlineBattleMode"
  ]
}

### frontline_personality.EPICBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EPIC_BATTLES_ENTRY_POINT", 
    "EPIC_BATTLES_PRIME_TIME_ALIAS", 
    "EPIC_BATTLES_PROGRESS_INFO_ALIAS", 
    "EPIC_BATTLES_VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_personality.FLLookAtKillerMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_canSwitchToAllyVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.LookAtKillerMode"
  ]
}

### frontline_personality.FLLookAtKillerMode._canSwitchToAllyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FLLookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/fl_kill_cam_mode.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_FrontlineEventBanner__epicController", 
    "_FrontlineEventBanner__eventsService", 
    "_FrontlineEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "hasRewards", 
    "isMode", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### frontline_personality.FrontlineEventBanner._FrontlineEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.FrontlineEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline_personality.FrontlineEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.FrontlineEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

### frontline_personality.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### frontline_personality.KEY_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline_personality.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_personality.PREBATTLE_TYPE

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

### frontline_personality.QUEUE_TYPE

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

### frontline_personality.ViewAlias

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### frontline_personality.extendIntroByType

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline_personality.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline_personality.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.initFLLimitedUIIDs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_gui_constants.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.initHangarGuiConsts

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.isEpicBattlesEntryPointAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline_personality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline_personality.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerFLBattleRepositories

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/repositories.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerFLEquipmentController

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerFLEquipmentsItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerFLPrebattles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerFLScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.registerQuestFlags

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/hangar/hangar_quest_flags.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline_personality.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline_personality.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBase (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerCell (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClient (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerCommon (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_METHOD → frontline_personality.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._rosterClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — DECLARES_PROPERTY → frontline_personality.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- frontline_personality.AbstractBattleMode — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._getValue (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._readSection (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._readUserSection (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings._setValue (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.clearCache (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.convert (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getBattleHints (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getCounters (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getFavorites (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getFilter (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getFilterDefault (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getManualData (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getNewbieHints (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getNotifications (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getUIFlag (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.isCleanPC (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.rebindKey (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setBattleHints (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setCounters (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setFavorites (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setFilter (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setManualData (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setNewbieHints (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setNotifications (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setSettings (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setUIFlag (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings — DECLARES_METHOD → frontline_personality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- frontline_personality.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_controlModes (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — DECLARES_PROPERTY → frontline_personality.ClientFrontlineBattleMode._client_providerBattleQueue (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode — INHERITS → constants_utils.AbstractBattleMode (Runtime class __bases__)
- frontline_personality.ClientFrontlineTrainingBattleMode — INHERITS → frontline_personality.ClientFrontlineBattleMode (Runtime class __bases__)
- frontline_personality.EPICBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.FLLookAtKillerMode — DECLARES_METHOD → frontline_personality.FLLookAtKillerMode._canSwitchToAllyVehicle (Runtime class dictionary)
- frontline_personality.FLLookAtKillerMode — INHERITS → AvatarInputHandler.kill_cam_modes.LookAtKillerMode (Runtime class __bases__)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner._FrontlineEventBanner__onUpdate (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.createToolTipContent (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.onAppear (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.onClick (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.onDisappear (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_METHOD → frontline_personality.FrontlineEventBanner.prepare (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.bannerState (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.borderColor (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.eventEndDate (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.eventStartDate (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.hasRewards (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.isMode (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.playAppearAnim (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — DECLARES_PROPERTY → frontline_personality.FrontlineEventBanner.timerValue (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- frontline_personality.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline_personality.ViewAlias — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- frontline_personality.ViewAlias — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- frontline_personality — IMPORTS → frontline.gui.gui_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:06Z | runtime_introspection | Read-only REPL inventory: 260 symbols and 241 relationships.
