# gui.game_control.easy_tank_equip_controller runtime API

- Module: gui.game_control.easy_tank_equip_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:25Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.game_control.easy_tank_equip_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Configs", 
    "EasyTankEquipConfig", 
    "EasyTankEquipController", 
    "Event", 
    "IEasyTankEquipController", 
    "ILobbyContext", 
    "Optional", 
    "TYPE_CHECKING", 
    "_EasyTankEquipProvider", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.game_control.easy_tank_equip_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.EasyTankEquipConfig"
  ]
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EasyTankEquipController__lobbyContext", 
    "_EasyTankEquipController__onSettingsChanged", 
    "_EasyTankEquipController__removeListeners", 
    "config", 
    "fini", 
    "getLoadoutByVehicleID", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEasyTankEquipController"
  ]
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/easy_tank_equip_controller.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.IEasyTankEquipController"
}

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getLoadoutByVehicleID", 
    "start", 
    "stop", 
    "updateCacheData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.updateCacheData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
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

- gui.game_control.easy_tank_equip_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.asDict (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.replace (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig — INHERITS → helpers.server_settings.EasyTankEquipConfig (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__removeListeners (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.fini (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onDisconnected (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyInited (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — DECLARES_PROPERTY → gui.game_control.easy_tank_equip_controller.EasyTankEquipController.config (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController — INHERITS → skeletons.gui.game_control.IEasyTankEquipController (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController — DECLARES_PROPERTY → gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.config (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.easy_tank_equip_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.easy_tank_equip_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.clear (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.start (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.stop (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.updateCacheData (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.easy_tank_equip_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:25Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 59 relationships.
