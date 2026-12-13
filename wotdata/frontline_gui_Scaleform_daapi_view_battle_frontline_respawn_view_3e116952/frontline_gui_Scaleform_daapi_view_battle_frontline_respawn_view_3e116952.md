# frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:42Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "EPIC_BATTLE", 
    "EPIC_SOUND", 
    "EPIC_TIME_WWEVENTS", 
    "FRONTLINE_BATTLE_VIEW_ALIASES", 
    "FrontlineRespawnView", 
    "FrontlineRespawnViewMeta", 
    "IBattleSessionProvider", 
    "IFrontlineRespawnView", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SoundGroups", 
    "_BF_EB_COUNT_DOWN_SOUND_SECONDS", 
    "_DEFAULT_RESPAWN_POSITIONS", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "i18n", 
    "listvalues", 
    "math", 
    "minimap_utils", 
    "respawn_utils", 
    "round_py2_style_int"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 342, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE.getRankLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE.getSeasonName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_TIME_WWEVENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EB_RESPAWN_COUNT_DOWN_SOUND_ID", 
    "EB_TIME_OVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FRONTLINE_BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "FRONTLINE_BATTLE_TANK_CAROUSEL", 
    "FRONTLINE_CAROUSEL_FILTER_POPOVER", 
    "FRONTLINE_DEPLOYMENT_MAP", 
    "FRONTLINE_INGAME_RANK", 
    "FRONTLINE_MISSIONS_PANEL", 
    "FRONTLINE_MODIFICATION_PANEL", 
    "FRONTLINE_OVERVIEW_MAP_SCREEN", 
    "FRONTLINE_PLATOON_PANEL", 
    "FRONTLINE_RECOVERY_PANEL", 
    "FRONTLINE_REINFORCEMENT_PANEL", 
    "FRONTLINE_RESPAWN_AMMUNITION_PANEL", 
    "FRONTLINE_RESPAWN_VIEW", 
    "FRONTLINE_SCORE_PANEL", 
    "FRONTLINE_UPGRADE_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_FrontlineRespawnView__getVehicleLimits", 
    "_FrontlineRespawnView__makePointVO", 
    "_FrontlineRespawnView__playCountDownSound", 
    "_FrontlineRespawnView__playSound", 
    "_FrontlineRespawnView__updateSlotData", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "hide", 
    "isVehicleChanged", 
    "onDeploymentReady", 
    "onLocationSelected", 
    "onRespawnBtnClick", 
    "onRespawnInfoUpdated", 
    "sessionProvider", 
    "setBattleCtx", 
    "setLaneState", 
    "setLimits", 
    "setRespawnInfo", 
    "setRespawnInfoExt", 
    "setSelectedLane", 
    "setSelectedPoint", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
    "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__getVehicleLimits

- Kind: method
- Signature: (self, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__makePointVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__playCountDownSound

- Kind: method
- Signature: (self, play)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__updateSlotData

- Kind: method
- Signature: (self, vehs, cooldowns, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.isVehicleChanged

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onDeploymentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onLocationSelected

- Kind: method
- Signature: (self, pointIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onRespawnBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setLaneState

- Kind: method
- Signature: (self, laneID, enabled, blockedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setRespawnInfoExt

- Kind: method
- Signature: (self, vehInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setSelectedLane

- Kind: method
- Signature: (self, laneId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setSelectedPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.start

- Kind: method
- Signature: (self, vehs, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.updateTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_handleAsReplayS", 
    "as_resetRespawnStateS", 
    "as_setLaneStateS", 
    "as_setMapDimensionsS", 
    "as_setRespawnLocationsS", 
    "as_setSelectedLocationS", 
    "as_updateAutoTimerS", 
    "as_updateTimerS", 
    "onDeploymentReady", 
    "onLocationSelected", 
    "onRespawnBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_handleAsReplayS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_resetRespawnStateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setLaneStateS

- Kind: method
- Signature: (self, laneId, value, blockReasonText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, mapWidth, mapHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setRespawnLocationsS

- Kind: method
- Signature: (self, locations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setSelectedLocationS

- Kind: method
- Signature: (self, pointIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_updateAutoTimerS

- Kind: method
- Signature: (self, timeIsOver, mainTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_updateTimerS

- Kind: method
- Signature: (self, timeIsOver, mainTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onDeploymentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onLocationSelected

- Kind: method
- Signature: (self, pointIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onRespawnBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "setLaneState", 
    "setRespawnInfo", 
    "setSelectedLane", 
    "setSelectedPoint"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setLaneState

- Kind: method
- Signature: (self, laneID, enabled, blockedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setSelectedLane

- Kind: method
- Signature: (self, laneId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setSelectedPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view._BF_EB_COUNT_DOWN_SOUND_SECONDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.round_py2_style_int

- Kind: function
- Signature: (number)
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

- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_BATTLE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.EPIC_TIME_WWEVENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FRONTLINE_BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_handleAsReplayS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_resetRespawnStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setLaneStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setRespawnLocationsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_setSelectedLocationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_updateAutoTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.as_updateTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onDeploymentReady (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onLocationSelected (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta.onRespawnBtnClick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__getVehicleLimits (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__makePointVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__playCountDownSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._FrontlineRespawnView__updateSlotData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._onRegisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._onUnregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.hide (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.isVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onDeploymentReady (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onLocationSelected (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onRespawnBtnClick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.onRespawnInfoUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setLaneState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setRespawnInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setSelectedLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.setSelectedPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.show (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.FrontlineRespawnView — INHERITS → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setLaneState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setRespawnInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setSelectedLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView.setSelectedPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view.IFrontlineRespawnView — INHERITS → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → gui.Scaleform.daapi.view.battle.shared.respawn.respawn_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → helpers.i18n (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_respawn_view — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:56Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 94 relationships.
