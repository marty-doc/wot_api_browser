# constants_utils runtime API

- Module: constants_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:45Z
- Symbols: 218
- Resources: 0

## Runtime symbols

### constants_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "ARENA_BONUS_MASK", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "ARENA_BONUS_TYPE_TO_QUEUE_TYPE", 
    "ARENA_GUI_TYPE", 
    "ARENA_GUI_TYPE_LABEL", 
    "ATTACK_REASONS", 
    "ATTACK_REASON_INDICES", 
    "AbstractBattleMode", 
    "BATTLE_EVENT_TYPE", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "CMD_NAMES", 
    "ConstInjector", 
    "ConstInjectorMeta", 
    "DAMAGE_INFO_CODES", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DAMAGE_INFO_INDICES", 
    "INBATTLE_CONFIGS", 
    "INVITATION_TYPE", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER_EXT", 
    "PREBATTLE_TYPE_NAMES", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_BY_UNIT_MGR_ROSTER", 
    "QUEUE_TYPE_IDS", 
    "QUEUE_TYPE_NAMES", 
    "ROSTER_TYPE", 
    "ROSTER_TYPE_TO_CLASS", 
    "SEASON_NAME_BY_TYPE", 
    "SEASON_TYPE_BY_NAME", 
    "SoftException", 
    "UNIT_ASSEMBLER_IMPL_IDS", 
    "UNIT_ASSEMBLER_IMPL_NAMES", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "UNIT_ERROR", 
    "UNIT_MGR_FLAGS_TO_INVITATION_TYPE", 
    "UNIT_MGR_FLAGS_TO_PREBATTLE_TYPE", 
    "UNIT_MGR_FLAGS_TO_UNIT_MGR_ENTITY_NAME", 
    "VEHICLE_TAGS_GROUP_BY_UNIT_MGR_FLAGS", 
    "absolute_import", 
    "addArenaBonusCapsFromExtension", 
    "addArenaBonusTypeToQueueType", 
    "addArenaBonusTypesFromExtension", 
    "addArenaGuiTypesFromExtension", 
    "addAttackReasonTypesFromExtension", 
    "addBattleChatCommands", 
    "addBattleEventTypesFromExtension", 
    "addBattleProgressCategory", 
    "addBattleResultsConfig", 
    "addBonusMerger", 
    "addBonusReaders", 
    "addClientUnitCmd", 
    "addDamageInfoCodes", 
    "addDamageResistanceReasonsFromExtension", 
    "addInvitationTypeFromArenaBonusTypeMapping", 
    "addInvitationTypes", 
    "addItemInventoryCheckers", 
    "addPrbTypeByUnitMgrRoster", 
    "addPrbTypeByUnitMgrRosterExt", 
    "addPrebattleTypesFromExtension", 
    "addQuestBonusTypes", 
    "addQueueTypeByUnitMgrRoster", 
    "addQueueTypesFromExtension", 
    "addRosterTypeToClass", 
    "addRosterTypes", 
    "addUnitMgrFlagToInvitationType", 
    "addUnitMgrFlagToPrbType", 
    "addUnitMgrFlagsToUnitMgrEntityName", 
    "addVehicleTags", 
    "arena_bonus_type_caps", 
    "constants", 
    "getUsedInReplaysConfigKeys", 
    "initCommonTypes", 
    "initSquadAssemblerCommonTypes", 
    "initSquadCommonTypes", 
    "long", 
    "types", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### constants_utils.ARENA_BONUS_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY", 
    "TYPE_BITS", 
    "exclude", 
    "mask", 
    "reInit"
  ], 
  "bases": []
}

### constants_utils.ARENA_BONUS_MASK.exclude

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### constants_utils.ARENA_BONUS_MASK.mask

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### constants_utils.ARENA_BONUS_MASK.reInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.ARENA_BONUS_TYPE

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

### constants_utils.ARENA_GUI_TYPE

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

### constants_utils.ARENA_GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### constants_utils.AbstractBattleMode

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

### constants_utils.AbstractBattleMode._battleMgrConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_LobbyContextMenuOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_advancedChatComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_ammunitionPanelViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_ammunitionSetupViews

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_arenaInfoKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_attackReasonToCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_awardControllerHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_bannerEntryPointLUIRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleChannelController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleResultsEntryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_battleResultsReusables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_bonusTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_canSelectPrbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_customizationHangarDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_displayedClassTagGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_dynamicViewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_equipmentItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_equipmentTriggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_gfNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_guiItemsCacheInvalidators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_hangarDynamicGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_hangarPresetsReader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_limitedUITokensInfos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_lowPriorityWulfWindows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_messengerClientFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_notificationActionHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_platoonLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_platoonSearchViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_platoonViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_platoonWelcomeViewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_prbSquadEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_prbSquadEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_prebattleCtrlMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_providerBattleQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_readyVehicleCheckers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_seasonControllerHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_selectorSquadItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_squadFinderClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_tokenQuestsSubFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_unitMembersOrderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_userMissionPlugins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_vehicleViewStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._client_viewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._rosterClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_canCreateUnitMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_invitationSquadExtraHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitAssemblerImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitAssemblerImplToChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitAssemblerImplToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitChecker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitCmdHandlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitConnector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode._server_unitMethodRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

### constants_utils.AbstractBattleMode.registerAmmunitionPanelViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerAmmunitionSetupViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerAttackReasonToCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBannerEntryPointLUIRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBaseSeasonManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBaseSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBaseUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleResultSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleResultsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerBattleResultsEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerCell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientAdvancedChatComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientArenaInfoKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientAwardControllerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientBattleResultReusabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientBattleResultsCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientBonusTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientEquipmentItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientEquipmentTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientGamefaceNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientHangarPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientNotificationHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientSeasonType

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientSquadFinder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientSquadSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientUserMissionPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientVehicleTags

- Kind: method
- Signature: (self, extConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerClientViewsForMonitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerControlModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerCustomizationHangarDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerDevReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerDisplayedClassTagGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerDynamicObjectCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerFairplayVehicleBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerGameControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerHangarEventBanner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerLimitedUITokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerLobbyContextMenuOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerLowPriorityWulfWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerMessengerClientFormatters

- Kind: method
- Signature: (self, extGuiConstants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerMessengerServerFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerNonReplayMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerPrebattleCtrlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerProviderBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Kind: method
- Signature: (self, matchmakerStatsSectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerScaleformRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerSharedControllersRepository

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerSquadTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerSystemMessagesTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerVehicleViewStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerVseBattleResultsParser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.AbstractBattleMode.registerWinnerProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.AbstractBattleMode", 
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

### constants_utils.BATTLE_EVENT_TYPE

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

### constants_utils.BATTLE_EVENT_TYPE.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.BATTLE_EVENT_TYPE.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE", 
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

### constants_utils.ConstInjector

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

### constants_utils.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ConstInjector", 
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

### constants_utils.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ConstInjector", 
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

### constants_utils.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.ConstInjector", 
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

### constants_utils.ConstInjectorMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### constants_utils.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

### constants_utils.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Kind: method
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants_utils.INVITATION_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants_utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants_utils.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants_utils.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### constants_utils.PREBATTLE_TYPE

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

### constants_utils.QUEUE_TYPE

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

### constants_utils.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_ROYALE_ROSTER", 
    "COMP7_LIGHT_ROSTER", 
    "COMP7_ROSTER", 
    "EPIC_ROSTER", 
    "EVENT_ROSTER", 
    "FALLOUT_CLASSIC_ROSTER", 
    "FALLOUT_MULTITEAM_ROSTER", 
    "FUN_RANDOM_ROSTER", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX_ROSTER", 
    "SPEC_ROSTER", 
    "SQUAD_ROSTER", 
    "STRONGHOLD_ROSTER", 
    "TOURNAMENT_ROSTER", 
    "UNIT_ROSTER", 
    "_MASK"
  ], 
  "bases": []
}

### constants_utils.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### constants_utils.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### constants_utils.addArenaBonusCapsFromExtension

- Kind: function
- Signature: (extArenaBonusCaps, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extArenaBonusCaps", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addArenaBonusTypeToQueueType

- Kind: function
- Signature: (bonusType, queueType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusType", 
      "queueType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addArenaBonusTypesFromExtension

- Kind: function
- Signature: (extArenaBonusType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extArenaBonusType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addArenaGuiTypesFromExtension

- Kind: function
- Signature: (extArenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extArenaGuiType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addAttackReasonTypesFromExtension

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "extAttackReasonType", 
      "personality", 
      "afterDeathBattleFeedbackReasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBattleChatCommands

- Kind: function
- Signature: (commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "commands"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBattleEventTypesFromExtension

- Kind: function
- Signature: (extBattleEventType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extBattleEventType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBattleProgressCategory

- Kind: function
- Signature: (extBattleProgressCategory, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extBattleProgressCategory", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBattleResultsConfig

- Kind: function
- Signature: (arenaBonusType, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaBonusType", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBonusMerger

- Kind: function
- Signature: (bonusMergers, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusMergers", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addBonusReaders

- Kind: function
- Signature: (bonusReaders, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusReaders", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addClientUnitCmd

- Kind: function
- Signature: (extClientUnitCmd, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extClientUnitCmd", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addDamageInfoCodes

- Kind: function
- Signature: (infoCodesPerAttackReason, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "infoCodesPerAttackReason", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addDamageResistanceReasonsFromExtension

- Kind: function
- Signature: (extDmgResistReasonType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extDmgResistReasonType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addInvitationTypeFromArenaBonusTypeMapping

- Kind: function
- Signature: (arenaBonusType, invitationType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arenaBonusType", 
      "invitationType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addInvitationTypes

- Kind: function
- Signature: (extInvitationType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extInvitationType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addItemInventoryCheckers

- Kind: function
- Signature: (itemName, checker, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemName", 
      "checker", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addPrbTypeByUnitMgrRoster

- Kind: function
- Signature: (prbType, unitMgrFlag, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "unitMgrFlag", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addPrbTypeByUnitMgrRosterExt

- Kind: function
- Signature: (prbType, unitMgrFlag, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "unitMgrFlag", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addPrebattleTypesFromExtension

- Kind: function
- Signature: (extPrebattleType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extPrebattleType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addQuestBonusTypes

- Kind: function
- Signature: (bonusNames, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusNames", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addQueueTypeByUnitMgrRoster

- Kind: function
- Signature: (queueType, rosterType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "rosterType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addQueueTypesFromExtension

- Kind: function
- Signature: (extQueueType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extQueueType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addRosterTypeToClass

- Kind: function
- Signature: (rosterType, rosterClass, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rosterType", 
      "rosterClass", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addRosterTypes

- Kind: function
- Signature: (extRosterType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extRosterType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addUnitMgrFlagToInvitationType

- Kind: function
- Signature: (unitMgrFlag, invType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "unitMgrFlag", 
      "invType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addUnitMgrFlagToPrbType

- Kind: function
- Signature: (prbType, unitMgrFlag, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "unitMgrFlag", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addUnitMgrFlagsToUnitMgrEntityName

- Kind: function
- Signature: (unitMgrFlag, entityName, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "unitMgrFlag", 
      "entityName", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.addVehicleTags

- Kind: function
- Signature: (unitMgrFlag, requiredTags, forbiddenTags, newTags, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "unitMgrFlag", 
      "requiredTags", 
      "forbiddenTags", 
      "newTags", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.getUsedInReplaysConfigKeys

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
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.initCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.initSquadAssemblerCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.initSquadCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants_utils.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants_utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### constants_utils.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### constants_utils.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- constants_utils.ARENA_BONUS_MASK — DECLARES_METHOD → constants_utils.ARENA_BONUS_MASK.exclude (Runtime class dictionary)
- constants_utils.ARENA_BONUS_MASK — DECLARES_METHOD → constants_utils.ARENA_BONUS_MASK.mask (Runtime class dictionary)
- constants_utils.ARENA_BONUS_MASK — DECLARES_METHOD → constants_utils.ARENA_BONUS_MASK.reInit (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBase (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerCell (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClient (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerCommon (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_METHOD → constants_utils.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._rosterClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- constants_utils.AbstractBattleMode — DECLARES_PROPERTY → constants_utils.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- constants_utils.AbstractBattleMode — INHERITS → __builtin__.object (Runtime class __bases__)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE — DECLARES_METHOD → constants_utils.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- constants_utils.ConstInjectorMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- constants_utils.ConstInjector — DECLARES_METHOD → constants_utils.ConstInjector._isEligible (Runtime class dictionary)
- constants_utils.ConstInjector — DECLARES_METHOD → constants_utils.ConstInjector.getExtraAttrs (Runtime class dictionary)
- constants_utils.ConstInjector — DECLARES_METHOD → constants_utils.ConstInjector.inject (Runtime class dictionary)
- constants_utils.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- constants_utils.INVITATION_TYPE — DECLARES_METHOD → constants_utils.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- constants_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- constants_utils.long — INHERITS → __builtin__.object (Runtime class __bases__)
- constants_utils — IMPORTS → arena_bonus_type_caps (Runtime module namespace reference)
- constants_utils — IMPORTS → constants (Runtime module namespace reference)
- constants_utils — IMPORTS → types (Runtime module namespace reference)
- constants_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:45Z | runtime_introspection | Read-only REPL inventory: 218 symbols and 171 relationships.
