# gui.Scaleform.daapi.view.battle.classic.team_bases_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.classic.team_bases_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:37Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "I18N_INGAME_GUI", 
    "IBattleSessionProvider", 
    "TeamBasesPanel", 
    "TeamBasesPanelMeta", 
    "_MAX_INVADERS_COUNT", 
    "_SETTINGS_TO_CONTROL_POINT", 
    "_SETTINGS_TO_TEAM", 
    "_TeamBaseSettingItem", 
    "_getSettingItem", 
    "absolute_import", 
    "dependency", 
    "getBattleSubTypeBaseNumber", 
    "i18n", 
    "isControlPointExists", 
    "team_bases_ctrl", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.ARENA_GUI_TYPE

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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TeamBasesPanel__getInvadersCountStr", 
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TeamBasesPanelMeta.TeamBasesPanelMeta", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel._TeamBasesPanel__getInvadersCountStr

- Kind: method
- Signature: (count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, _, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "points", 
      "_", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.blockTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setOffsetForEnemyPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.stopTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clientID", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_addS", 
    "as_clearS", 
    "as_removeS", 
    "as_setCapturedS", 
    "as_setOffsetForEnemyPointsS", 
    "as_stopCaptureS", 
    "as_updateCaptureDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_addS

- Kind: method
- Signature: (self, barId, sortWeight, colorType, title, points, captureTime, vehiclesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "barId", 
      "sortWeight", 
      "colorType", 
      "title", 
      "points", 
      "captureTime", 
      "vehiclesCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_clearS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_removeS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setCapturedS

- Kind: method
- Signature: (self, id, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setOffsetForEnemyPointsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_stopCaptureS

- Kind: method
- Signature: (self, id, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "points"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_updateCaptureDataS

- Kind: method
- Signature: (self, id, points, rate, captureTime, vehiclesCount, captureString, colorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "id", 
      "points", 
      "rate", 
      "captureTime", 
      "vehiclesCount", 
      "captureString", 
      "colorType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TeamBasesPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._MAX_INVADERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_arenaTypeID", 
    "_baseID", 
    "_blocked", 
    "_captured", 
    "_capturing", 
    "_color", 
    "_subTypeBaseID", 
    "_team", 
    "_weight", 
    "captured", 
    "getBattleSubTypeBaseNumber", 
    "getBlockedString", 
    "getCapturedString", 
    "getCapturingString", 
    "getColor", 
    "getWeight", 
    "setup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBattleSubTypeBaseNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBlockedString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturedString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturingString

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.setup

- Kind: method
- Signature: (self, arenaTypeID, baseID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "baseID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel._getSettingItem

- Kind: function
- Signature: (clientID, ownTeam, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "clientID", 
      "ownTeam", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/team_bases_panel.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.getBattleSubTypeBaseNumber

- Kind: function
- Signature: (arenaTypeID, team, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arenaTypeID", 
      "team", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.team_bases_panel.isControlPointExists

- Kind: function
- Signature: (arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 340, 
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

- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.I18N_INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_addS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_clearS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_removeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setCapturedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_setOffsetForEnemyPointsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_stopCaptureS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta.as_updateCaptureDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel._TeamBasesPanel__getInvadersCountStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.blockTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.stopTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — INHERITS → gui.Scaleform.daapi.view.meta.TeamBasesPanelMeta.TeamBasesPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel.TeamBasesPanel — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBattleSubTypeBaseNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getBlockedString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturedString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getCapturingString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.getWeight (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel._TeamBaseSettingItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.team_bases_panel — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:37Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 77 relationships.
