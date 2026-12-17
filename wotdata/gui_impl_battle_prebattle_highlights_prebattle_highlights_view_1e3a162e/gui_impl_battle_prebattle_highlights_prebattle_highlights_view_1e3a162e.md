# gui.impl.battle.prebattle_highlights.prebattle_highlights_view runtime API

- Module: gui.impl.battle.prebattle_highlights.prebattle_highlights_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:03Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BattleGUIKeyHandler", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "PrebattleHighlightsPresenter", 
    "PrebattleHighlightsView", 
    "PrebattleHighlightsViewModel", 
    "PrebattleHighlightsWindow", 
    "PrebattleHintsViewModel", 
    "R", 
    "VIEW_ALIAS", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.EVENT_BUS_SCOPE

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleHighlightsPresenter__onStartPbhStage", 
    "_PrebattleHighlightsPresenter__sessionProvider", 
    "_getEvents", 
    "addSubPresenter", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LAYOUT_ID", 
    "_PrebattleHighlightsView__appLoader", 
    "_PrebattleHighlightsView__isIngameMenuShown", 
    "_PrebattleHighlightsView__onPrebattleHighlightsStart", 
    "_PrebattleHighlightsView__onVehiclesDataReady", 
    "_PrebattleHighlightsView__sessionProvider", 
    "_VIEW_MODEL_CLASS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "_onDisconnected", 
    "handleEscKey", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__isIngameMenuShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onPrebattleHighlightsStart

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onVehiclesDataReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._battleApp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DESERT_MAP_TYPE", 
    "PBH_INTRO", 
    "PBH_OUTRO", 
    "PBH_STAGE", 
    "SUMMER_MAP_TYPE", 
    "WINTER_MAP_TYPE", 
    "_initialize", 
    "getCurrentState", 
    "getHistoricalCompliance", 
    "getMapType", 
    "getMarkers", 
    "getMarkersType", 
    "getPlayersStats", 
    "getPlayersStatsType", 
    "setCurrentState", 
    "setHistoricalCompliance", 
    "setMapType", 
    "setMarkers", 
    "setPlayersStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getHistoricalCompliance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMapType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setCurrentState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setHistoricalCompliance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMapType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMarkers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setPlayersStats

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_view_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onReady"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/prebattle_highlights_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCanSkip", 
    "getHintType", 
    "getIsColorBlind", 
    "setCanSkip", 
    "setHintType", 
    "setIsColorBlind"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getCanSkip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getHintType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getIsColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setCanSkip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setHintType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setIsColorBlind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/prebattle/prebattle_hints_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings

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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings", 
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

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl"
}

### gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.BattleGUIKeyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getCurrentState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getHistoricalCompliance (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMapType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getMarkersType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.getPlayersStatsType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setCurrentState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setHistoricalCompliance (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMapType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel.setPlayersStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__isIngameMenuShown (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onPrebattleHighlightsStart (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._PrebattleHighlightsView__onVehiclesDataReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._onDisconnected (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.handleEscKey (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView._battleApp (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView.viewModel (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow._onReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHighlightsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getCanSkip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getHintType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.getIsColorBlind (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setCanSkip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setHintType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel.setIsColorBlind (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.PrebattleHintsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.prebattle_highlights_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:03Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 141 relationships.
