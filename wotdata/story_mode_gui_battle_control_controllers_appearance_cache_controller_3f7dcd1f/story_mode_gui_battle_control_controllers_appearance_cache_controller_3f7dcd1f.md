# story_mode.gui.battle_control.controllers.appearance_cache_controller runtime API

- Module: story_mode.gui.battle_control.controllers.appearance_cache_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:25Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.appearance_cache_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 3, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.AppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
}

### story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.appearance_cache_controller.EventAppearanceCacheController"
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
  "callable": true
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

- 2026-12-13T12:36:25Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
