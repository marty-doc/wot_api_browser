# holiday_ops.gui.impl.lobby runtime API

- Module: holiday_ops.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:34Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "_HOLootBoxBusinessHandler", 
    "absolute_import", 
    "action_helper", 
    "app_settings", 
    "battle_results", 
    "challenge", 
    "dialogs", 
    "friend_glade", 
    "friends", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "gf_notifications", 
    "glade", 
    "helpers", 
    "ho_main_widget_helpers", 
    "ho_menu_component", 
    "ho_selectable_logic_presenter", 
    "ho_sidebar_component", 
    "ho_views_helpers", 
    "lootbox_system", 
    "main_view", 
    "markers", 
    "marketplace", 
    "observers", 
    "page", 
    "popovers", 
    "presenters", 
    "registerHOLobby", 
    "registerHolidayOpsUtilWebAPI", 
    "scene_rotatable_view", 
    "states", 
    "surprise_banner", 
    "tooltips", 
    "user_missions"
  ]
}

### holiday_ops.gui.impl.lobby.EVENT_BUS_SCOPE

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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler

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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler", 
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

### holiday_ops.gui.impl.lobby.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.impl.lobby.ViewSettings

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

### holiday_ops.gui.impl.lobby.WindowLayer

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

### holiday_ops.gui.impl.lobby._HOLootBoxBusinessHandler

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

### holiday_ops.gui.impl.lobby.getBusinessHandlers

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.getContextMenuHandlers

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.getStateMachineRegistrators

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.getViewSettings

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.registerHOLobby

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.registerHolidayOpsUtilWebAPI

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 17, 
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

- holiday_ops.gui.impl.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — DECLARES_METHOD → holiday_ops.gui.impl.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby._HOLootBoxBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.action_helper (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.battle_results (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.challenge (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.dialogs (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.friend_glade (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.friends (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.gf_notifications (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.glade (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.helpers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_main_widget_helpers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_menu_component (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_selectable_logic_presenter (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_sidebar_component (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_views_helpers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.lootbox_system (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.main_view (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.markers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.marketplace (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.observers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.page (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.popovers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.presenters (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.scene_rotatable_view (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.states (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.surprise_banner (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.tooltips (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.user_missions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:34Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 51 relationships.
