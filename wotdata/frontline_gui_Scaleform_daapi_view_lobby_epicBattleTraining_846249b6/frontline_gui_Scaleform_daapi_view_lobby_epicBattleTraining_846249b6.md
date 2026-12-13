# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:43Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PREBATTLE_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "_EpicBattlePackageBusinessHandler", 
    "absolute_import", 
    "epic_battle_training_room", 
    "epic_battles_list", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "states"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.APP_NAME_SPACE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.ViewSettings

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.WindowLayer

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining._EpicBattlePackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getViewSettings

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

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadView (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.setApp (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining._EpicBattlePackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining — IMPORTS → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:57Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
