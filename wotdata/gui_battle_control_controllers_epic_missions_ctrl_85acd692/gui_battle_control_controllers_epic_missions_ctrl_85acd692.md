# gui.battle_control.controllers.epic_missions_ctrl runtime API

- Module: gui.battle_control.controllers.epic_missions_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:15Z
- Symbols: 179
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.epic_missions_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CONTESTED_CAPTURE_POINTS_THRESHOLD", 
    "CONTESTED_DEBOUNCE_PERIOD", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_CONSTS", 
    "EPIC_NOTIFICATION", 
    "EpicMissionsController", 
    "Event", 
    "FLBattleReservesModifier", 
    "GAME_MESSAGES_CONSTS", 
    "HQ_DAMAGE_DEBOUNCE_PERIOD", 
    "IEpicBattleMetaGameController", 
    "IViewComponentsController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MSG_ID_TO_DURATION", 
    "MSG_ID_TO_PRIORITY", 
    "MissionTriggerArgs", 
    "OVERTIME_DURATION_WARNINGS", 
    "PLAYER_RANK", 
    "PlayerMessageData", 
    "PlayerMission", 
    "R", 
    "RANK_TO_TRANSLATION", 
    "SECTOR_STATE", 
    "TIMER_WARNINGS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "division", 
    "first", 
    "g_replayEvents", 
    "getVehicleClassFromVehicleType", 
    "i18n", 
    "makeHtmlString", 
    "namedtuple", 
    "range", 
    "typing", 
    "verify", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.epic_missions_ctrl.CONTESTED_CAPTURE_POINTS_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.epic_missions_ctrl.CONTESTED_DEBOUNCE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 338, 
  "attribute_names": [
    "ABILITYINFO_MANAGE_ABILITIES", 
    "ABILITYINFO_MANAGE_ABILITIES_DESC", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_BOMBSNUMBER", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_DROPAREA", 
    "ABILITYINFO_PARAMS_AIRSTRIKE_STUN", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_ACTIVATIONDELAY", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_BOMBSNUMBER", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_LIFETIME", 
    "ABILITYINFO_PARAMS_ARCADE_MINEFIELD_EPIC_BATTLE_SHELL", 
    "ABILITYINFO_PARAMS_ARTILLERY_AREARADIUS", 
    "ABILITYINFO_PARAMS_ARTILLERY_DURATION", 
    "ABILITYINFO_PARAMS_ARTILLERY_SHOTSNUMBER", 
    "ABILITYINFO_PARAMS_COMMON_COOLDOWNTIME", 
    "ABILITYINFO_PARAMS_COMMON_DELAY", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_HEALTHREGENPERTICK", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_HEALTIME", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_INITIALHEAL", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_MINESDAMAGEREDUCEFACTOR", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_MINESDAMAGEREDUCEFACTOR_VALUE", 
    "ABILITYINFO_PARAMS_FL_REGENERATIONKIT_RESUPPLYHEALTHPOINTSFACTOR", 
    "ABILITYINFO_PARAMS_INSPIRE_CREWROLESFACTOR", 
    "ABILITYINFO_PARAMS_INSPIRE_DURATION", 
    "ABILITYINFO_PARAMS_INSPIRE_INACTIVATIONDELAY", 
    "ABILITYINFO_PARAMS_INSPIRE_RADIUS", 
    "ABILITYINFO_PARAMS_INSPIRE_SELFINCREASEFACTORS", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_CAPTUREBLOCKBONUSTIME", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_CAPTURESPEEDFACTOR", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_RESUPPLYCOOLDOWNFACTOR", 
    "ABILITYINFO_PARAMS_PASSIVE_ENGINEERING_RESUPPLYSHELLSFACTOR", 
    "ABILITYINFO_PARAMS_RECON_DELAY", 
    "ABILITYINFO_PARAMS_RECON_REVEALEDAREA", 
    "ABILITYINFO_PARAMS_RECON_REVEALEDAREA_VALUE", 
    "ABILITYINFO_PARAMS_RECON_SPOTTINGDURATION", 
    "ABILITYINFO_PARAMS_SMOKE_CREWROLESFACTOR", 
    "ABILITYINFO_PARAMS_SMOKE_PROJECTILESNUMBER", 
    "ABILITYINFO_PARAMS_SMOKE_TARGETEDAREA", 
    "ABILITYINFO_PARAMS_SMOKE_TOTALDURATION", 
    "ABILITYINFO_PARAMS_SMOKE_VISIONRADIUSFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DEMASKFOLIAGEFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DEMASKMOVINGFACTOR", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_DURATION", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_INVISIBILITYADDITIVETERM", 
    "ABILITYINFO_PARAMS_STEALTH_RADAR_PASSIVECIRCULARVISIONRADIUS", 
    "ABILITYINFO_PROPERTIES_DYNAMIC", 
    "ABILITYINFO_PROPERTIES_STATIC", 
    "ABILITYINFO_UNITS_METER", 
    "ABILITYINFO_UNITS_SECONDS", 
    "ADVANCE_MESSAGE_TXT", 
    "ADVANCE_MISSION_TXT", 
    "AMMUNITIONSETUP_BTN_INFO_HINT", 
    "AWARDS_ACCEPTBUTTON", 
    "AWARDS_MULTIPLIER", 
    "AWARDS_SUBTITLE1", 
    "AWARDS_SUBTITLE2", 
    "AWARDS_TITLE", 
    "BASE_CONTESTED_ATK", 
    "BASE_CONTESTED_DEF", 
    "BATTLERESULTS_ARMOR", 
    "BATTLERESULTS_ASSISTANCE", 
    "BATTLERESULTS_CRITS", 
    "BATTLERESULTS_DAMAGE", 
    "BATTLERESULTS_KILL", 
    "BATTLERESULTS_SPOTTING", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "COMMAND_SHORTCUT_TITLE", 
    "DEPLOYMENTMAP_LANEPLAYERLIMITREACHED", 
    "DEPLOYMENTMAP_RESPAWNWARNING", 
    "DEPLOYMENTMAP_SPGLIMITREACHED", 
    "DIALOGS_QUOTEDNAME", 
    "DIALOGS_TITLE_BUY_ITEM", 
    "DIALOGS_TITLE_BUY_ITEMS", 
    "DIALOGS_TITLE_INSTALL_ITEM", 
    "DIALOGS_TITLE_INSTALL_ITEMS", 
    "EPICBATTLEITEM_SUPPLYPOINTS", 
    "EPICBATTLEITEM_SUPPLYPOINTS_BODY", 
    "EPICBATTLEITEM_SUPPLYPOINTS_DESCRIPTION", 
    "EPICBATTLEITEM_SUPPLYPOINTS_HEADER", 
    "EPICBATTLESCAROUSEL_LOBBY_LEVELINFO", 
    "EPICBATTLESCAROUSEL_LOBBY_LEVELINFO_LEVEL", 
    "EPICBATTLESCAROUSEL_LOCKEDTOOLTIP_BODY", 
    "EPICBATTLESCAROUSEL_LOCKEDTOOLTIP_HEADER", 
    "EPICTRAINING_INFO_OTHERLABEL", 
    "EPICTRAINING_INFO_TEAM1LANELABEL", 
    "EPICTRAINING_INFO_TEAM2LANELABEL", 
    "EPIC_BATTLE_META_VIEW_ABILITIES", 
    "EPIC_BATTLE_META_VIEW_ACQUIRE_SKILL", 
    "EPIC_BATTLE_META_VIEW_COMMANDER_LEVEL", 
    "EPIC_BATTLE_META_VIEW_MAX_SKILL", 
    "GAME_ALL_ENEMIES_DEFEATED", 
    "GAME_ALL_HQS_DESTROYED", 
    "GAME_ALL_TANKS_DEFEATED", 
    "GAME_DEFEAT", 
    "GAME_DRAW", 
    "GAME_TIME_OVER", 
    "GAME_VICTORY", 
    "GLOBAL_MSG_ATK_FOCUS_HQ_SHORT", 
    "GLOBAL_MSG_ATK_TIME_SHORT", 
    "GLOBAL_MSG_DEF_FOCUS_HQ_SHORT", 
    "GLOBAL_MSG_DEF_TIME_SHORT", 
    "GLOBAL_MSG_LANE_CENTER_SHORT", 
    "GLOBAL_MSG_LANE_EAST_SHORT", 
    "GLOBAL_MSG_LANE_WEST_SHORT", 
    "GLOBAL_MSG_SAVE_TANKS_SHORT", 
    "HELP_WINDOW_COMMUNICATION", 
    "HELP_WINDOW_COMMUNICATION_DESCRIPTION", 
    "HELP_WINDOW_OVERVIEW_MAP", 
    "HELP_WINDOW_OVERVIEW_MAP_DESCRIPTION", 
    "HELP_WINDOW_RECOVERY", 
    "HELP_WINDOW_RECOVERY_DESCRIPTION", 
    "HELP_WINDOW_RESERVES", 
    "HELP_WINDOW_RESERVES_DESCRIPTION", 
    "HQ_UNDER_ATTACK_ATK", 
    "HQ_UNDER_ATTACK_DEF", 
    "IN_GAME_RANK_EXPERIENCE_TEXT", 
    "LANE_CENTRAL_NAME", 
    "LANE_EAST_NAME", 
    "LANE_WEST_NAME", 
    "METAABILITYSCREEN_ABILITY_LEVEL", 
    "METAABILITYSCREEN_ABILITY_LOCKED", 
    "METAABILITYSCREEN_ABILITY_MAX_LEVEL", 
    "METAABILITYSCREEN_ABILITY_NOT_POINTS", 
    "METAABILITYSCREEN_ABILITY_NOT_UNLOCKED", 
    "METAABILITYSCREEN_ACTIVATION_DEPENDS", 
    "METAABILITYSCREEN_HOW_TO_ACTIVATE", 
    "MISSIONS_PRIMARY_ATK_BASE", 
    "MISSIONS_PRIMARY_ATK_HQ", 
    "MISSIONS_PRIMARY_ATK_HQ_ADDITIONAL_INFO", 
    "MISSIONS_PRIMARY_ATK_HQ_SUB_TITLE", 
    "MISSIONS_PRIMARY_ATK_LONGDESCRIPTION", 
    "MISSIONS_PRIMARY_DEF_BASE", 
    "MISSIONS_PRIMARY_DEF_HQ", 
    "MISSIONS_PRIMARY_DEF_HQ_ADDITIONAL_INFO", 
    "MISSIONS_PRIMARY_DEF_HQ_SUB_TITLE", 
    "MISSIONS_PRIMARY_DEF_LONGDESCRIPTION", 
    "MISSIONS_UNLOCKTANKLEVEL", 
    "MISSION_PRIMARY_TITLE", 
    "MISSION_TITLE", 
    "MISSION_ZONE_CLOSING_ATK", 
    "MISSION_ZONE_CLOSING_DEF", 
    "OVERTIME_LABEL", 
    "PLAYER_ERRORS_EQUIPMENT_ISWORKING", 
    "PLAYER_ERRORS_MINEFIELDISINTERSECTED", 
    "PRIMETIME_APPLYBTN", 
    "PRIMETIME_CANCELBTN", 
    "PRIMETIME_CONTINUEBTN", 
    "PRIMETIME_ENDOFCYCLE", 
    "PRIMETIME_MANYSERVERSAVAILABLE", 
    "PRIMETIME_ONESERVERAVAILABLE", 
    "PRIMETIME_PRIMEISAVAILABLE", 
    "PRIMETIME_PRIMEWILLBEAVAILABLE", 
    "PRIMETIME_SERVERS", 
    "PRIMETIME_SERVERTOOLTIP", 
    "PRIMETIME_SERVERUNAVAILABLETOOLTIP", 
    "PRIMETIME_STATUS_CYCLEFINISHEDONTHISSERVER", 
    "PRIMETIME_STATUS_DISABLE", 
    "PRIMETIME_STATUS_DISABLEDONTHISSERVER", 
    "PRIMETIME_STATUS_NOPRIMETIMEONTHISSERVER", 
    "PRIMETIME_STATUS_NOPRIMETIMESONALLSERVERS", 
    "PRIMETIME_STATUS_THISENABLE", 
    "PRIMETIME_STEELHUNTER_TITLE", 
    "PRIMETIME_TITLE", 
    "PRIMETIME_TITLEWELCOME", 
    "PROGRESS_TIMERS_ACTIVE", 
    "PROGRESS_TIMERS_FULLY_EQUIPPED", 
    "PROGRESS_TIMERS_RESUPPLY", 
    "PROGRESS_TIMERS_UNAVAILABLE", 
    "QUESTSTOOLTIP_EPICBATTLE_HEADER", 
    "QUESTSTOOLTIP_EPICBATTLE_LESSTHANDAY", 
    "QUESTSTOOLTIP_EPICBATTLE_RESTRICT_LEVEL", 
    "QUESTSTOOLTIP_EPICBATTLE_STARTIN", 
    "QUESTSTOOLTIP_EPICBATTLE_STEELHUNTER_HEADER", 
    "QUESTSTOOLTIP_EPICBATTLE_TIMELEFT", 
    "QUESTSTOOLTIP_EPICBATTLE_UNAVAILABLE", 
    "RANK_ALLRESERVEUPGRADED", 
    "RANK_CREWROLESFACTORPROMOTION", 
    "RANK_CREWROLESFACTORPROMOTION1", 
    "RANK_CREWROLESFACTORSELF", 
    "RANK_NO_NAME", 
    "RANK_PROMOTION", 
    "RANK_RANK1", 
    "RANK_RANK2", 
    "RANK_RANK3", 
    "RANK_RANK4", 
    "RANK_RANK5", 
    "RANK_RANK6", 
    "RANK_RANK_ENUM", 
    "RANK_RECERVEUNLOCKED", 
    "RANK_RESERVEUPGRADED", 
    "RANK_SLOTUNLOCKED", 
    "RANK_SLOT_2", 
    "RANK_SLOT_3", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_DISABLED", 
    "RECOVERY_PANEL_BASE_TEXT", 
    "RECOVERY_PANEL_RECOVERY_CANCEL", 
    "RECOVERY_PANEL_RECOVERY_CANCELLED", 
    "RECOVERY_PANEL_RECOVERY_REQU

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getRankLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EPIC_BATTLE.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getSeasonName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EPIC_BATTLE.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.EPIC_NOTIFICATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_ACTIVE", 
    "END_GAME", 
    "GENERAL_APPEARED", 
    "HQ_ACTIVE", 
    "HQ_BATTLE_START", 
    "HQ_DESTROYED", 
    "HQ_UNDER_ATTACK", 
    "OVERTIME", 
    "RANK_CHANGE", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "SPECIFIC_TIME", 
    "ZONE_CAPTURED", 
    "ZONE_CONTESTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "EMPTY_SUB_TITLE_TEXT", 
    "_EpicMissionsController__epicController", 
    "_EpicMissionsController__generateMissionFromData", 
    "_EpicMissionsController__invalidateMissionStatus", 
    "_EpicMissionsController__isAttacker", 
    "_EpicMissionsController__isInRetreatArea", 
    "_EpicMissionsController__isWaitingForNotification", 
    "_EpicMissionsController__makeMessageData", 
    "_EpicMissionsController__nextObjectiveMessage", 
    "_EpicMissionsController__onBeforeMissionInvalidation", 
    "_EpicMissionsController__onCrewRoleFactorAndRankUpdate", 
    "_EpicMissionsController__onDestructibleEntityHealthChanged", 
    "_EpicMissionsController__onDestructibleEntityIsActiveChanged", 
    "_EpicMissionsController__onEquipmentAdded", 
    "_EpicMissionsController__onEquipmentReset", 
    "_EpicMissionsController__onEquipmentsCleared", 
    "_EpicMissionsController__onGameNotificationRecieved", 
    "_EpicMissionsController__onOvertimeOver", 
    "_EpicMissionsController__onOvertimeStart", 
    "_EpicMissionsController__onPlayerPhysicalLaneUpdated", 
    "_EpicMissionsController__onPlayerRankUpdated", 
    "_EpicMissionsController__onPlayerSectorGroupChanged", 
    "_EpicMissionsController__onReady", 
    "_EpicMissionsController__onReplayTimeWarpFinished", 
    "_EpicMissionsController__onReplayTimeWarpStart", 
    "_EpicMissionsController__onSectorBaseActiveStateChanged", 
    "_EpicMissionsController__onSectorBasePointsUpdate", 
    "_EpicMissionsController__onSectorTransitionTimeChanged", 
    "_EpicMissionsController__onSpecificTimeReached", 
    "_EpicMissionsController__onWaypointsForPlayerActivated", 
    "_EpicMissionsController__overtimeTick", 
    "_EpicMissionsController__resetMission", 
    "_EpicMissionsController__sendIngameMessage", 
    "_EpicMissionsController__sendNotification", 
    "_EpicMissionsController__setNearestObjective", 
    "_EpicMissionsController__showBaseContestedMessage", 
    "_EpicMissionsController__updatePositions", 
    "clearViewComponents", 
    "epicMissionPanelDelayQueue", 
    "getControllerID", 
    "getCurrentMission", 
    "getNearestObjectiveData", 
    "getRankUpdateData", 
    "getUI", 
    "isVehicleAliveAndStarted", 
    "onSectorBaseCaptured", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__generateMissionFromData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__invalidateMissionStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isInRetreatArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isWaitingForNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__makeMessageData

- Kind: method
- Signature: (self, msgType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgType", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__nextObjectiveMessage

- Kind: method
- Signature: (self, isAttacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAttacker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onBeforeMissionInvalidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onCrewRoleFactorAndRankUpdate

- Kind: method
- Signature: (self, newFactor, allyVehID, allyNewRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newFactor", 
      "allyVehID", 
      "allyNewRank"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, objID, newHealth, maxHealth, attackerID, attackReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "objID", 
      "newHealth", 
      "maxHealth", 
      "attackerID", 
      "attackReason", 
      "hitFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityIsActiveChanged

- Kind: method
- Signature: (self, destructibleEntityID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "destructibleEntityID", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, newIntCD, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "oldIntCD", 
      "newIntCD", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentsCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onGameNotificationRecieved

- Kind: method
- Signature: (self, notificationType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notificationType", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeStart

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerPhysicalLaneUpdated

- Kind: method
- Signature: (self, laneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "laneID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerRankUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rank", 
      "crewRoleFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBaseActiveStateChanged

- Kind: method
- Signature: (self, baseId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam", 
      "points", 
      "capturingStopped", 
      "invadersCount", 
      "expectedCaptureTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorTransitionTimeChanged

- Kind: method
- Signature: (self, sectorId, oldTime, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectorId", 
      "oldTime", 
      "newTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSpecificTimeReached

- Kind: method
- Signature: (self, minutes, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minutes", 
      "seconds"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waypointSectorTimeTuple"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__overtimeTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__resetMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendIngameMessage

- Kind: method
- Signature: (self, msgData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendNotification

- Kind: method
- Signature: (self, messageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__setNearestObjective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__showBaseContestedMessage

- Kind: method
- Signature: (self, points, baseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "points", 
      "baseId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__updatePositions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.epicMissionPanelDelayQueue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getCurrentMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getNearestObjectiveData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getRankUpdateData

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRank"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.isVehicleAliveAndStarted

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.onSectorBaseCaptured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "vehiclesUnlocked"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.GAME_MESSAGES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "BASE_CAPTURED_POSITIVE", 
    "BASE_CONTESTED", 
    "BASE_CONTESTED_POSITIVE", 
    "CAPTURE_BASE", 
    "DEFAULT_MESSAGE_LENGTH", 
    "DEFEAT", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "DESTROY_OBJECTIVE", 
    "DRAW", 
    "GAME_MESSAGE_PRIORITY_DEFAULT", 
    "GAME_MESSAGE_PRIORITY_END_GAME", 
    "GAME_MESSAGE_PRIORITY_HIGH", 
    "GAME_MESSAGE_PRIORITY_LOW", 
    "GENERAL_RANK_REACHED", 
    "HQ_BATTLE_STARTED", 
    "HQ_BATTLE_STARTED_POSITIVE", 
    "OBJECTIVE_DESTROYED", 
    "OBJECTIVE_DESTROYED_POSITIVE", 
    "OBJECTIVE_UNDER_ATTACK", 
    "OBJECTIVE_UNDER_ATTACK_POSITIVE", 
    "OVERTIME", 
    "RANK_UP", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "TIME_REMAINING", 
    "TIME_REMAINING_POSITIVE", 
    "UNLOCK_TANK_LEVEL", 
    "WIN", 
    "WITH_ADD_TIME", 
    "WITH_EVENT", 
    "WITH_HIDE", 
    "WITH_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.HQ_DAMAGE_DEBOUNCE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController"
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.LOG_DEBUG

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

### gui.battle_control.controllers.epic_missions_ctrl.LOG_ERROR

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

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MissionTriggerArgs(forceMissionUpdate, callback)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "callback", 
    "forceMissionUpdate"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs", 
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

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MissionTriggerArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs", 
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

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MissionTriggerArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs", 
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

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.callback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

### gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.forceMissionUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs"
}

### gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

### gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK.getPlayerRankByName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDict"
  ], 
  "bases": [
    "gui.battle_control.controllers.game_messages_ctrl.playerMessageData"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData.getDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_messages_ctrl.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.generateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isBaseMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isEmptyMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isObjectivesMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.PlayerMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_missions_ctrl.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### gui.battle_control.controllers.epic_missions_ctrl.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.battle_control.controllers.epic_missions_ctrl.getVehicleClassFromVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.battle_control.controllers.epic_missions_ctrl.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

### gui.battle_control.controllers.epic_missions_ctrl.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

### gui.battle_control.controllers.epic_missions_ctrl.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_missions_ctrl.range"
}

### gui.battle_control.controllers.epic_missions_ctrl.verify

- Kind: function
- Signature: (expression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "expression"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_missions_ctrl.viewitems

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

### gui.battle_control.controllers.epic_missions_ctrl.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.epic_missions_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_BATTLE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EPIC_NOTIFICATION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__generateMissionFromData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__invalidateMissionStatus (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isAttacker (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isInRetreatArea (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__isWaitingForNotification (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__makeMessageData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__nextObjectiveMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onBeforeMissionInvalidation (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onCrewRoleFactorAndRankUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityHealthChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onDestructibleEntityIsActiveChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentAdded (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentReset (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onEquipmentsCleared (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onGameNotificationRecieved (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeOver (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onOvertimeStart (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerRankUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReady (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpFinished (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onReplayTimeWarpStart (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBaseActiveStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSectorTransitionTimeChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onSpecificTimeReached (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__onWaypointsForPlayerActivated (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__overtimeTick (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__resetMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendIngameMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__sendNotification (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__setNearestObjective (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__showBaseContestedMessage (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController._EpicMissionsController__updatePositions (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.epicMissionPanelDelayQueue (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getCurrentMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getNearestObjectiveData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getRankUpdateData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.getUI (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.isVehicleAliveAndStarted (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.onSectorBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.EpicMissionsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.GAME_MESSAGES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.IViewComponentsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._asdict (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._make (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs._replace (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.callback (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs.forceMissionUpdate (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.MissionTriggerArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData.getDict (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMessageData — INHERITS → gui.battle_control.controllers.game_messages_ctrl.playerMessageData (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.generateData (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isBaseMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isEmptyMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.PlayerMission.isObjectivesMission (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.PlayerMission — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.epic_missions_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.epic_missions_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.epic_missions_ctrl.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.epic_missions_ctrl — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.epic_missions_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:15Z | runtime_introspection | Read-only REPL inventory: 179 symbols and 173 relationships.
