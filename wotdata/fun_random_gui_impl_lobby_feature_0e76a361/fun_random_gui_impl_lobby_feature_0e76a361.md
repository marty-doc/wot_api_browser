# fun_random.gui.impl.lobby.feature runtime API

- Module: fun_random.gui.impl.lobby.feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:22Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FUNRANDOM_ALIASES", 
    "FunRandomBusinessHandler", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "fun_random_battle_results_view", 
    "fun_random_event_banner_view", 
    "fun_random_progression_view", 
    "fun_random_tier_list_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "states"
  ]
}

### fun_random.gui.impl.lobby.feature.EVENT_BUS_SCOPE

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

### fun_random.gui.impl.lobby.feature.FUNRANDOM_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.feature.FunRandomBusinessHandler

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

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler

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

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.PackageBusinessHandler"
}

### fun_random.gui.impl.lobby.feature.ViewSettings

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

### fun_random.gui.impl.lobby.feature.WindowLayer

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

### fun_random.gui.impl.lobby.feature.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.feature.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.feature.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.feature.getViewSettings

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

- fun_random.gui.impl.lobby.feature.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.FUNRANDOM_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.FunRandomBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.getScope (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadView (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.PackageBusinessHandler.setApp (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature — IMPORTS → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → fun_random.gui.impl.lobby.feature.fun_random_event_banner_view (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → fun_random.gui.impl.lobby.feature.fun_random_progression_view (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → fun_random.gui.impl.lobby.feature.fun_random_tier_list_view (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → fun_random.gui.impl.lobby.feature.states (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:22Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 28 relationships.
