# gui.impl.lobby.prestige.prestige_profile_technique_views runtime API

- Module: gui.impl.lobby.prestige.prestige_profile_technique_views
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:10Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.impl.lobby.prestige.prestige_profile_technique_views

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "Configs", 
    "IItemsCache", 
    "ILobbyContext", 
    "PrestigeLevelGradesTooltipView", 
    "PrestigeProfileTechniqueCommon", 
    "PrestigeProfileTechniqueEmblemModel", 
    "PrestigeProfileTechniqueEmblemView", 
    "PrestigeProfileTechniqueModel", 
    "PrestigeProfileTechniqueView", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_logger", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "getCurrentProgress", 
    "getNextGradeLevel", 
    "getVehiclePrestige", 
    "logging", 
    "nextTick", 
    "typing"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.Configs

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext", 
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

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView._onLoading

- Kind: method
- Signature: (self, vehIntCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_level_grades_tooltip_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PrestigeProfileTechniqueCommon__onServerSettingsChange", 
    "_PrestigeProfileTechniqueCommon__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkData", 
    "_createViewSettings", 
    "_databaseID", 
    "_getEvents", 
    "_initialize", 
    "_itemsCache", 
    "_lobbyContext", 
    "_selectedVehIntCD", 
    "_updateModel", 
    "setDatabaseID", 
    "setSelectedVehicleIntCD"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._checkData

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._createViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setSelectedVehicleIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "emblem", 
    "getEmblemType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_profile_technique_emblem_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.emblem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.getEmblemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_profile_technique_emblem_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._createViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getNextEmblemType", 
    "nextEmblem"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_profile_technique_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.getNextEmblemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_profile_technique_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.nextEmblem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createViewSettings", 
    "_updateModel", 
    "createToolTipContent", 
    "setDatabaseID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._createViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_profile_technique_views.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.prestige.prestige_profile_technique_views._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.fillPrestigeEmblemModel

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.getCurrentProgress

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.getNextGradeLevel

- Kind: function
- Signature: (currentLevel, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currentLevel", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_profile_technique_views.getVehiclePrestige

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

### gui.impl.lobby.prestige.prestige_profile_technique_views.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- gui.impl.lobby.prestige.prestige_profile_technique_views.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeLevelGradesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._PrestigeProfileTechniqueCommon__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._checkData (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._getEvents (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setDatabaseID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon.setSelectedVehicleIntCD (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.getEmblemType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel.emblem (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueEmblemView — INHERITS → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.getNextEmblemType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel.nextEmblem (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueModel — INHERITS → gui.impl.gen.view_models.views.lobby.prestige.prestige_base_model.PrestigeBaseModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._createViewSettings (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView._updateModel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.setDatabaseID (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueView — INHERITS → gui.impl.lobby.prestige.prestige_profile_technique_views.PrestigeProfileTechniqueCommon (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_profile_technique_views — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.prestige.prestige_profile_technique_views — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_profile_technique_views — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.prestige.prestige_profile_technique_views — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:10Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 105 relationships.
