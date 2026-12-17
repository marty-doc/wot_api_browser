# skeletons.gui.sounds runtime API

- Module: skeletons.gui.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:33Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### skeletons.gui.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IBattleController", 
    "IShotsResultSoundController", 
    "ISoundsController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.sounds.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.sounds.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### skeletons.gui.sounds.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.IShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### skeletons.gui.sounds.IShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currBest", 
      "newSoundName", 
      "otherData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.IShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bestSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.IShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enemyVehID", 
      "hitFlags", 
      "enemiesHitCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.sounds.ISoundsController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "newEnv"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.sounds.ISoundsController.system

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.sounds.IBattleController — DECLARES_METHOD → skeletons.gui.sounds.IBattleController.getControllerID (Runtime class dictionary)
- skeletons.gui.sounds.IBattleController — DECLARES_METHOD → skeletons.gui.sounds.IBattleController.startControl (Runtime class dictionary)
- skeletons.gui.sounds.IBattleController — DECLARES_METHOD → skeletons.gui.sounds.IBattleController.stopControl (Runtime class dictionary)
- skeletons.gui.sounds.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.sounds.IShotsResultSoundController — DECLARES_METHOD → skeletons.gui.sounds.IShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- skeletons.gui.sounds.IShotsResultSoundController — DECLARES_METHOD → skeletons.gui.sounds.IShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- skeletons.gui.sounds.IShotsResultSoundController — DECLARES_METHOD → skeletons.gui.sounds.IShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- skeletons.gui.sounds.IShotsResultSoundController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.disable (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.enable (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.fini (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.init (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.isEnabled (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.setEnvForSpace (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.start (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_METHOD → skeletons.gui.sounds.ISoundsController.stop (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController — DECLARES_PROPERTY → skeletons.gui.sounds.ISoundsController.system (Runtime property descriptor)
- skeletons.gui.sounds.ISoundsController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.sounds — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:33Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
