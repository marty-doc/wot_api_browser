# story_mode.gui.battle_control.controllers.appearance_cache_controller runtime API

- Module: story_mode.gui.battle_control.controllers.appearance_cache_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:58Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.appearance_cache_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AppearanceCacheController", 
    "EventAppearanceCacheController", 
    "LOGGER_NAME", 
    "_logger", 
    "absolute_import", 
    "getLogger"
  ]
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController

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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/appearance_cache_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController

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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController", 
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

### story_mode.gui.battle_control.controllers.appearance_cache_controller.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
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

- story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController.updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.appearance_cache_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:58Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
