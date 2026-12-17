# fun_random.gui.feature.sub_systems.fun_sub_modes_info runtime API

- Module: fun_random.gui.feature.sub_systems.fun_sub_modes_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:27Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_sub_modes_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FunSubModesInfo", 
    "FunSubModesState", 
    "FunSubModesStatus", 
    "IFunRandomController", 
    "PerformanceGroup", 
    "PeriodType", 
    "STATE_TO_SINGLE", 
    "_INNER_END_PERIODS", 
    "_NO_BATTLES_PERIODS", 
    "_OUTSIDE_PERIODS", 
    "absolute_import", 
    "chain", 
    "first", 
    "mergeIntervals", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "getEventEndDate", 
    "getLeftTimeToPrimeTimesEnd", 
    "getPerformanceAlertGroup", 
    "getPrimeTimesForDay", 
    "getSubModesStatus", 
    "getTimeLeftUntilCycleSequenceFinish", 
    "isAvailable", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesInfo"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getEventEndDate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModesIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModes"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPerformanceAlertGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModesIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "endTime", 
    "primeDelta", 
    "rightBorder", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController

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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.mergeIntervals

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getEventEndDate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo — INHERITS → skeletons.gui.game_control.IFunSubModesInfo (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesState — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:27Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
