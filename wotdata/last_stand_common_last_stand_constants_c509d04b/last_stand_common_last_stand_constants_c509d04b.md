# last_stand_common.last_stand_constants runtime API

- Module: last_stand_common.last_stand_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:22Z
- Symbols: 246
- Resources: 0

## Runtime symbols

### last_stand_common.last_stand_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 91, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_TO_LEVEL", 
    "ARENA_GUI_TYPE", 
    "ARTEFACT_ID_MASK", 
    "ATTACK_REASON", 
    "AbstractBattleMode", 
    "ArtefactType", 
    "ArtefactTypeOpen", 
    "ArtefactsSettings", 
    "BATTLE_EVENT_TYPE", 
    "BET", 
    "BOOSTER_FACTOR_NAMES", 
    "BOOSTER_FACTOR_OPERATIONS", 
    "BattleChatCommandExtProcessorType", 
    "BoostersSettings", 
    "CLIENT_UNIT_CMD", 
    "CONTINUOUS_TURRET_ROTATION_TAG", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "ConstInjector", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "DailyMissionsSettings", 
    "DamageResistanceReason", 
    "DifficultyLevelToken", 
    "DifficultyMissionsSettings", 
    "ENEMY_ROLE_TAG_PREFIX", 
    "ExtBattleChatCommand", 
    "FORBIDDEN_VEHICLE_TAGS", 
    "INVALID_BATTLE_PLACE", 
    "INVALID_PHASE", 
    "INVITATION_TYPE", 
    "LAST_STAND_ARENA_BONUS_TYPES", 
    "LAST_STAND_BATTLE_PARAMS_KEY", 
    "LAST_STAND_GAME_PARAMS_KEY", 
    "LAST_STAND_QUEUE_TYPES", 
    "LSBuffSequenceVisibilityMode", 
    "LSMarkerComponentNames", 
    "LSMarkersType", 
    "LSRepairReason", 
    "LSSoulsChangeReason", 
    "LS_ADD_PARAM_BOOSTERS_KEY", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "LS_BATTLE_CHAT_COMMAND_SETTINGS", 
    "LS_BOMBER_ACTIVATE_REASON", 
    "LS_BOSS_ROLE_TAG", 
    "LS_BUILT_IN_EQUIPMENT", 
    "LS_CHAT_CHANNELS", 
    "LS_DEFAULT_AUTO_MAINTENANCE", 
    "LS_EMPTY_SLOTS_EQ", 
    "LS_EXTRA_DATA_BOOSTERS_KEY", 
    "LS_INFO_PDATA_KEY", 
    "LS_INVENTORY_PDATA_KEY", 
    "LS_OBELISK_ACTIVE_TIME", 
    "LS_OBELISK_VEH_MARKER", 
    "LS_PLAYER_INFO_BOOSTERS_KEY", 
    "LS_QUESTS_PREFIX", 
    "LS_ROLE_PREFIX", 
    "LS_TOKENS_PREFIX", 
    "LS_VEHILCE_DAILY_QUEST", 
    "LastStandBattleMode", 
    "MarkerType", 
    "MsgDataCacheKeys", 
    "OBELISK_ROLE_TAG", 
    "PLAYERS_TEAM", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "ProgressPointsSettings", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_TOKEN_DIFFICULTY_LEVEL", 
    "REQUIRED_VEHICLE_TAGS", 
    "ROSTER_TYPE", 
    "SOULS_CHANGE_REASON_TO_BOOSTER_FACTOR_NAMES", 
    "ShopSettings", 
    "StoryPointsSettings", 
    "TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE", 
    "UNIT_ASSEMBLER_CONFIG_NAME", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_INFO_BOOSTERS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_MGR_FLAGS", 
    "UnitAssemblerImplType", 
    "UnitBase", 
    "absolute_import", 
    "arena_bonus_type_caps", 
    "constants", 
    "enum", 
    "ls_results", 
    "registerLoggingParams"
  ]
}

### last_stand_common.last_stand_constants.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LAST_STAND", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ARTEFACT_ID_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.AbstractBattleMode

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

### last_stand_common.last_stand_constants.AbstractBattleMode._battleMgrConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_advancedChatComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionPanelViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionSetupViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaInfoKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_attackReasonToCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_awardControllerHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointLUIRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleChannelController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsEntryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsReusables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bonusTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_canSelectPrbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_customizationHangarDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_displayedClassTagGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_dynamicViewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentTriggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_gfNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_guiItemsCacheInvalidators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_limitedUITokensInfos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerClientFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_notificationActionHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonSearchViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prebattleCtrlMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_readyVehicleCheckers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_seasonControllerHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_tokenQuestsSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_unitMembersOrderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_userMissionPlugins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_vehicleViewStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._client_viewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_canCreateUnitMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_invitationSquadExtraHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitCmdHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitConnector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitMethodRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionPanelViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionSetupViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAttackReasonToCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointLUIRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAdvancedChatComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientArenaInfoKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAwardControllerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultReusabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultsCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBonusTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientGamefaceNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientHangarPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientNotificationHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadFinder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientUserMissionPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientVehicleTags

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerControlModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCustomizationHangarDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDevReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDisplayedClassTagGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDynamicObjectCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerFairplayVehicleBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGameControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerHangarEventBanner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLimitedUITokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLobbyContextMenuOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLowPriorityWulfWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerClientFormatters

- Kind: method
- Signature: (self, extGuiConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerServerFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerNonReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerPrebattleCtrlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerProviderBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Kind: method
- Signature: (self, matchmakerStatsSectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerScaleformRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSharedControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSquadTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleViewStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVseBattleResultsParser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.AbstractBattleMode.registerWinnerProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode", 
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

### last_stand_common.last_stand_constants.ArtefactType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FINAL", 
    "KING_REWARD", 
    "SOUND", 
    "TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ArtefactTypeOpen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTOMATICALLY", 
    "MANUALLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ArtefactsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "_extra_attrs"
  ], 
  "bases": [
    "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### last_stand_common.last_stand_constants.BET.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "critsCount", 
      "attackReasonID", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127", 
      "False", 
      "16", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "damage", 
      "attackReasonID", 
      "isBurst", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isRoleAction", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "127", 
      "False", 
      "16", 
      "False", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isVisible", 
      "isDirect", 
      "isRoleAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedCrits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BET.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedVisibility"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.BOOSTER_FACTOR_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.BOOSTER_FACTOR_OPERATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADD", 
    "ADD_PERCENT", 
    "ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALLY_PLAYER", 
    "COMMENDATIONS_PLAYER", 
    "ENEMY_PLAYER", 
    "NO_PROCESS_COMMAND", 
    "TEAM_BROADCAST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand_common.last_stand_constants.BoostersSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.CONTINUOUS_TURRET_ROTATION_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.CURRENT_QUEUE_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.DEFAULT_DIFFICULTY_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.DailyMissionsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BADGE_MISSION_QUEST", 
    "DAILY_MISSION_QUEST_PREFIX", 
    "DAILY_MISSION_TOKEN_FORMAT", 
    "DAILY_MISSION_TOKEN_PREFIX", 
    "DAILY_MISSION_TOKEN_TTL", 
    "TOKEN_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.DamageResistanceReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_DAMAGE_SHIELD", 
    "LS_INVISIBILITY_BUFF", 
    "LS_MODULES_INVULNERABILITY_BUFF", 
    "LS_NITRO", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.DamageResistanceReason", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.DifficultyLevelToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCESS_REQUIRED", 
    "ALL_LEVELS", 
    "ALWAYS_AVIABLED", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.DifficultyMissionsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DIFFICULTY_MISSISONS_QUEST_PREFFIX", 
    "DIFFICULTY_MISSISONS_QUEST_TPL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ENEMY_ROLE_TAG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExtBattleChatCommand(name, markerType, cooldownPeriod, processorType, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "markerType", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "processorType", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExtBattleChatCommand object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExtBattleChatCommand object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.cooldownPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.markerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.msgOnMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.msgText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.processorType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.senderVehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotificationReply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand.vehMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

### last_stand_common.last_stand_constants.INVALID_BATTLE_PLACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.INVALID_PHASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.LAST_STAND_BATTLE_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LAST_STAND_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "OTHERS", 
    "SELF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand_common.last_stand_constants.LSMarkerComponentNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LSMarkersType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LSRepairReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC_REPAIR", 
    "NONE", 
    "REPAIR_BY_AOE_ABILITY_VAMPIRE", 
    "REPAIR_BY_AOE_TEAM_REPAIR_KIT", 
    "REPAIR_BY_INFINITE_REGENERATION", 
    "REPAIR_BY_OBELISK", 
    "REPAIR_BY_PASSIVE_VAMPIRE", 
    "REPAIR_BY_SELF_SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LSSoulsChangeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CAPACITY", 
    "CHEAT", 
    "COLLECTOR", 
    "COLLECTOR_RESET", 
    "EQUIPMENT_USED", 
    "INITIAL_GRANT", 
    "PHASE_PROGRESS", 
    "PHASE_START", 
    "PICK_UP", 
    "RESPAWN", 
    "VEHICLE_DEATH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LS_ADD_PARAM_BOOSTERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_BATTLE_CHAT_COMMANDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_OBELISK", 
    "LS_OBELISK_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LS_BOSS_ROLE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_CHAT_CHANNELS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LS_CHAT_CHANNEL", 
    "LS_CHAT_CHANNEL_EASY", 
    "LS_CHAT_CHANNEL_HARD", 
    "LS_CHAT_CHANNEL_MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LS_DEFAULT_AUTO_MAINTENANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand_common.last_stand_constants.LS_EXTRA_DATA_BOOSTERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_INFO_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_INVENTORY_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_OBELISK_ACTIVE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand_common.last_stand_constants.LS_OBELISK_VEH_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_PLAYER_INFO_BOOSTERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_QUESTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_ROLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_TOKENS_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_VEHILCE_DAILY_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LastStandBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_MGR_NAME", 
    "_BATTLE_PARAMS_KEY", 
    "_BATTLE_RESULTS_CONFIG", 
    "_CLIENT_SM_TYPES", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_GAME_PARAMS_KEY", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SM_TYPES", 
    "_SM_TYPE_AUTO_MAINTENANCE", 
    "_SM_TYPE_BATTLE_PASS_POINTS_MESSAGE", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_SM_TYPE_DIFFICULTY_OPEN_MESSAGE", 
    "_SM_TYPE_LS_INVOICE_RECEIVED", 
    "_SM_TYPE_PROGRESS_POINTS_MESSAGE", 
    "_SM_TYPE_PURCHASE_BUNDLE_FOR_GOLD_MESSAGE", 
    "_SM_TYPE_REWARD_CONGRATS", 
    "_UNIT_MGR_FLAGS", 
    "_UNIT_MGR_NAME", 
    "_client_attackReasonToCode", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

### last_stand_common.last_stand_constants.LastStandBattleMode._client_attackReasonToCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.LastStandBattleMode"
}

### last_stand_common.last_stand_constants.LastStandBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.LastStandBattleMode"
}

### last_stand_common.last_stand_constants.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand_common.last_stand_constants.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.last_stand_constants.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.last_stand_constants.MsgDataCacheKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "ARTEFACTS", 
    "DIFFICULTIES", 
    "DIFFICULTY_MISSISONS", 
    "NARRATIVE_STORY_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.OBELISK_ROLE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.PLAYERS_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.QUEUE_TYPE_TO_TOKEN_DIFFICULTY_LEVEL

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### last_stand_common.last_stand_constants.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ShopSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PURCHASED_SUFFIX", 
    "SHOP_BUNDLE_PREFFIX", 
    "TOKEN_TTL", 
    "WG_MONEY_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.StoryPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TOKEN_LIMIT", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### last_stand_common.last_stand_constants.UNIT_ASSEMBLER_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_DIFFICULTY_LEVELS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_INFO_BOOSTERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_LS_EXTRA_DATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.UnitAssemblerImplType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UnitAssemblerImplType", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.registerLoggingParams

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/last_stand_constants.py", 
    "first_line": 228, 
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

- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS — INHERITS → arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- last_stand_common.last_stand_constants.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBase (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerCell (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClient (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerCommon (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_METHOD → last_stand_common.last_stand_constants.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._rosterClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ArtefactTypeOpen — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ArtefactType — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ArtefactsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE — INHERITS → BattleFeedbackCommon.BATTLE_EVENT_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.packCrits (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.packDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.packVisibility (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.unpackAttackReason (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.unpackCrits (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.unpackDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.unpackEntityDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET — DECLARES_METHOD → last_stand_common.last_stand_constants.BET.unpackVisibility (Runtime class dictionary)
- last_stand_common.last_stand_constants.BOOSTER_FACTOR_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.BOOSTER_FACTOR_OPERATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand_common.last_stand_constants.BoostersSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- last_stand_common.last_stand_constants.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ConstInjector — DECLARES_METHOD → last_stand_common.last_stand_constants.ConstInjector._isEligible (Runtime class dictionary)
- last_stand_common.last_stand_constants.ConstInjector — DECLARES_METHOD → last_stand_common.last_stand_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- last_stand_common.last_stand_constants.ConstInjector — DECLARES_METHOD → last_stand_common.last_stand_constants.ConstInjector.inject (Runtime class dictionary)
- last_stand_common.last_stand_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DailyMissionsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DamageResistanceReason — INHERITS → constants.DamageResistanceReason (Runtime class __bases__)
- last_stand_common.last_stand_constants.DamageResistanceReason — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.DifficultyLevelToken — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DifficultyMissionsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_METHOD → last_stand_common.last_stand_constants.ExtBattleChatCommand._asdict (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_METHOD → last_stand_common.last_stand_constants.ExtBattleChatCommand._make (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_METHOD → last_stand_common.last_stand_constants.ExtBattleChatCommand._replace (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.cooldownPeriod (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.markerType (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.msgOnMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.msgText (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.name (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.processorType (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.senderVehMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotification (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotificationReply (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — DECLARES_PROPERTY → last_stand_common.last_stand_constants.ExtBattleChatCommand.vehMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand_common.last_stand_constants.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSMarkerComponentNames — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSMarkersType — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSRepairReason — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSSoulsChangeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LS_BATTLE_CHAT_COMMANDS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LS_CHAT_CHANNELS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LastStandBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.LastStandBattleMode._client_attackReasonToCode (Runtime property descriptor)
- last_stand_common.last_stand_constants.LastStandBattleMode — DECLARES_PROPERTY → last_stand_common.last_stand_constants.LastStandBattleMode._rosterClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.LastStandBattleMode — INHERITS → constants_utils.AbstractBattleMode (Runtime class __bases__)
- last_stand_common.last_stand_constants.MarkerType — DECLARES_METHOD → last_stand_common.last_stand_constants.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand_common.last_stand_constants.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand_common.last_stand_constants.MsgDataCacheKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ShopSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.StoryPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- last_stand_common.last_stand_constants.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.UnitAssemblerImplType — INHERITS → UnitBase.UnitAssemblerImplType (Runtime class __bases__)
- last_stand_common.last_stand_constants.UnitAssemblerImplType — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants — IMPORTS → UnitBase (Runtime module namespace reference)
- last_stand_common.last_stand_constants — IMPORTS → arena_bonus_type_caps (Runtime module namespace reference)
- last_stand_common.last_stand_constants — IMPORTS → constants (Runtime module namespace reference)
- last_stand_common.last_stand_constants — IMPORTS → enum (Runtime module namespace reference)
- last_stand_common.last_stand_constants — IMPORTS → last_stand_common.battle_results.ls_results (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:22Z | runtime_introspection | Read-only REPL inventory: 246 symbols and 231 relationships.
