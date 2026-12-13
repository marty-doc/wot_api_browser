# skeletons.gui.sounds runtime API

- Module: skeletons.gui.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:05Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### skeletons.gui.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

### skeletons.gui.sounds.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

### skeletons.gui.sounds.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

### skeletons.gui.sounds.IShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

### skeletons.gui.sounds.IShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

### skeletons.gui.sounds.IShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

### skeletons.gui.sounds.ISoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

### skeletons.gui.sounds.ISoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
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

- 2026-12-13T12:36:05Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
