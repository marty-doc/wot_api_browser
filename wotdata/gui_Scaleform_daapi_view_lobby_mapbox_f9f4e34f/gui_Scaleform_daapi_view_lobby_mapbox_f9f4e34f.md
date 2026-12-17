# gui.Scaleform.daapi.view.lobby.mapbox runtime API

- Module: gui.Scaleform.daapi.view.lobby.mapbox
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:13Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.mapbox

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_ALIASES", 
    "MAPBOX_ALIASES", 
    "MapboxPackageBusinessHandler", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "mapbox_prime_time_view"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.APP_NAME_SPACE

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

### gui.Scaleform.daapi.view.lobby.mapbox.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.mapbox.HANGAR_ALIASES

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

### gui.Scaleform.daapi.view.lobby.mapbox.MAPBOX_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MAPBOX_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.MapboxPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.mapbox.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/__init__.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.lobby.mapbox.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.MAPBOX_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.MapboxPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox — IMPORTS → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.mapbox — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:13Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
