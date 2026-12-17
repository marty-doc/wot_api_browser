# vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models runtime API

- Module: vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:38Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "BustleFeedAmmoMode", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedState", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IMechanicState", 
    "ReprInjector", 
    "ShellMode", 
    "VEHICLE_SETTING", 
    "absolute_import", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SHELLS", 
    "MODIFIED_SHELLS", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Kind: method
- Signature: (isLocked=False, isDisabled=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isLocked", 
      "isDisabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode", 
    "isActiveBustleFeed", 
    "isBustleFeedReloadModifierActive", 
    "isBustleShotShell"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isActiveBustleFeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleFeedReloadModifierActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleShotShell

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.activationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.modifiedShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.shotReloadFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isSwitchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector", 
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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector", 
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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleShotShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isActiveBustleFeed (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleFeedReloadModifierActive (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isSwitchState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:38Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 49 relationships.
