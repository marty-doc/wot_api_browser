# comp7_light.gui.Scaleform.daapi.view.lobby runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:50Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "COMP7_CORE_HANGAR_ALIASES", 
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "Comp7LightHangarBusinessHandler", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "battle_queue", 
    "comp7_light_prime_time_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar", 
    "header", 
    "lobby_constants", 
    "user_cm_handlers"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE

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

### comp7_light.gui.Scaleform.daapi.view.lobby.COMP7_CORE_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_CORE_PRIME_TIME_SWF", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_TANK_CAROUSEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.COMP7_LIGHT_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.Comp7LightHangarBusinessHandler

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

### comp7_light.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler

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

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.ViewSettings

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

### comp7_light.gui.Scaleform.daapi.view.lobby.WindowLayer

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

### comp7_light.gui.Scaleform.daapi.view.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.getViewSettings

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

- comp7_light.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.COMP7_CORE_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.COMP7_LIGHT_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.Comp7LightHangarBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.comp7_light_prime_time_view (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.lobby_constants (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:50Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 30 relationships.
