# gui.battle_control.components_states.ammo.collections runtime API

- Module: gui.battle_control.components_states.ammo.collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:57Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.battle_control.components_states.ammo.collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "DefaultAmmoMode", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "findFirst", 
    "typing", 
    "viewvalues"
  ]
}

### gui.battle_control.components_states.ammo.collections.AmmoShootPossibility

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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection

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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canShootValidation

- Kind: method
- Signature: (self, defaultError)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.chargeableBurstAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.extraShotReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.stationaryReloadAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.temperatureGunAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection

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

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection"
}

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.getReadOnlyCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection", 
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

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.setAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection", 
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

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode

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

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode", 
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

### gui.battle_control.components_states.ammo.collections.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.collections.findFirst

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

### gui.battle_control.components_states.ammo.collections.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.components_states.ammo.collections.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection — DECLARES_PROPERTY → gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection — INHERITS → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:57Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 26 relationships.
