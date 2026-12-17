# fun_random.gui.feature.util.fun_helpers runtime API

- Module: fun_random.gui.feature.util.fun_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:28Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.util.fun_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_COUNTER_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_COUNTER_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IFunRandomController", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_normalizeIntervals", 
    "absolute_import", 
    "canSelectFunRandomPrbEntity", 
    "dependency", 
    "getIdByTrigger", 
    "getProgressionInfoByExecutor", 
    "getProgressionNameByTrigger", 
    "getVehicleComparisonKey", 
    "isFunProgressionCounter", 
    "isFunProgressionTrigger", 
    "isFunProgressionUnlimitedTrigger", 
    "mergeIntervals", 
    "notifyCaller", 
    "typing", 
    "viewitems"
  ]
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController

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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController", 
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

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers._normalizeIntervals

- Kind: function
- Signature: (intervals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "intervals"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.canSelectFunRandomPrbEntity

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.feature.util.fun_helpers.getIdByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "triggerQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.getProgressionInfoByExecutor

- Kind: function
- Signature: (executorQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "executorQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.getProgressionNameByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "triggerQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.getVehicleComparisonKey

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionCounter

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionUnlimitedTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.mergeIntervals

- Kind: function
- Signature: (allPrimeTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "allPrimeTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.notifyCaller

- Kind: function
- Signature: (callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "callback", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.util.fun_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.util.fun_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:28Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 16 relationships.
