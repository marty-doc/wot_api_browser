# messenger.gui.Scaleform.channels.bw_chat2.battle_controllers runtime API

- Module: messenger.gui.Scaleform.channels.bw_chat2.battle_controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:28Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleLayout", 
    "BigWorld", 
    "CLIENT_ERROR_ID", 
    "ClientError", 
    "CommonChannelController", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_KEYS", 
    "EVENT_BUS_SCOPE", 
    "EpicTeamChannelController", 
    "IBattleSessionProvider", 
    "ID_TO_BASENAME", 
    "LOG_ERROR", 
    "MESSENGER_COMMAND_TYPE", 
    "MESSENGER_LIMITS", 
    "MessengerEvent", 
    "PROTO_TYPE", 
    "SoftException", 
    "SquadChannelController", 
    "TeamChannelController", 
    "_ChannelController", 
    "_EPIC_MINIMAP_ZOOM_MODE_SCALE", 
    "_NONCAPTURED_BASES_FOR_LANE_DICT", 
    "_check_arena_in_waiting", 
    "absolute_import", 
    "chat_message", 
    "dependency", 
    "functools", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getBroadcastIsInCoolDownMessage", 
    "i18n", 
    "isBattleChatEnabled", 
    "isCurrentPlayer", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "_formatMessage", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "getChannel", 
    "getHistory", 
    "getSettings", 
    "isEnabled", 
    "removeView", 
    "sendMessage", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CLIENT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_broadcast", 
    "isEnabled"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController._broadcast

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE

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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getRankLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getSeasonName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EpicTeamChannelController__getNameSuffix", 
    "_formatCommand", 
    "_formatMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._EpicTeamChannelController__getNameSuffix

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider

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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider", 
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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.LOG_ERROR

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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MessengerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SoftException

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

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_broadcast", 
    "canSendMessage", 
    "isEnabled", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "filterMessage", 
    "isEnabled", 
    "sendCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._broadcast

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.filterMessage

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.sendCommand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatCommand", 
    "_formatMessage", 
    "activate", 
    "canSendMessage", 
    "clear", 
    "filterMessage", 
    "getSettings", 
    "proto", 
    "sessionProvider"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.BattleLayout"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.filterMessage

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/battle_controllers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._EPIC_MINIMAP_ZOOM_MODE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._check_arena_in_waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.getBroadcastIsInCoolDownMessage

- Kind: function
- Signature: (coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.isBattleChatEnabled

- Kind: function
- Signature: (common=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "common"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.isCurrentPlayer

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "userID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.BattleLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.createError (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getErrorName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError.getMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.ClientError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.CommonChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getRankLabel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE.getSeasonName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EPIC_BATTLE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._EpicTeamChannelController__getNameSuffix (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.EpicTeamChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.SquadChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.filterMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.filterMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController — INHERITS → messenger.gui.Scaleform.channels.layout.BattleLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._check_arena_in_waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers — IMPORTS → functools (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers — IMPORTS → helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.battle_controllers — IMPORTS → messenger.formatters.chat_message (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:28Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 101 relationships.
