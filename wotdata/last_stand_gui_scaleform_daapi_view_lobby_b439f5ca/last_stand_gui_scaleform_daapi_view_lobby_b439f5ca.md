# last_stand.gui.scaleform.daapi.view.lobby runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:33Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BattleResultWindow", 
    "EVENT_BUS_SCOPE", 
    "ExtensionBrowser", 
    "GroupedViewSettings", 
    "HangarWindow", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LS_CM_HANDLER_TYPE", 
    "LobbyPackageBusinessHandler", 
    "PackageBusinessHandler", 
    "RewardPathWindow", 
    "ScopeTemplates", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar", 
    "header", 
    "ls_user_cm_handlers", 
    "store", 
    "tank_setup", 
    "vehicle_preview"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.BattleResultWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.HangarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LAST_STAND_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LS_CM_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LobbyPackageBusinessHandler__moduleWindowHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler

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

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.RewardPathWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LAST_STAND_BATTLE_PAGE", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ViewSettings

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

### last_stand.gui.scaleform.daapi.view.lobby.WindowLayer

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

### last_stand.gui.scaleform.daapi.view.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.getViewSettings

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

- last_stand.gui.scaleform.daapi.view.lobby.BattleResultWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.HangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.LAST_STAND_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.LS_CM_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.RewardPathWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.store (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.tank_setup (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:33Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 42 relationships.
