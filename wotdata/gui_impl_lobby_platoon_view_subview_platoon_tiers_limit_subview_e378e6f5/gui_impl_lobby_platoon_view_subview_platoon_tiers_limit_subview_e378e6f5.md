# gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview runtime API

- Module: gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:03Z
- Symbols: 232
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AlertTooltip", 
    "Configs", 
    "GAME", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "R", 
    "TiersLimitModel", 
    "TiersLimitSubview", 
    "View", 
    "ViewEvent", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "_strButtons", 
    "backport", 
    "convertTierFilterToList", 
    "dependency", 
    "logging", 
    "toRomanRangeString", 
    "typing"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/tooltip/platoon_alert_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "btnResetSettings", 
    "btnShowSettings", 
    "getBtnResetSettingsType", 
    "getBtnShowSettingsType", 
    "getHasLookingForCaption", 
    "getHasResetButton", 
    "getHasSettingsButton", 
    "getHasTiersCaption", 
    "getIsExpanded", 
    "getIsLight", 
    "getTiers", 
    "setHasLookingForCaption", 
    "setHasResetButton", 
    "setHasSettingsButton", 
    "setHasTiersCaption", 
    "setIsExpanded", 
    "setIsLight", 
    "setTiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnResetSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnShowSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnResetSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnShowSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasLookingForCaption

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasResetButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasSettingsButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasTiersCaption

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsExpanded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsLight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasLookingForCaption

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasResetButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasSettingsButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasTiersCaption

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsExpanded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsLight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setTiers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_limit_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.setShowCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "childId", 
      "view", 
      "loadImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "childId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childId", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceID", 
      "view", 
      "chFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview._logger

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.convertTierFilterToList

- Kind: function
- Signature: (tierFilter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tierFilter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.toRomanRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sequence", 
      "step", 
      "itemDelimiter", 
      "rangeDelimiter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ", ", 
      "-"
    ], 
    "filename": "scripts/client/gui/shared/formatters/ranges.py", 
    "first_line": 13, 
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

- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.AlertTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnResetSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getBtnShowSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasLookingForCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasResetButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasSettingsButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getHasTiersCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsExpanded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getIsLight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.getTiers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasLookingForCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasResetButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasSettingsButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setHasTiersCaption (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsExpanded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setIsLight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.setTiers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnResetSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel.btnShowSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.TiersLimitSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cInit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoaded (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View._swapStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.addChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.checkViewFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroy (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.destroyWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getChildView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.getWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.load (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.removeChild (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.setChildView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.show (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.isFocused (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layer (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.showingStatus (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.soundManager (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.uniqueID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewFlags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View.viewStatus (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_limit_subview — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:03Z | runtime_introspection | Read-only REPL inventory: 232 symbols and 236 relationships.
