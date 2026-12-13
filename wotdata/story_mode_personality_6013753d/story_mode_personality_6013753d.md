# story_mode_personality runtime API

- Module: story_mode_personality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:48Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### story_mode_personality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientEventBattleMode", 
    "ClientOnboardingBattleMode", 
    "ClientStoryModeBattleMode", 
    "HAS_DEV_RESOURCES", 
    "HintScope", 
    "IStoryModeFadingController", 
    "LOG_DEBUG", 
    "OnboardingArcadeControlMode", 
    "OnboardingRepository", 
    "OnboardingSniperControlMode", 
    "R", 
    "SMEntityViewMode", 
    "SMStrategicMapCaseControlMode", 
    "SYS_MESSAGE_TYPE", 
    "StoryModeArcadeControlMode", 
    "StoryModeArcadeMinefieldControlMode", 
    "StoryModeEventBanner", 
    "StoryModeFadingController", 
    "StoryModeNewbieBanner", 
    "StoryModeRepository", 
    "StoryModeSharedRepository", 
    "StoryModeSniperControlMode", 
    "absolute_import", 
    "account_settings", 
    "battle_constant", 
    "battle_hints_overlap_controller", 
    "battle_mode", 
    "equipment_ctrl", 
    "equipments_items", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "getDisplayedClassTag", 
    "getSchemaManager", 
    "init", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "missionsSchema", 
    "observers", 
    "preInit", 
    "quotumsSchema", 
    "registerScaleformBattlePackages", 
    "registerScaleformLobbyPackages", 
    "settingsSchema", 
    "sm_client_settings", 
    "start", 
    "story_mode_constants", 
    "story_mode_gui_constants"
  ]
}

### story_mode_personality.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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

### story_mode_personality.ARENA_GUI_TYPE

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

### story_mode_personality.CTRL_MODE_NAME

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

### story_mode_personality.CTRL_TYPE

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

### story_mode_personality.ClientEventBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_hangarEventBannerType"
  ], 
  "bases": [
    "story_mode_personality.ClientStoryModeBattleMode"
  ]
}

### story_mode_personality.ClientEventBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientEventBattleMode"
}

### story_mode_personality.ClientEventBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientEventBattleMode"
}

### story_mode_personality.ClientOnboardingBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BATTLE_PAGE", 
    "_client_battleControllersRepository", 
    "_client_controlModes", 
    "_client_lobbyRequiredLibraries"
  ], 
  "bases": [
    "story_mode_personality.ClientStoryModeBattleMode"
  ]
}

### story_mode_personality.ClientOnboardingBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

### story_mode_personality.ClientOnboardingBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

### story_mode_personality.ClientOnboardingBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_client_DynamicObjectCacheClass", 
    "_client_arenaDescrClass", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleControllersRepository", 
    "_client_battleRequiredLibraries", 
    "_client_battleResultStatsCtrlClass", 
    "_client_controlModes", 
    "_client_displayedClassTagGetter", 
    "_client_dynamicViewsForMonitoring", 
    "_client_gameControllers", 
    "_client_hangarEventBannerType", 
    "_client_lobbyRequiredLibraries", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_sharedControllersRepository"
  ], 
  "bases": [
    "story_mode_common.battle_mode.StoryModeBattleMode"
  ]
}

### story_mode_personality.ClientStoryModeBattleMode._client_DynamicObjectCacheClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_arenaDescrClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_bannerEntryPointValidatorMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_battleControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_battleRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_battleResultStatsCtrlClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_controlModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_displayedClassTagGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_dynamicViewsForMonitoring

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_gameControllers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_hangarEventBannerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_lobbyRequiredLibraries

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_messengerServerFormatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_modeSelectorItemsClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_prbEntityClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_prbEntryPointClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_selectorColumn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_selectorItemsCreator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.ClientStoryModeBattleMode._client_sharedControllersRepository

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

### story_mode_personality.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode_personality.HintScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCAL_STORY", 
    "NEWBIE", 
    "STORY_MODE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_personality.IStoryModeFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode_personality.IStoryModeFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.IStoryModeFadingController"
}

### story_mode_personality.IStoryModeFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.IStoryModeFadingController"
}

### story_mode_personality.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.OnboardingArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl", 
    "handleKeyEvent", 
    "isWinMessageShown", 
    "onChangeControlModeByScroll"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

### story_mode_personality.OnboardingArcadeControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

### story_mode_personality.OnboardingArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

### story_mode_personality.OnboardingArcadeControlMode.isWinMessageShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

### story_mode_personality.OnboardingArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

### story_mode_personality.OnboardingRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.repository.StoryModeRepository"
  ]
}

### story_mode_personality.OnboardingRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.OnboardingRepository"
}

### story_mode_personality.OnboardingSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### story_mode_personality.OnboardingSniperControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.OnboardingSniperControlMode"
}

### story_mode_personality.SMEntityViewMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_MOVE_CMDS", 
    "_aimOffset", 
    "_guiSessionProvider", 
    "_showMessage", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### story_mode_personality.SMEntityViewMode._showMessage

- Kind: method
- Signature: (self, msgName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMEntityViewMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

### story_mode_personality.SMStrategicMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

### story_mode_personality.SMStrategicMapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMStrategicMapCaseControlMode"
}

### story_mode_personality.SMStrategicMapCaseControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.SMStrategicMapCaseControlMode"
}

### story_mode_personality.StoryModeArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

### story_mode_personality.StoryModeArcadeControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeArcadeControlMode"
}

### story_mode_personality.StoryModeArcadeMinefieldControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
  ]
}

### story_mode_personality.StoryModeEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "_onSettingsUpdated", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### story_mode_personality.StoryModeEventBanner._onSettingsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

### story_mode_personality.StoryModeFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFadeManager", 
    "_hideImmediately", 
    "hide", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "show"
  ], 
  "bases": [
    "story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController"
  ]
}

### story_mode_personality.StoryModeFadingController._getFadeManager

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController._hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeFadingController.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

### story_mode_personality.StoryModeNewbieBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### story_mode_personality.StoryModeNewbieBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeNewbieBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

### story_mode_personality.StoryModeRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### story_mode_personality.StoryModeRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeRepository"
}

### story_mode_personality.StoryModeSharedRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessagesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

### story_mode_personality.StoryModeSharedRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeSharedRepository"
}

### story_mode_personality.StoryModeSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### story_mode_personality.StoryModeSniperControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_personality.StoryModeSniperControlMode"
}

### story_mode_personality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.getDisplayedClassTag

- Kind: function
- Signature: (vehicleType, defaultClassTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.getSchemaManager

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.initGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.registerScaleformBattlePackages

- Kind: function
- Signature: (guiType, packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_personality.start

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

- story_mode_personality.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_personality.CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_personality.ClientEventBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientEventBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- story_mode_personality.ClientEventBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientEventBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- story_mode_personality.ClientEventBattleMode — INHERITS → story_mode_personality.ClientStoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.ClientOnboardingBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientOnboardingBattleMode._client_battleControllersRepository (Runtime property descriptor)
- story_mode_personality.ClientOnboardingBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientOnboardingBattleMode._client_controlModes (Runtime property descriptor)
- story_mode_personality.ClientOnboardingBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientOnboardingBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientOnboardingBattleMode — INHERITS → story_mode_personality.ClientStoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_arenaDescrClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_battleControllersRepository (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_controlModes (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_gameControllers (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_prbEntityClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_selectorColumn (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — DECLARES_PROPERTY → story_mode_personality.ClientStoryModeBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode — INHERITS → story_mode_common.battle_mode.StoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.HintScope — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_personality.HintScope — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_personality.IStoryModeFadingController — DECLARES_METHOD → story_mode_personality.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode_personality.IStoryModeFadingController — DECLARES_METHOD → story_mode_personality.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode_personality.IStoryModeFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode_personality.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode_personality.OnboardingArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode_personality.OnboardingArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode_personality.OnboardingArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode — DECLARES_PROPERTY → story_mode_personality.OnboardingArcadeControlMode.isWinMessageShown (Runtime property descriptor)
- story_mode_personality.OnboardingArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.OnboardingArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode_personality.OnboardingRepository — DECLARES_METHOD → story_mode_personality.OnboardingRepository.create (Runtime class dictionary)
- story_mode_personality.OnboardingRepository — INHERITS → story_mode.gui.battle_control.controllers.repository.StoryModeRepository (Runtime class __bases__)
- story_mode_personality.OnboardingSniperControlMode — DECLARES_METHOD → story_mode_personality.OnboardingSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.OnboardingSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode_personality.OnboardingSniperControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode._showMessage (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.create (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.destroy (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.disable (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.enable (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.handleKeyEvent (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.handleMouseEvent (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.isEnabled (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_METHOD → story_mode_personality.SMEntityViewMode.isSelfVehicle (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode — DECLARES_PROPERTY → story_mode_personality.SMEntityViewMode.camera (Runtime property descriptor)
- story_mode_personality.SMEntityViewMode — DECLARES_PROPERTY → story_mode_personality.SMEntityViewMode.curVehicleID (Runtime property descriptor)
- story_mode_personality.SMEntityViewMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode_personality.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode_personality.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode_personality.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode_personality.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode_personality.SMStrategicMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode_personality.StoryModeArcadeControlMode — DECLARES_METHOD → story_mode_personality.StoryModeArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.StoryModeArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.StoryModeArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode_personality.StoryModeArcadeMinefieldControlMode — INHERITS → AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode_personality.StoryModeEventBanner — DECLARES_METHOD → story_mode_personality.StoryModeEventBanner._onSettingsUpdated (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner — DECLARES_METHOD → story_mode_personality.StoryModeEventBanner.createToolTipContent (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner — DECLARES_METHOD → story_mode_personality.StoryModeEventBanner.onAppear (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner — DECLARES_METHOD → story_mode_personality.StoryModeEventBanner.onClick (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner — DECLARES_METHOD → story_mode_personality.StoryModeEventBanner.onDisappear (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.bannerState (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.borderColor (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.introDescription (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.isMode (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeEventBanner.timerValue (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController._getFadeManager (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController._hideImmediately (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController.hide (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController.onDisconnected (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — DECLARES_METHOD → story_mode_personality.StoryModeFadingController.show (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController — INHERITS → story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController (Runtime class __bases__)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_METHOD → story_mode_personality.StoryModeNewbieBanner.createToolTipContent (Runtime class dictionary)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_METHOD → story_mode_personality.StoryModeNewbieBanner.onClick (Runtime class dictionary)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.bannerState (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.borderColor (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.inProgressDescription (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.introDescription (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.isMode (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode_personality.StoryModeNewbieBanner.playAppearAnim (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode_personality.StoryModeRepository — DECLARES_METHOD → story_mode_personality.StoryModeRepository.create (Runtime class dictionary)
- story_mode_personality.StoryModeRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode_personality.StoryModeSharedRepository — DECLARES_METHOD → story_mode_personality.StoryModeSharedRepository.getMessagesController (Runtime class dictionary)
- story_mode_personality.StoryModeSharedRepository — INHERITS → gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- story_mode_personality.StoryModeSniperControlMode — DECLARES_METHOD → story_mode_personality.StoryModeSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.StoryModeSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode_personality.StoryModeSniperControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality — IMPORTS → gui.battle_hints.battle_hints_overlap_controller (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.account_settings (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.configs.sm_client_settings (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.gui.app_loader.observers (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.gui.battle_control.battle_constant (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.gui.battle_control.controllers.equipment_ctrl (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.gui.battle_control.controllers.equipments_items (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode.gui.story_mode_gui_constants (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode_common.battle_mode (Runtime module namespace reference)
- story_mode_personality — IMPORTS → story_mode_common.story_mode_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:48Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 112 relationships.
