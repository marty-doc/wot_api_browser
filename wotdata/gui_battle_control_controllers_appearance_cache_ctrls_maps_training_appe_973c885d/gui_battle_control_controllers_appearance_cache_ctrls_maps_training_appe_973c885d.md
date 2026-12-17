# gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl runtime API

- Module: gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:01Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EventAppearanceCacheController", 
    "MapsTrainingAppearanceCacheController", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "uniprof"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "typeDescriptor", 
      "outfit", 
      "spaceID", 
      "isTurretDetached", 
      "damageState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.EventAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl.MapsTrainingAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:01Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
