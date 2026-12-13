# gui.prebattle_hints runtime API

- Module: gui.prebattle_hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:06Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.prebattle_hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsController", 
    "NewbiePrebattleHintsController", 
    "PrebattleHintsController", 
    "controller", 
    "controllersConfig", 
    "newbie_controller"
  ]
}

### gui.prebattle_hints.INewbiePrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "isEnabled", 
    "onConfirmationWindowShown"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

### gui.prebattle_hints.INewbiePrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

### gui.prebattle_hints.INewbiePrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

### gui.prebattle_hints.INewbiePrebattleHintsController.onConfirmationWindowShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.IPrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_NewbiePrebattleHintsController__connMgr", 
    "_NewbiePrebattleHintsController__hintsCtrl", 
    "_NewbiePrebattleHintsController__isUserSettingEnabled", 
    "_NewbiePrebattleHintsController__itemsCache", 
    "_NewbiePrebattleHintsController__onDisconnected", 
    "_NewbiePrebattleHintsController__onItemsCacheSynced", 
    "_NewbiePrebattleHintsController__onLobbyInited", 
    "_NewbiePrebattleHintsController__setDefaultPrefs", 
    "_NewbiePrebattleHintsController__settings", 
    "_NewbiePrebattleHintsController__settingsCache", 
    "fini", 
    "getHintToShow", 
    "hasHintToShow", 
    "isEnabled", 
    "onConfirmationWindowShown", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
  ]
}

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.getHintToShow

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.hasHintToShow

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.onConfirmationWindowShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.NewbiePrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PrebattleHintsController__gameplayLogic", 
    "_PrebattleHintsController__getControlStrategy", 
    "_PrebattleHintsController__handleBattleLoading", 
    "_PrebattleHintsController__onBattleSessionStart", 
    "_PrebattleHintsController__onBattleSessionStop", 
    "_PrebattleHintsController__sessionProvider", 
    "_PrebattleHintsController__showHintsWindow", 
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
  ]
}

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__getControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__showHintsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.PrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

### gui.prebattle_hints.controllersConfig

- Kind: function
- Signature: (manager)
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

- gui.prebattle_hints.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.INewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.INewbiePrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.NewbiePrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__getControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__handleBattleLoading (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__showHintsWindow (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.PrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints — IMPORTS → gui.prebattle_hints.controller (Runtime module namespace reference)
- gui.prebattle_hints — IMPORTS → gui.prebattle_hints.newbie_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:06Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.
