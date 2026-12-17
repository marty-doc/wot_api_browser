# fun_random.gui.feature.models.progressions runtime API

- Module: fun_random.gui.feature.models.progressions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:23Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.models.progressions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FunProgression", 
    "FunProgressionConditions", 
    "FunProgressionStage", 
    "FunProgressionState", 
    "FunProgressionUnlimitedProgress", 
    "IFunRandomController", 
    "PROGRESSION_COUNTER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_COUNTER_TEMPLATE", 
    "R", 
    "ReprInjector", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirst", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_FunProgression__funRandomController", 
    "activeStage", 
    "conditions", 
    "config", 
    "getAllBonuses", 
    "hasUnlimitedProgression", 
    "isInUnlimitedProgression", 
    "isNotifiable", 
    "resetTimer", 
    "resetTimestamp", 
    "setResetTimestamp", 
    "stages", 
    "state", 
    "statusTimer", 
    "unlimitedProgression", 
    "updateCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgression.activeStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.getAllBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgression.hasUnlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.isInUnlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.isNotifiable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.resetTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.resetTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.setResetTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgression.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.statusTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.unlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression"
}

### fun_random.gui.feature.models.progressions.FunProgression.updateCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "counter", 
    "counterName", 
    "finishTimestamp", 
    "maximumCounter", 
    "setCounter", 
    "text", 
    "triggers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.counter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.counterName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.finishTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.maximumCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.setCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionConditions.triggers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionConditions"
}

### fun_random.gui.feature.models.progressions.FunProgressionStage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "bonuses", 
    "executorID", 
    "prevRequiredCounter", 
    "requiredCounter", 
    "stageIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgressionStage.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionStage"
}

### fun_random.gui.feature.models.progressions.FunProgressionStage.executorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionStage"
}

### fun_random.gui.feature.models.progressions.FunProgressionStage.prevRequiredCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionStage"
}

### fun_random.gui.feature.models.progressions.FunProgressionStage.requiredCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionStage"
}

### fun_random.gui.feature.models.progressions.FunProgressionStage.stageIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionStage"
}

### fun_random.gui.feature.models.progressions.FunProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "currentStageIndex", 
    "isCompleted", 
    "isFirstProgression", 
    "isLastProgression", 
    "maximumStageIndex", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgressionState.currentStageIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState"
}

### fun_random.gui.feature.models.progressions.FunProgressionState.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState"
}

### fun_random.gui.feature.models.progressions.FunProgressionState.isFirstProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState"
}

### fun_random.gui.feature.models.progressions.FunProgressionState.isLastProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState"
}

### fun_random.gui.feature.models.progressions.FunProgressionState.maximumStageIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState"
}

### fun_random.gui.feature.models.progressions.FunProgressionState.updateState

- Kind: method
- Signature: (self, condition, stages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "stages"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "bonuses", 
    "counter", 
    "counterName", 
    "maximumCounter", 
    "setCounter", 
    "unlimitedExecutor", 
    "unlimitedTrigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.counter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.counterName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.maximumCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.setCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.unlimitedExecutor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.unlimitedTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress"
}

### fun_random.gui.feature.models.progressions.IFunRandomController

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

### fun_random.gui.feature.models.progressions.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController", 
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

### fun_random.gui.feature.models.progressions.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.progressions.IFunRandomController"
}

### fun_random.gui.feature.models.progressions.PROGRESSION_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.models.progressions.PROGRESSION_UNLIMITED_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.models.progressions.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.progressions.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.progressions.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.progressions.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgressionConditions.setCounter (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.counter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.counterName (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.finishTimestamp (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.maximumCounter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.text (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionConditions.triggers (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionConditions — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.FunProgressionStage — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionStage.bonuses (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionStage — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionStage.executorID (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionStage — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionStage.prevRequiredCounter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionStage — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionStage.requiredCounter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionStage — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionStage.stageIndex (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionStage — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgressionState.updateState (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionState.currentStageIndex (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionState.isCompleted (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionState.isFirstProgression (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionState.isLastProgression (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionState — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionState.maximumStageIndex (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionState — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.setCounter (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.bonuses (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.counter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.counterName (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.maximumCounter (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.unlimitedExecutor (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress.unlimitedTrigger (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgressionUnlimitedProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgression.getAllBonuses (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgression.setResetTimestamp (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.models.progressions.FunProgression.updateCounter (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.activeStage (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.conditions (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.config (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.hasUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.isInUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.isNotifiable (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.resetTimer (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.resetTimestamp (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.stages (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.state (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.statusTimer (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.FunProgression.unlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.FunProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.models.progressions.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.models.progressions.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.models.progressions.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.models.progressions.ReprInjector — DECLARES_METHOD → fun_random.gui.feature.models.progressions.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.ReprInjector — DECLARES_METHOD → fun_random.gui.feature.models.progressions.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.feature.models.progressions.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.progressions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.feature.models.progressions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.models.progressions — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.models.progressions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:23Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 66 relationships.
