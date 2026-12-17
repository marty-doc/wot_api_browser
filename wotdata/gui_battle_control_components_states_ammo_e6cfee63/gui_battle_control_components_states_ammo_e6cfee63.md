# gui.battle_control.components_states.ammo runtime API

- Module: gui.battle_control.components_states.ammo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:56Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.battle_control.components_states.ammo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IAmmoMode", 
    "IComponentAmmoState", 
    "ShellMode", 
    "absolute_import", 
    "collections", 
    "constants", 
    "interfaces", 
    "shells", 
    "states"
  ]
}

### gui.battle_control.components_states.ammo.ActiveAmmoMode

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

### gui.battle_control.components_states.ammo.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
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

### gui.battle_control.components_states.ammo.AmmoStatesROCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ammoStates", 
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "chargeableBurstAmmoState", 
    "extraShotReloadState", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryReloadAmmoState", 
    "temperatureGunAmmoState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.canShootValidation

- Kind: method
- Signature: (self, defaultError)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultError"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.chargeableBurstAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.extraShotReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.stationaryReloadAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.temperatureGunAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ammoStates", 
    "clear", 
    "getReadOnlyCopy", 
    "setAmmoStates"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
  ]
}

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection"
}

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.getReadOnlyCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.setAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.DefaultAmmoMode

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

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState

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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.IAmmoMode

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
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.IAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState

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
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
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
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.IComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.components_states.ammo.ShellMode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.components_states.ammo.ActiveAmmoMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection — INHERITS → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.components_states.ammo.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- gui.battle_control.components_states.ammo.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.IAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IAmmoMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo — IMPORTS → gui.battle_control.components_states.ammo.collections (Runtime module namespace reference)
- gui.battle_control.components_states.ammo — IMPORTS → gui.battle_control.components_states.ammo.constants (Runtime module namespace reference)
- gui.battle_control.components_states.ammo — IMPORTS → gui.battle_control.components_states.ammo.interfaces (Runtime module namespace reference)
- gui.battle_control.components_states.ammo — IMPORTS → gui.battle_control.components_states.ammo.shells (Runtime module namespace reference)
- gui.battle_control.components_states.ammo — IMPORTS → gui.battle_control.components_states.ammo.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:56Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 53 relationships.
