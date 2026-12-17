# gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview runtime API

- Module: gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:03Z
- Symbols: 227
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BitfieldHelper", 
    "GAME", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PopOverViewImpl", 
    "R", 
    "SearchFilterTypes", 
    "SettingsModel", 
    "SettingsPopover", 
    "TierButtonModel", 
    "TiersFilterSubview", 
    "UnitAssemblerSearchFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "logging"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "bitToFlag", 
    "compare", 
    "isSetBit", 
    "isSetFlag", 
    "setBit", 
    "setFlag", 
    "toggleBit", 
    "toggleFlag", 
    "unsetBit", 
    "unsetFlag", 
    "value"
  ], 
  "bases": []
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.bitToFlag

- Kind: method
- Signature: (bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.compare

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/UnitBase.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.GAME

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TIER", 
    "VOICE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "getSearchFilterTypes", 
    "getSearchFilterTypesType", 
    "getTiersSettingsType", 
    "getVoiceSettingsType", 
    "setSearchFilterTypes", 
    "tiersSettings", 
    "voiceSettings"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel", 
    "typing.Generic"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getTiersSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getVoiceSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.setSearchFilterTypes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/settings_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.tiersSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.voiceSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "getIsSelected", 
    "getTier", 
    "setIsEnabled", 
    "setIsSelected", 
    "setTier"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tier_button_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_TiersFilterSubview__addListeners", 
    "_TiersFilterSubview__createTierButton", 
    "_TiersFilterSubview__isTierAvailable", 
    "_TiersFilterSubview__itemsCache", 
    "_TiersFilterSubview__lobbyContext", 
    "_TiersFilterSubview__onSettingsChanged", 
    "_TiersFilterSubview__onSwitchTier", 
    "_TiersFilterSubview__onSwitchVoiceChat", 
    "_TiersFilterSubview__platoonCtrl", 
    "_TiersFilterSubview__removeListeners", 
    "_TiersFilterSubview__settingsCore", 
    "_TiersFilterSubview__updateTierSettings", 
    "_TiersFilterSubview__updateVoiceChat", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__createTierButton

- Kind: method
- Signature: (tierArray, tier, isTierAvailable, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tierArray", 
      "tier", 
      "isTierAvailable", 
      "isSelected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__isTierAvailable

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchTier

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateVoiceChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.UnitAssemblerSearchFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL_VEH_TIERS", 
    "DESTROY_UNIT_ON_ABORT", 
    "NO_FILTER", 
    "USE_VOICE", 
    "VEH_TIER_1", 
    "VEH_TIER_10", 
    "VEH_TIER_11", 
    "VEH_TIER_2", 
    "VEH_TIER_3", 
    "VEH_TIER_4", 
    "VEH_TIER_5", 
    "VEH_TIER_6", 
    "VEH_TIER_7", 
    "VEH_TIER_8", 
    "VEH_TIER_9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings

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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings", 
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

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.bitToFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.compare (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.value (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypesType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getTiersSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getVoiceSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.setSearchFilterTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.tiersSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.voiceSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel — INHERITS → typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__createTierButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__isTierAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateTierSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.UnitAssemblerSearchFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getArray (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getBool (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getMap (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getReal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getResource (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getValue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setArray (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setBool (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setMap (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setReal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setResource (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setValue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.commit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.hold (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.rollback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.transaction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:03Z | runtime_introspection | Read-only REPL inventory: 227 symbols and 228 relationships.
