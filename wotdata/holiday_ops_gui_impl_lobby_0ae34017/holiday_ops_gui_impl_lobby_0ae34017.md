# holiday_ops.gui.impl.lobby runtime API

- Module: holiday_ops.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:58Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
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
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "gf_notifications", 
    "helpers", 
    "ho_main_widget_helpers", 
    "ho_menu_component", 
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
  "attribute_count": 11, 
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
  "attribute_count": 24, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.PackageBusinessHandler"
}

### holiday_ops.gui.impl.lobby.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 3, 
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
  "attribute_count": 19, 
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
  "attribute_count": 5, 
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
  "callable": true
}

### holiday_ops.gui.impl.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.registerHOLobby

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.registerHolidayOpsUtilWebAPI

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.gf_notifications (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.helpers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_main_widget_helpers (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.ho_menu_component (Runtime module namespace reference)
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
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.states (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.surprise_banner (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.tooltips (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby — IMPORTS → holiday_ops.gui.impl.lobby.user_missions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:58Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 46 relationships.
