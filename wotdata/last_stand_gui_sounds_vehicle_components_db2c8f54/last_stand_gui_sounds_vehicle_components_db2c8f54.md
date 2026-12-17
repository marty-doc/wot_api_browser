# last_stand.gui.sounds.vehicle_components runtime API

- Module: last_stand.gui.sounds.vehicle_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:58Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.vehicle_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOTS_ENGINE", 
    "BOTS_EXPLOSION", 
    "BigWorld", 
    "LSCommonEnemySounds", 
    "LSLootSounds", 
    "LSObeliskSounds", 
    "LootSounds", 
    "ObeliskBattleSound", 
    "SoundComponentBase", 
    "SoundGroups", 
    "absolute_import", 
    "playSound"
  ]
}

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onAvatarReady", 
    "onVehicleKilled"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/vehicle_components.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onVehicleKilled

- Kind: method
- Signature: (self, victimID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "victimID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/vehicle_components.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.LSLootSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onLootSucceed"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.vehicle_components.LSLootSounds.onLootSucceed

- Kind: method
- Signature: (self, lootID, vehicleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSLootSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lootID", 
      "vehicleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/vehicle_components.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.LSObeliskSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onDamageReceived"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### last_stand.gui.sounds.vehicle_components.LSObeliskSounds.onDamageReceived

- Kind: method
- Signature: (self, attackerID, _, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.LSObeliskSounds", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "attackerID", 
      "_", 
      "damage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/vehicle_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.LootSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Ally", 
    "Player"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.vehicle_components.ObeliskBattleSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIT_2D", 
    "HIT_3D"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "arenaPhases", 
    "clearAndDestroy", 
    "lsBattleGuiCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.clearAndDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.vehicle_components.SoundComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.vehicle_components.SoundComponentBase"
}

### last_stand.gui.sounds.vehicle_components.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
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

- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds.onVehicleKilled (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSCommonEnemySounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSLootSounds — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.LSLootSounds.onLootSucceed (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSLootSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LSObeliskSounds — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.LSObeliskSounds.onDamageReceived (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.LSObeliskSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.LootSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.ObeliskBattleSound — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.vehicle_components.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.vehicle_components.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.vehicle_components.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.vehicle_components.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.vehicle_components.SoundComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.vehicle_components — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.sounds.vehicle_components — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:58Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
