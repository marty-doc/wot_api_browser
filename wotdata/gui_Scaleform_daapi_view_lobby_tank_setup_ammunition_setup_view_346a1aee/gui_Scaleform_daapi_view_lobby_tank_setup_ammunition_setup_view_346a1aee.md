# gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:20Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AmmunitionSetupView", 
    "AmmunitionSetupViewEvent", 
    "AmmunitionSetupViewMeta", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_ALIASES", 
    "IAppLoader", 
    "TankSetupConstants", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "g_tankSetupVehicle"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AmmunitionSetupView__onAmmunitionSetupViewResized", 
    "_AmmunitionSetupView__onAnimationEnd", 
    "_AmmunitionSetupView__onChangeView", 
    "_AmmunitionSetupView__onCloseInjectView", 
    "_AmmunitionSetupView__onUpdateTTC", 
    "_appLoader", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "destroy", 
    "injectedView", 
    "onClose", 
    "onEscapePress", 
    "registerFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AmmunitionSetupViewMeta.AmmunitionSetupViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onAmmunitionSetupViewResized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onChangeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onCloseInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onUpdateTTC

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.injectedView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "GF_RESIZED", 
    "HINT_ZONE_ADD", 
    "HINT_ZONE_CLICK", 
    "HINT_ZONE_HIDE", 
    "UPDATE_TTC"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_gfSizeUpdatedS", 
    "as_onAnimationEndS", 
    "as_showCloseAnimS", 
    "as_toggleParamsS", 
    "onClose", 
    "onEscapePress"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_gfSizeUpdatedS

- Kind: method
- Signature: (self, x, width, bottomMargin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "width", 
      "bottomMargin"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_onAnimationEndS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_showCloseAnimS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_toggleParamsS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionSetupViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader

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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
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

- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_gfSizeUpdatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_onAnimationEndS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_showCloseAnimS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.as_toggleParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onAmmunitionSetupViewResized (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onAnimationEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onChangeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onCloseInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._AmmunitionSetupView__onUpdateTTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView.injectedView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.AmmunitionSetupView — INHERITS → gui.Scaleform.daapi.view.meta.AmmunitionSetupViewMeta.AmmunitionSetupViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:20Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 48 relationships.
