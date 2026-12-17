# gui.battle_control.components_states.ammo.interfaces runtime API

- Module: gui.battle_control.components_states.ammo.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:57Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.battle_control.components_states.ammo.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IAmmoMode", 
    "IComponentAmmoState", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode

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

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode", 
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

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode", 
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

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState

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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.components_states.ammo.interfaces.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:57Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
