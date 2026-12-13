# gui.Scaleform.daapi.view.lobby.trainings runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:07Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PREBATTLE_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "TrainingRoomBase", 
    "TrainingSettingsWindow", 
    "Trainings", 
    "ViewSettings", 
    "WindowLayer", 
    "_TrainingPackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "formatters", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "sound_constants", 
    "states", 
    "training_room", 
    "trainings_list_base"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings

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

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.trainings.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.trainings._TrainingPackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.trainings.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getViewSettings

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

- gui.Scaleform.daapi.view.lobby.trainings.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings._TrainingPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.Trainings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.sound_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.states (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.training_room (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:07Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 35 relationships.
