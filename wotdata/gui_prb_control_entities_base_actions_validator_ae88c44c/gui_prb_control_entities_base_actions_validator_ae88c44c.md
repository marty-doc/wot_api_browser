# gui.prb_control.entities.base.actions_validator runtime API

- Module: gui.prb_control.entities.base.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:44Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentPreviewVehicleActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "IActionsValidator", 
    "ITutorialLoader", 
    "LobbyStateFlags", 
    "NotSupportedActionsValidator", 
    "PREBATTLE_RESTRICTION", 
    "SoftException", 
    "TutorialActionsValidator", 
    "ValidationResult", 
    "VehicleActionsValidator", 
    "_logger", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.IActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.actions_validator.IActionsValidator.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.IActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

### gui.prb_control.entities.base.actions_validator.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.entities.base.actions_validator.TutorialActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TutorialActionsValidator__tutorialLoader", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.actions_validator.TutorialActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.TutorialActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.base.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.base.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "validateVehicle", 
    "validateVehicleBool"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicle

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.VehicleActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicleBool

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.actions_validator.VehicleActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.actions_validator._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.entities.base.actions_validator.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.prb_control.entities.base.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.IActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.IActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.IActionsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.fini (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.init (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.refuse (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.run (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ITutorialLoader.stop (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ITutorialLoader.gui (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.TutorialActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.TutorialActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.TutorialActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicleBool (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator — IMPORTS → typing (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:44Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 55 relationships.
