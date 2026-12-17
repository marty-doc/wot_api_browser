# gui.impl.lobby.battle_results.missions_progress.prestige_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.prestige_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:53Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.prestige_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Configs", 
    "ILobbyContext", 
    "IProgressionCategoryPresenter", 
    "PrestigeProgressModel", 
    "PrestigeProgressPresenter", 
    "R", 
    "ViewComponent", 
    "args2params", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "getBattleResults", 
    "hasVehiclePrestige", 
    "showPrestigeVehicleStats"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs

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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext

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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext", 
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

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "currentPrestigeEmblemModel", 
    "getCurrentNextLevelXP", 
    "getCurrentPrestigeEmblemModelType", 
    "getCurrentXP", 
    "getGainedXP", 
    "getIsNavigationEnabled", 
    "getNewLvl", 
    "getOldLvl", 
    "getOldNextLvlXP", 
    "getOldPrestigeEmblemModelType", 
    "getOldXP", 
    "getVehCD", 
    "oldPrestigeEmblemModel", 
    "onNavigate", 
    "setCurrentNextLevelXP", 
    "setCurrentXP", 
    "setGainedXP", 
    "setIsNavigationEnabled", 
    "setNewLvl", 
    "setOldLvl", 
    "setOldNextLvlXP", 
    "setOldXP", 
    "setVehCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.currentPrestigeEmblemModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentPrestigeEmblemModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getGainedXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getIsNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getNewLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldNextLvlXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldPrestigeEmblemModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.oldPrestigeEmblemModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentNextLevelXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setGainedXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setIsNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setNewLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldNextLvlXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setVehCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/prestige_progress_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PrestigeProgressPresenter__lobbyContext", 
    "_PrestigeProgressPresenter__onNavigate", 
    "_PrestigeProgressPresenter__onServerSettingChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "level", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.getBattleResults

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.hasVehiclePrestige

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.showPrestigeVehicleStats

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentPrestigeEmblemModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getGainedXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getIsNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getNewLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldNextLvlXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldPrestigeEmblemModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setGainedXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setIsNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setNewLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldNextLvlXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.currentPrestigeEmblemModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.oldPrestigeEmblemModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:53Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 97 relationships.
