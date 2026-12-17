# fun_random.gui.prb_control.storages.fun_random_storage runtime API

- Module: fun_random.gui.prb_control.storages.fun_random_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:11Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.storages.fun_random_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FunRandomStorage", 
    "IFunRandomController", 
    "SessionStorage", 
    "UNKNOWN_EVENT_ID", 
    "absolute_import", 
    "dependency"
  ]
}

### fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FunRandomStorage__funRandomController", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/storages/fun_random_storage.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController"
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.storages.fun_random_storage.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage.isModeSelected (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.FunRandomStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.prb_control.storages.fun_random_storage.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage._determineSelection (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.clear (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.release (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — DECLARES_METHOD → fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage.suspend (Runtime class dictionary)
- fun_random.gui.prb_control.storages.fun_random_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- fun_random.gui.prb_control.storages.fun_random_storage — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:11Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
