# gui.Scaleform.daapi.view.battle.shared.battle_notifier runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.battle_notifier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:42Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.battle_notifier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleNotifier", 
    "BattleNotifierView", 
    "GAME", 
    "IArenaLoadCtrlListener", 
    "IBattleNotifierListener", 
    "ILobbyContext", 
    "ISettingsCore", 
    "InjectComponentAdaptor", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleNotifier__isArenaLoaded", 
    "_BattleNotifier__isEnabledByServer", 
    "_BattleNotifier__onSettingsChanged", 
    "_dispose", 
    "_makeInjectView", 
    "_onPopulate", 
    "_updateInjectedViewState", 
    "arenaLoadCompleted", 
    "lobbyContext", 
    "resultsNotificationReceived", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener", 
    "gui.battle_control.controllers.battle_notifier_ctrl.IBattleNotifierListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._BattleNotifier__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._updateInjectedViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.resultsNotificationReceived

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_notifier.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleNotifierView__arenaLoaded", 
    "_BattleNotifierView__onPrebattleStateReached", 
    "_BattleNotifierView__onResultShown", 
    "_BattleNotifierView__prebattleStateReached", 
    "_BattleNotifierView__resultsQueue", 
    "_BattleNotifierView__uiReadyForData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillComponentModel", 
    "_finalize", 
    "_initialize", 
    "_sendNotificationData", 
    "addBattleResults", 
    "arenaLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onPrebattleStateReached

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onResultShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._fillComponentModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._sendNotificationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.addBattleResults

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.GAME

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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "resultsNotificationReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener.resultsNotificationReceived

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "results"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_notifier_ctrl.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_notifier._logger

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

- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onPrebattleStateReached (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._BattleNotifierView__onResultShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._fillComponentModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView._sendNotificationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.addBattleResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifierView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._BattleNotifier__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier._updateInjectedViewState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier.resultsNotificationReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — INHERITS → gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.BattleNotifier — INHERITS → gui.battle_control.controllers.battle_notifier_ctrl.IBattleNotifierListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IArenaLoadCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener.resultsNotificationReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.IBattleNotifierListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_notifier — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:42Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 99 relationships.
