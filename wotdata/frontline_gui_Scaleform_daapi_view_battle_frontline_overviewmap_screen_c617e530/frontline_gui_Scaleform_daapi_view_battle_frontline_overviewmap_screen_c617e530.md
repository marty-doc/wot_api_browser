# frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:50Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EPIC_BATTLE", 
    "EpicOverviewMapScreenVO", 
    "FrontlineOverviewMapScreenMeta", 
    "IBattleSessionProvider", 
    "ID_TO_BASENAME", 
    "LOG_ERROR", 
    "OverviewMapScreen", 
    "READABLE_KEY_NAMES", 
    "_MISSION_SECTOR_ID_MAPPING", 
    "absolute_import", 
    "dependency", 
    "i18n", 
    "namedtuple"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE.getRankLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE.getSeasonName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EpicOverviewMapScreenVO(key1Text, key2Text, key3Text, key4Text, key5Text, key6Text)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "key1Text", 
    "key2Text", 
    "key3Text", 
    "key4Text", 
    "key5Text", 
    "key6Text"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EpicOverviewMapScreenVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EpicOverviewMapScreenVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key1Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key2Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key3Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key4Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key5Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key6Text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setKeyBindingsS", 
    "as_updateLaneButtonNamesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta.as_setKeyBindingsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineOverviewMapScreenMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta.as_updateLaneButtonNamesS

- Kind: method
- Signature: (self, west, center, east)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "west", 
      "center", 
      "east"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineOverviewMapScreenMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.LOG_ERROR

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OverviewMapScreen__getCurrentZoneNamePerLane", 
    "_OverviewMapScreen__onSectorBaseCaptured", 
    "_OverviewMapScreen__setKeyBindings", 
    "_OverviewMapScreen__updateLaneButtons", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineOverviewMapScreenMeta.FrontlineOverviewMapScreenMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__getCurrentZoneNamePerLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__onSectorBaseCaptured

- Kind: method
- Signature: (self, id_, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id_", 
      "isPlayerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__setKeyBindings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__updateLaneButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_overviewmap_screen.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 189, 
  "attribute_names": [
    "KEY_0", 
    "KEY_1", 
    "KEY_2", 
    "KEY_3", 
    "KEY_4", 
    "KEY_5", 
    "KEY_6", 
    "KEY_7", 
    "KEY_8", 
    "KEY_9", 
    "KEY_A", 
    "KEY_ABNT_C1", 
    "KEY_ABNT_C2", 
    "KEY_ADD", 
    "KEY_APOSTROPHE", 
    "KEY_APPS", 
    "KEY_AT", 
    "KEY_AX", 
    "KEY_B", 
    "KEY_BACKSLASH", 
    "KEY_BACKSPACE", 
    "KEY_C", 
    "KEY_CALCULATOR", 
    "KEY_CAPSLOCK", 
    "KEY_COLON", 
    "KEY_COMMA", 
    "KEY_CONVERT", 
    "KEY_D", 
    "KEY_DEBUG", 
    "KEY_DELETE", 
    "KEY_DOWNARROW", 
    "KEY_E", 
    "KEY_END", 
    "KEY_ENTER", 
    "KEY_ENUM", 
    "KEY_EQUALS", 
    "KEY_ESCAPE", 
    "KEY_F", 
    "KEY_F1", 
    "KEY_F10", 
    "KEY_F11", 
    "KEY_F12", 
    "KEY_F13", 
    "KEY_F14", 
    "KEY_F15", 
    "KEY_F2", 
    "KEY_F3", 
    "KEY_F4", 
    "KEY_F5", 
    "KEY_F6", 
    "KEY_F7", 
    "KEY_F8", 
    "KEY_F9", 
    "KEY_G", 
    "KEY_GRAVE", 
    "KEY_H", 
    "KEY_HOME", 
    "KEY_I", 
    "KEY_IME_CHAR", 
    "KEY_INSERT", 
    "KEY_J", 
    "KEY_JOYA", 
    "KEY_JOYALDOWN", 
    "KEY_JOYALLEFT", 
    "KEY_JOYALPUSH", 
    "KEY_JOYALRIGHT", 
    "KEY_JOYALUP", 
    "KEY_JOYARPUSH", 
    "KEY_JOYB", 
    "KEY_JOYBACK", 
    "KEY_JOYBLACK", 
    "KEY_JOYDDOWN", 
    "KEY_JOYDLEFT", 
    "KEY_JOYDRIGHT", 
    "KEY_JOYDUP", 
    "KEY_JOYLTRIGGER", 
    "KEY_JOYRTRIGGER", 
    "KEY_JOYSTART", 
    "KEY_JOYWHITE", 
    "KEY_JOYX", 
    "KEY_JOYY", 
    "KEY_K", 
    "KEY_KANA", 
    "KEY_KANJI", 
    "KEY_L", 
    "KEY_LALT", 
    "KEY_LBRACKET", 
    "KEY_LCDKB_CANCEL", 
    "KEY_LCDKB_DOWN", 
    "KEY_LCDKB_LEFT", 
    "KEY_LCDKB_MENU", 
    "KEY_LCDKB_OK", 
    "KEY_LCDKB_RIGHT", 
    "KEY_LCDKB_UP", 
    "KEY_LCONTROL", 
    "KEY_LEFTARROW", 
    "KEY_LEFTMOUSE", 
    "KEY_LSHIFT", 
    "KEY_LWIN", 
    "KEY_M", 
    "KEY_MAIL", 
    "KEY_MEDIASELECT", 
    "KEY_MEDIASTOP", 
    "KEY_MIDDLEMOUSE", 
    "KEY_MINUS", 
    "KEY_MOUSE0", 
    "KEY_MOUSE1", 
    "KEY_MOUSE2", 
    "KEY_MOUSE3", 
    "KEY_MOUSE4", 
    "KEY_MOUSE5", 
    "KEY_MOUSE6", 
    "KEY_MOUSE7", 
    "KEY_MUTE", 
    "KEY_MYCOMPUTER", 
    "KEY_N", 
    "KEY_NEXTTRACK", 
    "KEY_NOCONVERT", 
    "KEY_NONE", 
    "KEY_NONE_ALT", 
    "KEY_NUMLOCK", 
    "KEY_NUMPAD0", 
    "KEY_NUMPAD1", 
    "KEY_NUMPAD2", 
    "KEY_NUMPAD3", 
    "KEY_NUMPAD4", 
    "KEY_NUMPAD5", 
    "KEY_NUMPAD6", 
    "KEY_NUMPAD7", 
    "KEY_NUMPAD8", 
    "KEY_NUMPAD9", 
    "KEY_NUMPADCOMMA", 
    "KEY_NUMPADENTER", 
    "KEY_NUMPADEQUALS", 
    "KEY_NUMPADMINUS", 
    "KEY_NUMPADPERIOD", 
    "KEY_NUMPADSLASH", 
    "KEY_NUMPADSTAR", 
    "KEY_O", 
    "KEY_OEM_102", 
    "KEY_P", 
    "KEY_PAUSE", 
    "KEY_PERIOD", 
    "KEY_PGDN", 
    "KEY_PGUP", 
    "KEY_PLAYPAUSE", 
    "KEY_POWER", 
    "KEY_PREVTRACK", 
    "KEY_Q", 
    "KEY_R", 
    "KEY_RALT", 
    "KEY_RBRACKET", 
    "KEY_RCONTROL", 
    "KEY_RETURN", 
    "KEY_RIGHTARROW", 
    "KEY_RIGHTMOUSE", 
    "KEY_RSHIFT", 
    "KEY_RWIN", 
    "KEY_S", 
    "KEY_SCROLL", 
    "KEY_SEMICOLON", 
    "KEY_SLASH", 
    "KEY_SLEEP", 
    "KEY_SPACE", 
    "KEY_STOP", 
    "KEY_SYSRQ", 
    "KEY_T", 
    "KEY_TAB", 
    "KEY_U", 
    "KEY_UNDERLINE", 
    "KEY_UNLABELED", 
    "KEY_UPARROW", 
    "KEY_V", 
    "KEY_VOLUMEDOWN", 
    "KEY_VOLUMEUP", 
    "KEY_W", 
    "KEY_WAKE", 
    "KEY_WEBBACK", 
    "KEY_WEBFAVORITES", 
    "KEY_WEBFORWARD", 
    "KEY_WEBHOME", 
    "KEY_WEBREFRESH", 
    "KEY_WEBSEARCH", 
    "KEY_WEBSTOP", 
    "KEY_X", 
    "KEY_Y", 
    "KEY_YEN", 
    "KEY_Z", 
    "key"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES.key

- Kind: method
- Signature: (cls, bwKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bwKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/READABLE_KEY_NAMES.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EPIC_BATTLE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._asdict (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._make (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO._replace (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key1Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key2Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key3Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key4Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key5Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO.key6Text (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.EpicOverviewMapScreenVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta.as_setKeyBindingsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta.as_updateLaneButtonNamesS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.FrontlineOverviewMapScreenMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__getCurrentZoneNamePerLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__setKeyBindings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._OverviewMapScreen__updateLaneButtons (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.OverviewMapScreen — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineOverviewMapScreenMeta.FrontlineOverviewMapScreenMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES.key (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen.READABLE_KEY_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_overviewmap_screen — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:50Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 64 relationships.
