# battle_royale.gui.battle_control.controllers.progression_ctrl runtime API

- Module: battle_royale.gui.battle_control.controllers.progression_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:02Z
- Symbols: 514
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.progression_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BATTLE_VIEW_ALIASES", 
    "BRInitialModules", 
    "BigWorld", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IBattleSessionProvider", 
    "IGuiItemsFactory", 
    "INotificationManagerListener", 
    "IProgressionController", 
    "IProgressionListener", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ModulesInstaller", 
    "ProgressionController", 
    "SoftException", 
    "TmpBRProgressionCacheRecord", 
    "UpgradeProhibitionReason", 
    "Vehicle", 
    "ViewComponentsController", 
    "_BattleRoyaleArenaLevel", 
    "_MAX_PERCENT_AMOUNT", 
    "_ModuleChangeRequester", 
    "_ProgressionWindowCtrl", 
    "_SelectedModulesStorage", 
    "_UpgradesAvailability", 
    "_VehicleHolder", 
    "_VehicleModulesStorage", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "avatar_getter", 
    "createGuiVehicle", 
    "dependency", 
    "getPreviewInstallerProcessor", 
    "getTypeOfCompactDescr", 
    "logging", 
    "sf_battle", 
    "viewitems"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRecordID"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNotificationManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener.addNotificationManager

- Kind: method
- Signature: (self, notificationManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addRuntimeView", 
    "getCurrentVehicle", 
    "getCurrentVehicleLevel", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule", 
    "getWindowCtrl", 
    "isModuleSelected", 
    "isVehicleReady", 
    "maxLevel", 
    "mayInstallModule", 
    "mayInstallModuleOnVehicle", 
    "onVehicleUpgradeFinished", 
    "onVehicleUpgradeStarted", 
    "removeRuntimeView", 
    "setAverageBattleLevel", 
    "updateVehicleReadinessTime", 
    "updateVehicleXP", 
    "updateXP", 
    "vehicleUpgradeRequest", 
    "vehicleUpgradeResponse", 
    "vehicleVisualChangingFinished", 
    "vehicleVisualChangingStarted"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getInstalledOnVehicleAnalogByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getWindowCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isModuleSelected

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isVehicleReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.maxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModule

- Kind: method
- Signature: (self, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModuleOnVehicle

- Kind: method
- Signature: (self, moduleItem, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "moduleItem", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleReadinessTime

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateXP

- Kind: method
- Signature: (self, xp, observedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xp", 
      "observedVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeRequest

- Kind: method
- Signature: (self, intCD, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "moduleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeResponse

- Kind: method
- Signature: (self, intCD, successfullyProcessed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "successfullyProcessed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingStarted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PERCENT_AMOUNT", 
    "onMaxLvlAchieved", 
    "selectVehicleModule", 
    "setAverageBattleLevel", 
    "setUpgradeDisabled", 
    "setUpgradeEnabled", 
    "setVehicleChangeResponse", 
    "setVehicleChanged", 
    "setVehicleVisualChangingFinished", 
    "setVehicleVisualChangingStarted", 
    "updateData", 
    "vehicleChangeRequestSent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.onMaxLvlAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.selectVehicleModule

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeDisabled

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChangeResponse

- Kind: method
- Signature: (self, intCD, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChanged

- Kind: method
- Signature: (self, vehicle, newModuleIntCD, vehicleRecreated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "newModuleIntCD", 
      "vehicleRecreated"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingStarted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.updateData

- Kind: method
- Signature: (self, arenaLevelData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaLevelData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.vehicleChangeRequestSent

- Kind: method
- Signature: (self, intCD, successfullySent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "successfullySent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UNLOCKS_START_INDEX", 
    "checkModuleValidity", 
    "getItemsThisModuleUnlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.checkModuleValidity

- Kind: method
- Signature: (cls, intCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "intCD", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.getItemsThisModuleUnlocks

- Kind: method
- Signature: (cls, targetIntCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetIntCD", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_ProgressionController__averageLevel", 
    "_ProgressionController__battleRoyaleArenaLevel", 
    "_ProgressionController__cacheInitialModules", 
    "_ProgressionController__cacheModule", 
    "_ProgressionController__em", 
    "_ProgressionController__enemiesAmount", 
    "_ProgressionController__enemyTeamsAmount", 
    "_ProgressionController__initialModulesRecord", 
    "_ProgressionController__installInitialModules", 
    "_ProgressionController__isStarted", 
    "_ProgressionController__itemsFactory", 
    "_ProgressionController__loadCachedProgress", 
    "_ProgressionController__moduleChangeReq", 
    "_ProgressionController__modulesStorage", 
    "_ProgressionController__notifyVehicleChanged", 
    "_ProgressionController__onCameraChanged", 
    "_ProgressionController__onRespawnBaseMoving", 
    "_ProgressionController__onVehicleEnterWorld", 
    "_ProgressionController__progressionWindowCtrl", 
    "_ProgressionController__registerSelectedModule", 
    "_ProgressionController__sessionProvider", 
    "_ProgressionController__tmpProgressionRecord", 
    "_ProgressionController__unregisterSelectedModule", 
    "_ProgressionController__updateViewComponents", 
    "_ProgressionController__upgradesAvailability", 
    "_ProgressionController__vehicleHolder", 
    "_ProgressionController__vehicleModulesStorage", 
    "addRuntimeView", 
    "getControllerID", 
    "getCurrentVehicle", 
    "getCurrentVehicleLevel", 
    "getInitialVehicle", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule", 
    "getWindowCtrl", 
    "isModuleSelected", 
    "isVehicleReady", 
    "maxLevel", 
    "mayInstallModule", 
    "mayInstallModuleOnVehicle", 
    "notificationManager", 
    "onPageTriggered", 
    "onVehicleStatusChanged", 
    "onVehicleUpgradeFinished", 
    "onVehicleUpgradeStarted", 
    "removeRuntimeView", 
    "selectVehicleModule", 
    "setAverageBattleLevel", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "updateVehicleReadinessTime", 
    "updateXP", 
    "vehicleUpgradeRequest", 
    "vehicleUpgradeResponse", 
    "vehicleVisualChangingFinished", 
    "vehicleVisualChangingStarted"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IProgressionController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheInitialModules

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheModule

- Kind: method
- Signature: (self, cache, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cache", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__installInitialModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__loadCachedProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__notifyVehicleChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newModuleIntCD", 
      "vehicleRecreated"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eMode", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__registerSelectedModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__unregisterSelectedModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__updateViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInitialVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInstalledOnVehicleAnalogByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getWindowCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isModuleSelected

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isVehicleReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.maxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModule

- Kind: method
- Signature: (self, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModuleOnVehicle

- Kind: method
- Signature: (self, moduleItem, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "moduleItem", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.onVehicleStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.selectVehicleModule

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateVehicleReadinessTime

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateXP

- Kind: method
- Signature: (self, xp, observedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xp", 
      "observedVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "moduleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeResponse

- Kind: method
- Signature: (self, intCD, successfullyProcessed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "successfullyProcessed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingStarted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.SoftException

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

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addModule", 
    "getModules", 
    "getRecordID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.addModule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.unpack

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.UpgradeProhibitionReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMBATING", 
    "DROWNING", 
    "NOT_DROWN", 
    "OVERTURNED", 
    "SETTLING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleRoyaleArenaLevel__baseXP", 
    "_BattleRoyaleArenaLevel__currentObservedVehicleID", 
    "_BattleRoyaleArenaLevel__diffXp", 
    "_BattleRoyaleArenaLevel__diffXpAfterLevel", 
    "_BattleRoyaleArenaLevel__getLevelByXp", 
    "_BattleRoyaleArenaLevel__getPercent", 
    "_BattleRoyaleArenaLevel__isMaxLvlAchieved", 
    "_BattleRoyaleArenaLevel__level", 
    "_BattleRoyaleArenaLevel__levelIsChanged", 
    "_BattleRoyaleArenaLevel__maxLevel", 
    "_BattleRoyaleArenaLevel__observedVehicleIsChanged", 
    "_BattleRoyaleArenaLevel__percent", 
    "_BattleRoyaleArenaLevel__reInitData", 
    "_BattleRoyaleArenaLevel__targetXP", 
    "_BattleRoyaleArenaLevel__xp", 
    "_BattleRoyaleArenaLevel__xpIsChanged", 
    "_BattleRoyaleArenaLevel__xpToLevel", 
    "baseXP", 
    "diff", 
    "diffAfterLevel", 
    "isMaxLvlAchieved", 
    "level", 
    "levelIsChanged", 
    "maxLevel", 
    "observedVehicleIsChanged", 
    "percent", 
    "resetXpChangedFlag", 
    "targetXP", 
    "updateXP", 
    "xp", 
    "xpIsChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getLevelByXp

- Kind: method
- Signature: (self, xp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getPercent

- Kind: method
- Signature: (self, xp, baseXP, targetXP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xp", 
      "baseXP", 
      "targetXP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__reInitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.baseXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diffAfterLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.isMaxLvlAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.levelIsChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.maxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.observedVehicleIsChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.percent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.resetXpChangedFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.targetXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.updateXP

- Kind: method
- Signature: (self, xp, observedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xp", 
      "observedVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xpIsChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._MAX_PERCENT_AMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ModuleChangeRequester__awaitingResponse", 
    "_ModuleChangeRequester__doRequest", 
    "_ModuleChangeRequester__intCDToUpgrade", 
    "_ModuleChangeRequester__vehicleInUpgrade", 
    "destroy", 
    "mayInstallModule", 
    "processResponse", 
    "request", 
    "vehicleUpgradeFinished", 
    "vehicleUpgradeStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester._ModuleChangeRequester__doRequest

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.mayInstallModule

- Kind: method
- Signature: (self, moduleItem, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "moduleItem", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.processResponse

- Kind: method
- Signature: (self, intCD, isSuccessfull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "isSuccessfull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.request

- Kind: method
- Signature: (self, moduleItem, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "moduleItem", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ProgressionWindowCtrl__disposeProgressionWindow", 
    "_ProgressionWindowCtrl__onProgressionWindowDisposed", 
    "_ProgressionWindowCtrl__onViewAddedToContainer", 
    "_ProgressionWindowCtrl__progressionWindow", 
    "app", 
    "closeWindow", 
    "dispose", 
    "isWindowOpened", 
    "onTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__disposeProgressionWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onProgressionWindowDisposed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onViewAddedToContainer

- Kind: method
- Signature: (self, _, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl"
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.closeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.isWindowOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SelectedModulesStorage__flush", 
    "_SelectedModulesStorage__selectedIntCDs", 
    "addIntCD", 
    "dispose", 
    "isSelected", 
    "removeIntCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage._SelectedModulesStorage__flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.addIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.isSelected

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.removeIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_UpgradesAvailability__STRATEGIC_MODES", 
    "_UpgradesAvailability__available", 
    "_UpgradesAvailability__cbCooldownID", 
    "_UpgradesAvailability__checkAvailability", 
    "_UpgradesAvailability__disableUpgrades", 
    "_UpgradesAvailability__enableUpgrades", 
    "_UpgradesAvailability__isStrategicMode", 
    "_UpgradesAvailability__stopPreviousTimer", 
    "_UpgradesAvailability__viewComponents", 
    "canUpgrade", 
    "destroy", 
    "onCameraChanged", 
    "onVehicleStatusChanged", 
    "setCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__checkAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__disableUpgrades

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__enableUpgrades

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__stopPreviousTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.canUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onCameraChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onVehicleStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.setCooldown

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleHolder__currentVehicleLevel", 
    "_VehicleHolder__getCurrentLvl", 
    "_VehicleHolder__initFromCD", 
    "_VehicleHolder__initialVehicle", 
    "_VehicleHolder__initialize", 
    "_VehicleHolder__itemsFactory", 
    "_VehicleHolder__modulesHolder", 
    "_VehicleHolder__onVehicleEnterWorld", 
    "_VehicleHolder__processInstallModule", 
    "_VehicleHolder__sessionProvider", 
    "_VehicleHolder__vehicle", 
    "_VehicleHolder__vehicleChangeCallback", 
    "destroy", 
    "getInitialVehicle", 
    "getVehicle", 
    "getVehicleLevel", 
    "installModule", 
    "recreateVehicle", 
    "setInitialModule", 
    "setInitialTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__getCurrentLvl

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initFromCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__processInstallModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getInitialVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.installModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.recreateVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialTurret

- Kind: method
- Signature: (self, turretCD, gunCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turretCD", 
      "gunCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleModulesStorage__itemsFactory", 
    "_VehicleModulesStorage__registerItem", 
    "destroy", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage._VehicleModulesStorage__registerItem

- Kind: method
- Signature: (self, typeCD, moduleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCD", 
      "moduleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getInstalledOnVehicleAnalogByIntCD

- Kind: method
- Signature: (self, intCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl._logger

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

### battle_royale.gui.battle_control.controllers.progression_ctrl.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.createGuiVehicle

- Kind: function
- Signature: (strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.getPreviewInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "newComponentItem", 
      "conflictedEqs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.sf_battle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### battle_royale.gui.battle_control.controllers.progression_ctrl.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules.getRecordID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.BRInitialModules — INHERITS → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createBadge (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createShell (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankman (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener.addNotificationManager (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.INotificationManagerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.getWindowCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isModuleSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.isVehicleReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateVehicleXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.onMaxLvlAchieved (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeDisabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setUpgradeEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.setVehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener.vehicleChangeRequestSent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.checkModuleValidity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller.getItemsThisModuleUnlocks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ModulesInstaller — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheInitialModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__cacheModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__installInitialModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__loadCachedProgress (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__notifyVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onCameraChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onRespawnBaseMoving (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__registerSelectedModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__unregisterSelectedModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController._ProgressionController__updateViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.addRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInitialVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.getWindowCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isModuleSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.isVehicleReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.onVehicleStatusChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.removeRuntimeView (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — INHERITS → gui.battle_control.arena_info.interfaces.IProgressionController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ProgressionController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.addModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.getRecordID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.pack (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord.unpack (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.TmpBRProgressionCacheRecord — INHERITS → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.UpgradeProhibitionReason — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__createModules (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._buildCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._calcSellPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._compare (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getDescriptor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._getShortInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._mayPurchase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parseCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._parserOptDevs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._sortByType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.calcCrewBonuses (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.checkUndamagedState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clearPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.copyCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.createAppliedOutfits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnchors (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBonusCamo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerTag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getExtraIconInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getGUIEmblemID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getMechanics (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getNewC11nItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getOutfitComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPerfectCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getShopIcon (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getSimilarCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBonusCamo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasDisclaimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLimitedRestore (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasLockMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasStyle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.initCrew (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgression (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.installPostProgressionItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquipFull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoadFull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomStateSet (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isGroupReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPreviewAllowed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRecentlyRestored (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestoreAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRestorePossible (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotExists (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationApplied (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayPurchase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestore (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgressionAvailability (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomOutfit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setCustomState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setOutfits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.activeInNationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMaxSize (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ammoMinSize (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleAbilities (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.battleBoosters (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.bonuses (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.buyPrices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canNotBeSold (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canSell (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeIn (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.canTradeOff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.chassis (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.clanLock (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.compactDescr (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.consumables (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.crewIndices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.currentSeasonRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.dailyXPFactor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.discountPercentage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.engine (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fuelTank (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.fullDescription (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.groupIDs (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.gun (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasBattleTurrets (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasConsumables (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasCrew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasModulesToSelect (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasNationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasOptionalDevices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasRentPackages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasShells (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.hasTurrets (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.health (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.icon (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconContour (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconSmall (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUnique (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.iconUniqueLight (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.invID (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAlive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoEmpty (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoFull (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoEquip (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoLoad (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRentStyle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoRepair (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAutoReturn (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isAwaitingBattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isBroken (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCollectible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFull (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isCrewLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledForBuy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEarnCrystals (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isElite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEquipmentLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isEvent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isExternalRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFavorite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeExchange (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFreeXpReserve (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isFullyElite (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInBattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInPrebattle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInUnit (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isModeHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isObserver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isOutfitLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPostProgressionExists (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremium (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPremiumIGR (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isPurchased (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToFight (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentPromotion (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRentable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRented (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRoleSlotActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isScout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSeasonRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSecret (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSelected (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isStorageHidden (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecom (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomDealOver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTelecomRent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeInAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnique (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnrecoverable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWheeledTech (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isWotPlus (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.isXPToTman (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lastCrew (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.level (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.lock (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.longUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.maxRentDuration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentDuration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.minRentPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.miscAttrs (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modelState (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.modules (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.name (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.optDevices (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.outfits (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.postProgression (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.radio (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentCompensation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryState (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentExpiryTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftBattles (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentLeftWins (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentPackages (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsActive (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rentalIsOver (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.repairCost (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.restorePrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.role (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActions (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleActionsLabels (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.roleLabel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupIdx (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.rotationGroupNum (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableShortUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.searchableUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.settings (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.setupLayouts (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shells (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.shortUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tags (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPrice (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.turret (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.type (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeBigIconResource (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeDescr (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeOfLockingArena (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.typeUserName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.unlockedBy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.userName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle.xp (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getLevelByXp (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__getPercent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel._BattleRoyaleArenaLevel__reInitData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.resetXpChangedFlag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.updateXP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.baseXP (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diff (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.diffAfterLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.isMaxLvlAchieved (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.level (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.levelIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.maxLevel (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.observedVehicleIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.percent (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.targetXP (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xp (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel.xpIsChanged (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._BattleRoyaleArenaLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester._ModuleChangeRequester__doRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.mayInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.processResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.request (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester.vehicleUpgradeStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ModuleChangeRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__disposeProgressionWindow (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onProgressionWindowDisposed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl._ProgressionWindowCtrl__onViewAddedToContainer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.closeWindow (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.dispose (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.isWindowOpened (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl.app (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.progression_ctrl._ProgressionWindowCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage._SelectedModulesStorage__flush (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.addIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.dispose (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.isSelected (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage.removeIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._SelectedModulesStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__checkAvailability (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__disableUpgrades (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__enableUpgrades (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability._UpgradesAvailability__stopPreviousTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.canUpgrade (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onCameraChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.onVehicleStatusChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability.setCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._UpgradesAvailability — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__getCurrentLvl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initFromCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__initialize (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder._VehicleHolder__processInstallModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getInitialVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.getVehicleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.installModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.recreateVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder.setInitialTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage._VehicleModulesStorage__registerItem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage.getModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.progression_ctrl._VehicleModulesStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl.sf_battle — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.progression_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.progression_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl — IMPORTS → Event (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.progression_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:02Z | runtime_introspection | Read-only REPL inventory: 514 symbols and 511 relationships.
