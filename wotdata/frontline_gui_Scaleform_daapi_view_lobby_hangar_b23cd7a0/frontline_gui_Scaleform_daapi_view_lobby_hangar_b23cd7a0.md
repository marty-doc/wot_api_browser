# frontline.gui.Scaleform.daapi.view.lobby.hangar runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:44Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "EVENT_BUS_SCOPE", 
    "FrontlineHangarAliases", 
    "FrontlinePackageBusinessHandler", 
    "FrontlinePostBattleResultsWindow", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar_quest_flags"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlineHangarAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlinePackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlinePostBattleResultsWindow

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.ViewSettings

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.WindowLayer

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.getViewSettings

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

- frontline.gui.Scaleform.daapi.view.lobby.hangar.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlineHangarAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlinePackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.FrontlinePostBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.getScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadView (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler.setApp (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.hangar — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:57Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
